#!/usr/bin/env python3
"""Fetch GitHub stargazer timestamps and render light/dark Star History SVGs.

Uses Python standard library only so GitHub Actions can run without extra dependencies.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO_DEFAULT = "lmy414/ai-chan-sheets"
START_DATE = date(2026, 10, 8)
API_BASE = "https://api.github.com"


def api_get(url: str, token: str | None, accept: str = "application/vnd.github+json") -> tuple[object, dict[str, str]]:
    headers = {
        "Accept": accept,
        "User-Agent": "ai-chan-sheets-star-history",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        hdrs = {k.lower(): v for k, v in resp.headers.items()}
        return data, hdrs


def parse_next_link(link_header: str | None) -> str | None:
    if not link_header:
        return None
    for part in link_header.split(","):
        segs = [s.strip() for s in part.split(";")]
        if len(segs) >= 2 and segs[1] == 'rel="next"':
            return segs[0].strip("<>")
    return None


def fetch_stargazers(repo: str, token: str | None) -> tuple[list[str], int]:
    meta, _ = api_get(f"{API_BASE}/repos/{repo}", token)
    repo_count = int(meta["stargazers_count"])

    timestamps: list[str] = []
    next_url: str | None = f"{API_BASE}/repos/{repo}/stargazers?per_page=100"
    while next_url:
        page, hdrs = api_get(next_url, token, accept="application/vnd.github.star+json")
        for item in page:
            ts = item.get("starred_at")
            if ts:
                timestamps.append(ts)
        next_url = parse_next_link(hdrs.get("link"))
    return timestamps, repo_count


def nice_y_max(total: int) -> tuple[int, int]:
    """Return (y_max, step) with 4–5 clean horizontal gridlines."""
    if total <= 500:
        return 600, 150
    if total <= 950:
        return 1000, 200
    if total <= 1400:
        return 1500, 300
    if total <= 1900:
        return 2000, 400
    # Generic nice round step
    raw_step = total / 4.2
    mag = 10 ** math.floor(math.log10(raw_step))
    for mult in (1, 2, 2.5, 5, 10):
        step = int(math.ceil(mult * mag))
        if step * 5 >= total * 1.08:
            y_max = int(math.ceil(total * 1.08 / step) * step)
            return y_max, step
    step = int(math.ceil(raw_step / 100) * 100)
    return step * 5, step


def monotone_cubic_path(points: list[tuple[float, float]]) -> str:
    """Build a Fritsch-Carlson monotone cubic Bezier SVG path (no overshoot)."""
    n = len(points)
    if n == 0:
        return ""
    if n == 1:
        return f"M{points[0][0]:.2f} {points[0][1]:.2f}"
    if n == 2:
        return f"M{points[0][0]:.2f} {points[0][1]:.2f} L{points[1][0]:.2f} {points[1][1]:.2f}"

    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    dxs = [xs[i + 1] - xs[i] for i in range(n - 1)]
    dys = [ys[i + 1] - ys[i] for i in range(n - 1)]
    slopes = [dys[i] / dxs[i] if dxs[i] != 0 else 0.0 for i in range(n - 1)]

    tangents = [0.0] * n
    tangents[0] = slopes[0]
    tangents[-1] = slopes[-1]
    for i in range(1, n - 1):
        if slopes[i - 1] * slopes[i] <= 0:
            tangents[i] = 0.0
        else:
            w1 = 2 * dxs[i] + dxs[i - 1]
            w2 = dxs[i] + 2 * dxs[i - 1]
            tangents[i] = (w1 + w2) / (w1 / slopes[i - 1] + w2 / slopes[i])

    # Clamp tangents for strict monotonicity
    for i in range(n - 1):
        if slopes[i] == 0:
            tangents[i] = 0.0
            tangents[i + 1] = 0.0
        else:
            a = tangents[i] / slopes[i]
            b = tangents[i + 1] / slopes[i]
            norm = math.hypot(a, b)
            if norm > 3.0:
                scale = 3.0 / norm
                tangents[i] = scale * a * slopes[i]
                tangents[i + 1] = scale * b * slopes[i]

    cmds = [f"M{xs[0]:.2f} {ys[0]:.2f}"]
    for i in range(n - 1):
        dx = dxs[i] / 3.0
        c1x, c1y = xs[i] + dx, ys[i] + tangents[i] * dx
        c2x, c2y = xs[i + 1] - dx, ys[i + 1] - tangents[i + 1] * dx
        cmds.append(f"C{c1x:.2f} {c1y:.2f} {c2x:.2f} {c2y:.2f} {xs[i + 1]:.2f} {ys[i + 1]:.2f}")
    return " ".join(cmds)


def render_svg(
    days: list[date],
    daily: dict[str, int],
    total: int,
    collected_date: date,
    dark: bool,
) -> str:
    W, H = 840, 396
    x0, x1 = 68.0, 774.0
    y_top, y_bot = 132.0, 326.0
    y_max, y_step = nice_y_max(total)

    n = len(days)
    cum = []
    running = 0
    for d in days:
        val = daily[d.isoformat()]
        running += val
        cum.append((d, running, val))

    peak_idx, (pk_date, pk_cum, pk_delta) = max(enumerate(cum), key=lambda kv: kv[1][2])
    last_7_gain = sum(c[2] for c in cum[-7:])

    def px(i: int) -> float:
        return x0 + (x1 - x0) * i / max(1, n - 1)

    def py(v: float) -> float:
        return y_bot - (y_bot - y_top) * (v / y_max)

    pts = [(px(i), py(c[1])) for i, c in enumerate(cum)]
    line_d = monotone_cubic_path(pts)
    area_d = f"{line_d} L{x1:.2f} {y_bot:.2f} L{x0:.2f} {y_bot:.2f} Z"

    pk_x, pk_y = pts[peak_idx]
    last_x, last_y = pts[-1]

    # Daily bars along the bottom (capped at 28% of plot height for subtle visual rhythm)
    bar_max_h = (y_bot - y_top) * 0.28
    bar_w = max(2.2, min(7.0, (x1 - x0) / max(1, n) * 0.56))
    bar_rects = []
    if pk_delta > 0:
        for i, (_, _, dval) in enumerate(cum):
            if dval <= 0:
                continue
            bh = max(2.0, bar_max_h * (dval / pk_delta))
            bx = px(i) - bar_w / 2
            by = y_bot - bh
            bar_rects.append(
                f'      <rect x="{bx:.2f}" y="{by:.2f}" width="{bar_w:.2f}" height="{bh:.2f}" rx="1.2"/>'
            )

    # Theme palette (clean GitHub-native editorial card)
    if not dark:
        bg = "#ffffff"
        header_bg = "#f8f7fc"
        border = "#e5e7eb"
        divider = "#ebeaf2"
        title_col = "#111827"
        sub_col = "#6b7280"
        grid_col = "#eef0f4"
        accent = "#5b45e0"
        accent_soft = "#ede9fe"
        bar_col = "#c4b5fd"
        area_top, area_bot = "#6d56f2", "#6d56f2"
        dot_center = "#ffffff"
        pill_text = "#4c35d6"
        end_pill_bg = "#5b45e0"
        end_pill_text = "#ffffff"
    else:
        bg = "#0d1117"
        header_bg = "#161b22"
        border = "#30363d"
        divider = "#21262d"
        title_col = "#f0f6fc"
        sub_col = "#8b949e"
        grid_col = "#21262d"
        accent = "#a78bfa"
        accent_soft = "#261f3d"
        bar_col = "#4c3d7a"
        area_top, area_bot = "#a78bfa", "#a78bfa"
        dot_center = "#0d1117"
        pill_text = "#c4b5fd"
        end_pill_bg = "#8b5cf6"
        end_pill_text = "#ffffff"

    # Y gridlines
    y_elems = []
    v = 0
    while v <= y_max:
        gy = py(v)
        dash = "" if v == 0 else ' stroke-dasharray="3 4"'
        y_elems.append(f'    <line x1="{x0:.0f}" y1="{gy:.2f}" x2="{x1:.0f}" y2="{gy:.2f}" stroke="{grid_col}"{dash}/>')
        lbl = f"{v:,}"
        y_elems.append(f'    <text x="{x0 - 12:.0f}" y="{gy + 4.5:.2f}" text-anchor="end">{lbl}</text>')
        v += y_step

    # X axis ticks (7 evenly spaced dates including start and end)
    tick_count = 7
    tick_indices = sorted({round(i * (n - 1) / (tick_count - 1)) for i in range(tick_count)})
    x_elems = []
    for idx in tick_indices:
        tx = px(idx)
        anchor = "start" if idx == 0 else ("end" if idx == n - 1 else "middle")
        x_elems.append(f'    <text x="{tx:.2f}" y="{y_bot + 26:.0f}" text-anchor="{anchor}">{days[idx].strftime("%m/%d")}</text>')

    # Peak callout pill positioned in open space to the left of the jump (avoids rising curve)
    peak_tag = f"{pk_date.strftime('%b %d')}  +{pk_delta}"
    tag_w = 118.0
    tag_h = 26.0
    if pk_x - tag_w - 20.0 >= x0 + 6.0:
        tag_x = pk_x - tag_w - 22.0
        tag_y = max(y_top + 10.0, pk_y - 38.0)
        leader_start_x = tag_x + tag_w
    else:
        tag_x = pk_x + 22.0
        tag_y = max(y_top + 10.0, pk_y - 54.0)
        leader_start_x = tag_x
    leader_y = tag_y + tag_h / 2

    # End value pill on right margin
    end_str = f"{total:,}"
    end_w = max(44.0, len(end_str) * 9.5 + 16.0)
    end_x = x1 + 10.0
    end_y = max(y_top, min(y_bot - 24.0, last_y - 12.0))

    span_label = f"{days[0].strftime('%Y-%m-%d')} – {collected_date.strftime('%Y-%m-%d')} · UTC"
    desc_text = (
        f"按 UTC 日期累计，{days[0].isoformat()} 至 {collected_date.isoformat()}。"
        f"共 {total} 个 Star，单日最高为 {pk_date.isoformat()}（+{pk_delta}）。"
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
  <title id="title">AI 娘设定图集 · Star 曲线</title>
  <desc id="desc">{desc_text}</desc>
  <defs>
    <clipPath id="card-clip">
      <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="14"/>
    </clipPath>
    <linearGradient id="area-fill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{area_top}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{area_bot}" stop-opacity="0.01"/>
    </linearGradient>
  </defs>

  <g clip-path="url(#card-clip)">
    <rect x="0" y="0" width="{W}" height="{H}" fill="{bg}"/>
    <rect x="0" y="0" width="{W}" height="96" fill="{header_bg}"/>
    <line x1="0" y1="96" x2="{W}" y2="96" stroke="{divider}" stroke-width="1"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="14" fill="none" stroke="{border}" stroke-width="1.5"/>

  <g font-family="system-ui, -apple-system, Segoe UI, sans-serif" font-variant-numeric="tabular-nums">
    <!-- Header left -->
    <path d="M34 25l2.2 5.8L42 33l-5.8 2.2L34 41l-2.2-5.8L26 33l5.8-2.2z" fill="{accent}"/>
    <text x="50" y="38" font-size="13" font-weight="650" letter-spacing="1.6" fill="{sub_col}">STAR HISTORY</text>
    <text x="28" y="79" font-size="38" font-weight="750" letter-spacing="-1.2" fill="{title_col}">{total:,}</text>
    <rect x="{28 + len(f'{total:,}') * 23 + 12}" y="53" width="84" height="24" rx="12" fill="{accent_soft}"/>
    <text x="{28 + len(f'{total:,}') * 23 + 54}" y="69.5" text-anchor="middle" font-size="12.5" font-weight="650" fill="{pill_text}">7D +{last_7_gain}</text>

    <!-- Header right metadata -->
    <text x="{W - 28}" y="38" text-anchor="end" font-size="13" font-weight="600" fill="{title_col}">lmy414/ai-chan-sheets</text>
    <text x="{W - 28}" y="60" text-anchor="end" font-size="12.5" fill="{sub_col}">{span_label}</text>
    <text x="{W - 28}" y="79" text-anchor="end" font-size="12" fill="{sub_col}">Peak day: {pk_date.strftime('%Y-%m-%d')} (+{pk_delta}) · Bars show daily gain</text>

    <!-- Axes & grid -->
    <g fill="{sub_col}" font-size="12.5">
{chr(10).join(y_elems)}
{chr(10).join(x_elems)}
    </g>

    <!-- Daily gain subtle bars -->
    <g fill="{bar_col}" opacity="0.48">
{chr(10).join(bar_rects)}
    </g>

    <!-- Cumulative area & smooth curve -->
    <path d="{area_d}" fill="url(#area-fill)"/>
    <path d="{line_d}" fill="none" stroke="{accent}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>

    <!-- Peak marker & callout -->
    <line x1="{pk_x:.2f}" y1="{pk_y:.2f}" x2="{pk_x:.2f}" y2="{y_bot:.2f}" stroke="{accent}" stroke-opacity="0.4" stroke-dasharray="2.5 3.5"/>
    <path d="M{leader_start_x:.2f} {leader_y:.2f} L{pk_x:.2f} {pk_y:.2f}" fill="none" stroke="{accent}" stroke-opacity="0.55" stroke-width="1.2"/>
    <rect x="{tag_x:.2f}" y="{tag_y:.2f}" width="{tag_w:.0f}" height="{tag_h:.0f}" rx="13" fill="{accent_soft}"/>
    <text x="{tag_x + tag_w / 2:.2f}" y="{tag_y + 17.5:.2f}" text-anchor="middle" font-size="12.5" font-weight="650" fill="{pill_text}">{peak_tag}</text>
    <circle cx="{pk_x:.2f}" cy="{pk_y:.2f}" r="4.2" fill="{dot_center}" stroke="{accent}" stroke-width="2.4"/>

    <!-- Latest endpoint & value badge -->
    <circle cx="{last_x:.2f}" cy="{last_y:.2f}" r="9.5" fill="{accent}" opacity="0.18"/>
    <circle cx="{last_x:.2f}" cy="{last_y:.2f}" r="4.8" fill="{dot_center}" stroke="{accent}" stroke-width="2.6"/>
    <rect x="{end_x:.2f}" y="{end_y:.2f}" width="{end_w:.0f}" height="24" rx="6" fill="{end_pill_bg}"/>
    <text x="{end_x + end_w / 2:.2f}" y="{end_y + 16.2:.2f}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{end_pill_text}">{end_str}</text>

    <!-- Footer note -->
    <text x="{x0:.0f}" y="{H - 16}" font-size="11.5" fill="{sub_col}">Auto-updated daily via GitHub Actions · Source: GitHub Stargazers API</text>
  </g>
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Update docs/star-history.{json,svg,-dark.svg}")
    parser.add_argument("--repo", default=REPO_DEFAULT, help="GitHub repository (owner/name)")
    parser.add_argument("--timestamps-file", help="Optional local newline-delimited ISO timestamps file")
    parser.add_argument("--out-dir", default="docs", help="Output directory (default: docs)")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    now_utc = datetime.now(timezone.utc)
    if args.timestamps_file:
        lines = [l.strip() for l in Path(args.timestamps_file).read_text(encoding="utf-8").splitlines() if l.strip()]
        timestamps = lines
        repo_count = len(lines)
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        timestamps, repo_count = fetch_stargazers(args.repo, token)

    counts = Counter(ts[:10] for ts in timestamps)
    end_d = max(now_utc.date(), date.fromisoformat(max(counts))) if counts else now_utc.date()
    days: list[date] = []
    cur = START_DATE
    while cur <= end_d:
        days.append(cur)
        cur += timedelta(days=1)

    daily = {d.isoformat(): counts.get(d.isoformat(), 0) for d in days}
    total = len(timestamps)

    payload = {
        "repository": args.repo,
        "collected_at_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "timezone": "UTC",
        "stargazers_source": f"https://api.github.com/repos/{args.repo}/stargazers",
        "stargazers_accept": "application/vnd.github.star+json",
        "listed_stargazers": total,
        "repository_stargazers_count": repo_count,
        "daily_stars": daily,
    }
    (out_dir / "star-history.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (out_dir / "star-history.svg").write_text(
        render_svg(days, daily, total, end_d, dark=False),
        encoding="utf-8",
    )
    (out_dir / "star-history-dark.svg").write_text(
        render_svg(days, daily, total, end_d, dark=True),
        encoding="utf-8",
    )
    print(f"Updated star history: {total} stars (repo count: {repo_count}), {START_DATE}..{end_d}")


if __name__ == "__main__":
    main()

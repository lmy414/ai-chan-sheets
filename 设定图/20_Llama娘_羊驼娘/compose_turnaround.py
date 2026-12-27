"""第 20 条独立三视图。沿用 compose_landscape.py 的 compact 三列网格，省去其他分区。"""
import hashlib
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "05_横版设定板"
FONT = Path(os.environ["WINDIR"]) / "Fonts"
MARGIN, GAP, PAD = 64, 28, 16
STRIPE, HEADER, HEADER_GAP, TITLE = 14, 208, 36, 76
LABEL, BOTTOM, FOOTER = 68, 42, 84
INK, MUTED, LINE = "#272840", "#666B7E", "#E1E2EE"


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def compose():
    plan = load("制作清单.json")
    section, = plan["sections"]
    assets = []
    for key in plan["tasks"]:
        record = f"生成记录/{key}.json"
        rec = load(record)
        path = ROOT / rec["output"]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert rec["status"] == "success" and digest == rec["output_sha256"]
        with Image.open(path) as im:
            im.verify()
            assert list(im.size) == rec["dimensions"]
            assets.append(dict(id=key, selected_task=key, label=rec["label"], group=rec["group"],
                               path=rec["output"], dimensions=list(im.size), mode=im.mode, sha256=digest,
                               model_requested=rec["model"], quality_requested=rec["quality"],
                               size_requested=rec["size"], returned_model=rec["returned_model"],
                               returned_settings=rec["returned_settings"], inferred_details=True,
                               prompt_file=f"提示词/{key}.json", generation_record=record))
    assert len(assets) == len({a["sha256"] for a in assets}) == 3
    cw = max(a["dimensions"][0] for a in assets) + 2 * PAD
    ch = max(a["dimensions"][1] for a in assets) + LABEL + BOTTOM
    sy = STRIPE + MARGIN + HEADER + HEADER_GAP
    cy = sy + TITLE
    width, height = 2 * MARGIN + 3 * cw + 2 * GAP, cy + ch + FOOTER
    assert 1.3 <= width / height <= 2.4
    board = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(board)
    accent = plan["accent"]
    left, right, top = MARGIN, width - MARGIN, STRIPE + MARGIN

    def text(x, y, value, size, color=INK, bold=False, align="l"):
        face = ImageFont.truetype(str(FONT / ("msyhbd.ttc" if bold else "msyh.ttc")), size)
        draw.text((x, y), value, font=face, fill=color, anchor=align + "m")

    draw.rectangle((0, 0, width, STRIPE), fill=accent)
    draw.rounded_rectangle((left, top, right, top + HEADER), 28, "#F6F7FC", LINE, 3)
    draw.rounded_rectangle((left, top, left + 20, top + HEADER), 8, accent)
    draw.rounded_rectangle((left + 60, top + 34, left + 432, top + 106), 36, accent)
    text(left + 246, top + 69, plan["form_badge"], 36, "white", True, "m")
    text(left + 476, top + 65, plan["board_title"], 76, bold=True)
    text(right - 48, top + 69, f"{width:,} × {height:,} px   ·   3 张 1:1", 39, MUTED, align="r")
    text(left + 64, top + 151, plan["board_subtitle"], 40, MUTED)
    text(left, sy + 27, section["title"], 48, "#6767A9", True)
    text(right, sy + 30, section["note"], 34, MUTED, align="r")
    draw.line((left, sy + TITLE - 16, right, sy + TITLE - 16), fill=LINE, width=4)
    placements, checks = [], []
    for i, a in enumerate(assets):
        cx = left + i * (cw + GAP)
        w, h = a["dimensions"]
        x, y = cx + (cw - w) // 2, cy + LABEL + (ch - LABEL - BOTTOM - h) // 2
        draw.rounded_rectangle((cx, cy, cx + cw, cy + ch), 24, "#FAFAFD", LINE, 3)
        text(cx + cw // 2, cy + 34, a["label"], 44, bold=True, align="m")
        with Image.open(ROOT / a["path"]) as im:
            white = Image.new("RGBA", im.size, "white")
            white.alpha_composite(im.convert("RGBA"))
            rgb = white.convert("RGB")
        board.paste(rgb, (x, y))
        assert board.crop((x, y, x + w, y + h)).tobytes() == rgb.tobytes()
        text(cx + cw // 2, cy + ch - 22, f"{w} × {h} px · 1:1", 28, MUTED, align="m")
        box = dict(id=a["id"], x=x, y=y, width=w, height=h, scale=1.0)
        placements.append(dict(**box, group=section["group"], file=a["path"], cell=[cx, cy, cw, ch]))
        checks.append(dict(**box, pixel_match=True))
    text(left, height - 42, plan["footnote"], 32, MUTED)
    OUT.mkdir(exist_ok=True)
    board.save(OUT / plan["native_name"])
    preview = board.copy()
    preview.thumbnail((4200, 4200), Image.Resampling.LANCZOS)
    preview.save(OUT / plan["preview_name"], quality=92, subsampling=0)
    section.update(x=left, y=sy, width=right - left, height=TITLE + ch, count=3,
                   bounds=[left - 24, sy - 20, right + 24, cy + ch + 20])
    index = dict(character=plan["character"], orientation="landscape", layout_mode=plan["layout_mode"],
                 board_dimensions=board.size, board_aspect_ratio=round(width / height, 4),
                 preview_dimensions=preview.size, native_file=plan["native_name"], preview_file=plan["preview_name"],
                 original_scale=1.0, geometry_resized=False, geometry_cropped=False,
                 alpha_compositing="透明像素合成白底", sections=[section], selections={},
                 assets=assets, placements=placements, verification=checks)
    (OUT / "拼接布局与素材索引.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    compose()

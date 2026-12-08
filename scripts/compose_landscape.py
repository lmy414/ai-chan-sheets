#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""通用横版设定板拼接脚本，只依赖 Pillow。

用法：
    python compose_landscape.py <角色工程目录>

工程目录里需要有 制作清单.json、生成记录（00_生成记录或生成记录）以及各分区素材。
产出写入该目录下的 05_横版设定板/：

  05_横版设定板/<native_name>      原像素 PNG
  05_横版设定板/<preview_name>     浏览预览 JPG（长边 <= 4200）
  05_横版设定板/拼接布局与素材索引.json

与常见竖版设定板的区别：画布为横版（宽 > 高），每个分区只占一行，
行内素材从左到右排开，不做换行。
"""
import hashlib
import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

if len(sys.argv) < 2:
    sys.exit("用法：python compose_landscape.py <角色工程目录>")

ROOT = Path(sys.argv[1]).resolve()
assert (ROOT / "制作清单.json").is_file(), f"目录里没有制作清单.json：{ROOT}"

OUT = ROOT / "05_横版设定板"
OUT.mkdir(exist_ok=True)
Image.MAX_IMAGE_PIXELS = None

FONT_DIR = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
FONT_PATH = FONT_DIR / "msyh.ttc"
FONT_BOLD = FONT_DIR / "msyhbd.ttc"
assert FONT_PATH.is_file(), (
    f"缺少中文字体：{FONT_PATH}。设定板文字用微软雅黑，"
    "非 Windows 环境请自行改成系统里的中文字体路径。")


def font(size, bold=False):
    path = FONT_BOLD if (bold and FONT_BOLD.is_file()) else FONT_PATH
    return ImageFont.truetype(str(path), size)


def fit_font(draw, text, max_width, start, minimum=22, bold=False, step=2):
    """返回能在 max_width 内放下的最大字号；放不下时按 step 递减。"""
    size = start
    while size > minimum:
        f = font(size, bold=bold)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= step
    return font(minimum, bold=bold)


manifest = json.loads((ROOT / "制作清单.json").read_text(encoding="utf-8"))
selections = manifest.get("selections", {})
# 工程目录使用 00_ 前缀，仓库交付目录使用简短名称。
record_dir = ROOT / ("00_生成记录" if (ROOT / "00_生成记录").is_dir() else "生成记录")
prompt_dir = "00_提示词" if (ROOT / "00_提示词").is_dir() else "提示词"

assets = []
for task_id in manifest["tasks"]:
    selected = selections.get(task_id, task_id)
    rec = json.loads((record_dir / (selected + ".json")).read_text(encoding="utf-8"))
    assert rec["status"] == "success", f"素材尚未完成：{selected}"
    path = (ROOT / rec["group"] / Path(rec["output"]).name).resolve()
    assert path.is_relative_to(ROOT) and path.is_file(), f"素材缺失：{path}"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == rec["output_sha256"], f"原图已变动：{path}"
    with Image.open(path) as im:
        im.verify()
    with Image.open(path) as im:
        assert list(im.size) == rec["dimensions"], f"尺寸与记录不一致：{path}"
        size, mode = im.size, im.mode
    label = rec.get("label") or task_id.split("_", 2)[-1]
    assets.append(dict(id=task_id, selected_task=selected, label=label,
                       group=rec["group"], path=path.relative_to(ROOT).as_posix(),
                       dimensions=list(size), mode=mode, sha256=digest,
                       model_requested=rec["model"], quality_requested=rec["quality"],
                       size_requested=rec["size"], returned_model=rec.get("returned_model"),
                       returned_settings=rec.get("returned_settings"),
                       inferred_details=rec.get("inferred_details", False),
                       prompt_file=f"{prompt_dir}/{selected}.json",
                       generation_record=f"{record_dir.name}/{selected}.json"))

assert len(assets) == len(manifest["tasks"]), "素材数量与清单不一致"
assert len({a["sha256"] for a in assets}) == len(assets), "存在重复素材（sha256 相同）"

def find_repo_root(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "参考原图").is_dir() and (p / "scripts").is_dir():
            return p
    return start


def draw_wrapped_text(draw, text, x, y, max_w, f, fill, line_gap=10, max_lines=None):
    """按字符宽度自动折行绘制中英文混合文本，返回绘制后的 y 坐标。"""
    lines = []
    for para in text.splitlines():
        if not para:
            lines.append("")
            continue
        cur = ""
        for ch in para:
            cand = cur + ch
            if cur and draw.textlength(cand, font=f) > max_w:
                lines.append(cur)
                cur = ch
            else:
                cur = cand
        if cur:
            lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        if lines and len(lines[-1]) > 2:
            lines[-1] = lines[-1][:-1] + "…"
    bbox = f.getbbox("国Ag")
    line_h = (bbox[3] - bbox[1]) + line_gap
    cy = y
    for line in lines:
        if line:
            draw.text((x, cy), line, font=f, fill=fill)
        cy += line_h
    return cy


def compose_compact(manifest, selections, assets, record_dir):
    """新版紧致横版网格拼板：尽量消除大片留白，同时严格保持 1:1 原生像素。"""
    MARGIN = 64
    TOP_STRIPE = 14
    GAP_X = 28
    GAP_Y = 28
    PAD_X = 16
    LABEL_H = 68
    CELL_BOTTOM = 42
    TITLE_H = 76
    SEC_GAP_X = 56
    SEC_GAP_Y = 44
    FOOTER_H = 68
    COL_BG = "#FAFAFD"
    COL_LINE = "#E1E2EE"
    PANEL_BG = "#F6F7FC"
    INK = "#272840"
    PURPLE = "#6767A9"
    MUTED = "#666B7E"
    ACCENT = manifest.get("accent", "#8E6FC0")

    sec_by_group = {s["group"]: s for s in manifest["sections"]}
    by_group = {}
    for s in manifest["sections"]:
        g_assets = [a for a in assets if a["group"] == s["group"]]
        assert g_assets, f"分区没有素材：{s['group']}"
        by_group[s["group"]] = g_assets

    assert set(by_group.keys()) == {"01_三视图", "02_表情", "03_服装", "04_道具细节"}, (
        "compact 模式需要标准四分区：01_三视图 / 02_表情 / 03_服装 / 04_道具细节"
    )

    def grid_spec(group, cols):
        g_assets = by_group[group]
        cw = max(a["dimensions"][0] for a in g_assets) + PAD_X * 2
        ch = max(a["dimensions"][1] for a in g_assets) + LABEL_H + CELL_BOTTOM
        rows_cnt = (len(g_assets) + cols - 1) // cols
        w = cols * cw + (cols - 1) * GAP_X
        h = TITLE_H + rows_cnt * ch + (rows_cnt - 1) * GAP_Y
        return dict(group=group, sec=sec_by_group[group], assets=g_assets,
                    cols=cols, rows=rows_cnt, cw=cw, ch=ch, w=w, h=h)

    gA = grid_spec("01_三视图", 3)
    gB = grid_spec("02_表情", 4)
    gC = grid_spec("03_服装", 4)
    gD = grid_spec("04_道具细节", 7)

    top_w = gA["w"] + SEC_GAP_X + gB["w"]
    block_w = max(top_w, gD["w"])
    board_w = MARGIN * 2 + block_w

    # 上带：右侧 B (4x2) 决定高度；左侧上方放标题信息卡，下方放 A (3x1)，底部严格齐平
    band1_y = TOP_STRIPE + MARGIN
    hdr_gap = 36
    hdr_min_h = 460
    if gB["h"] >= gA["h"] + hdr_min_h + hdr_gap:
        band1_h = gB["h"]
        hdr_h = band1_h - gA["h"] - hdr_gap
        a_y = band1_y + hdr_h + hdr_gap
        b_y = band1_y
    else:
        hdr_h = hdr_min_h
        band1_h = max(gA["h"] + hdr_h + hdr_gap, gB["h"])
        a_y = band1_y + hdr_h + hdr_gap
        b_y = band1_y + (band1_h - gB["h"]) // 2

    top_x0 = MARGIN + (block_w - top_w) // 2
    a_x = top_x0
    b_x = a_x + gA["w"] + SEC_GAP_X

    # 中带：04_道具细节 7 列满宽一字排开
    band2_y = band1_y + band1_h + SEC_GAP_Y
    d_x = MARGIN + (block_w - gD["w"]) // 2
    d_y = band2_y

    # 下带：左侧 03_服装 4 列 + 右侧 3 列参考原图与设定档案卡（与服装区底齐平）
    band3_y = band2_y + gD["h"] + SEC_GAP_Y
    c_x = top_x0
    c_y = band3_y
    info_x = c_x + gC["w"] + SEC_GAP_X
    info_w = (top_x0 + top_w) - info_x
    info_y = c_y
    info_h = gC["h"]

    board_h = band3_y + gC["h"] + FOOTER_H + 16
    assert board_w > board_h, f"未满足横版要求：{board_w} x {board_h}"

    placements = []
    section_layout = []

    def place_grid(g, sx, sy):
        section_layout.append(dict(
            group=g["group"], title=g["sec"]["title"], note=g["sec"].get("note", ""),
            x=sx, y=sy, width=g["w"], height=g["h"],
            line_y=sy + TITLE_H - 16, count=len(g["assets"]),
            bounds=[max(0, sx - 24), max(0, sy - 20),
                    min(board_w, sx + g["w"] + 24), min(board_h, sy + g["h"] + 20)],
        ))
        grid_y0 = sy + TITLE_H
        for idx, asset in enumerate(g["assets"]):
            r_i, c_i = divmod(idx, g["cols"])
            cell_x = sx + c_i * (g["cw"] + GAP_X)
            cell_y = grid_y0 + r_i * (g["ch"] + GAP_Y)
            w, h = asset["dimensions"]
            x = cell_x + PAD_X + (g["cw"] - PAD_X * 2 - w) // 2
            y = cell_y + LABEL_H + (g["ch"] - LABEL_H - CELL_BOTTOM - h) // 2
            placements.append(dict(
                id=asset["id"], file=asset["path"], group=asset["group"],
                x=x, y=y, width=w, height=h, scale=1.0,
                cell=[cell_x, cell_y, g["cw"], g["ch"]],
            ))

    place_grid(gA, a_x, a_y)
    place_grid(gB, b_x, b_y)
    place_grid(gD, d_x, d_y)
    place_grid(gC, c_x, c_y)

    board = Image.new("RGB", (board_w, board_h), "white")
    draw = ImageDraw.Draw(board)
    draw.rectangle((0, 0, board_w, TOP_STRIPE), fill=ACCENT)

    # ---- 绘制左上标题与规格信息面板 ----
    draw.rounded_rectangle((a_x, band1_y, a_x + gA["w"], band1_y + hdr_h),
                           radius=28, fill=PANEL_BG, outline=COL_LINE, width=3)
    draw.rounded_rectangle((a_x, band1_y, a_x + 20, band1_y + hdr_h),
                           radius=8, fill=ACCENT)
    hx = a_x + 68
    hw = gA["w"] - 120
    hy = band1_y + 44

    tag_text = manifest.get("form_badge") or "紧致横版设定板 · 1:1 原生像素"
    tag_font = font(42, bold=True)
    tag_w = int(draw.textlength(tag_text, font=tag_font)) + 52
    draw.rounded_rectangle((hx, hy, hx + tag_w, hy + 72), radius=36, fill=ACCENT)
    draw.text((hx + 26, hy + 10), tag_text, font=tag_font, fill="white")

    spec_text = f"横版 {board_w:,} × {board_h:,} px  ·  宽高比 {board_w / board_h:.2f} : 1  ·  22 张 1:1"
    spec_font = fit_font(draw, spec_text, hw - tag_w - 36, 40, minimum=24)
    spec_w = draw.textlength(spec_text, font=spec_font)
    draw.text((a_x + gA["w"] - 52 - spec_w, hy + 14), spec_text, font=spec_font, fill=MUTED)

    hy += 102
    title_font = fit_font(draw, manifest["board_title"], hw, 112, minimum=52, bold=True)
    draw.text((hx, hy), manifest["board_title"], font=title_font, fill=INK)
    hy += title_font.getbbox("国Ag")[3] + 28

    sub_font = fit_font(draw, manifest["board_subtitle"], hw, 48, minimum=26)
    draw.text((hx, hy), manifest["board_subtitle"], font=sub_font, fill=MUTED)
    hy += sub_font.getbbox("国Ag")[3] + 34

    summary_text = manifest.get("board_summary") or manifest.get("unseen_design", "")
    if summary_text:
        sum_font = font(46)
        draw_wrapped_text(draw, summary_text, hx, hy, hw, sum_font, INK, line_gap=18, max_lines=3)

    # ---- 绘制各分区标题栏 ----
    for s in section_layout:
        sx, sy, sw = s["x"], s["y"], s["width"]
        tf = fit_font(draw, s["title"], int(sw * 0.48), 54, minimum=34, bold=True)
        draw.text((sx, sy), s["title"], font=tf, fill=PURPLE)
        if s["note"]:
            nf = fit_font(draw, s["note"], int(sw * 0.50), 34, minimum=22)
            nw = draw.textlength(s["note"], font=nf)
            draw.text((sx + sw - nw, sy + 16), s["note"], font=nf, fill=MUTED)
        draw.line((sx, s["line_y"], sx + sw, s["line_y"]), fill=COL_LINE, width=4)

    # ---- 绘制右下「参考原图与设定档案」面板（严格填满下带右侧 3 列）----
    panel_title = "参考原图对照与核心设定"
    pt_font = fit_font(draw, panel_title, int(info_w * 0.60), 54, minimum=34, bold=True)
    draw.text((info_x, info_y), panel_title, font=pt_font, fill=PURPLE)
    pn_text = manifest.get("source_credit", "原始立绘与配色色卡")
    pn_font = fit_font(draw, pn_text, int(info_w * 0.42), 32, minimum=20)
    pn_w = draw.textlength(pn_text, font=pn_font)
    draw.text((info_x + info_w - pn_w, info_y + 18), pn_text, font=pn_font, fill=MUTED)
    draw.line((info_x, info_y + TITLE_H - 16, info_x + info_w, info_y + TITLE_H - 16),
              fill=COL_LINE, width=4)

    card_y0 = info_y + TITLE_H
    card_h = info_h - TITLE_H
    draw.rounded_rectangle((info_x, card_y0, info_x + info_w, card_y0 + card_h),
                           radius=28, fill=PANEL_BG, outline=COL_LINE, width=3)

    # 左侧放原始参考图等比预览，右侧放色卡与核对要点
    repo_root = find_repo_root(ROOT)
    ref_rel = manifest.get("board_reference_image") or manifest.get("primary_reference")
    ref_path = None
    if ref_rel:
        for cand in [repo_root / ref_rel, ROOT / ref_rel]:
            if cand.is_file():
                ref_path = cand
                break

    pad = 48
    ref_box_w = int(info_w * 0.45) if ref_path else 0
    if ref_path:
        rx0, ry0 = info_x + pad, card_y0 + pad
        rw_max, rh_max = ref_box_w - pad, card_h - pad * 2 - 64
        draw.rounded_rectangle((rx0, ry0, rx0 + rw_max, ry0 + rh_max),
                               radius=20, fill="white", outline=COL_LINE, width=2)
        with Image.open(ref_path) as rim:
            r_rgba = rim.convert("RGBA")
            r_bg = Image.new("RGBA", r_rgba.size, "white")
            r_bg.alpha_composite(r_rgba)
            r_rgb = r_bg.convert("RGB")
            r_rgb.thumbnail((rw_max - 32, rh_max - 32), Image.Resampling.LANCZOS)
            px = rx0 + (rw_max - r_rgb.width) // 2
            py = ry0 + (rh_max - r_rgb.height) // 2
            board.paste(r_rgb, (px, py))
        rcap = "原始参考立绘对照（仅作参照展示，非 1:1 计分素材）"
        rcap_f = fit_font(draw, rcap, rw_max, 34, minimum=20)
        rcap_w = draw.textlength(rcap, font=rcap_f)
        draw.text((rx0 + (rw_max - rcap_w) / 2, ry0 + rh_max + 16), rcap, font=rcap_f, fill=MUTED)

    tx0 = info_x + ref_box_w + pad
    tw = (info_x + info_w - pad) - tx0
    ty = card_y0 + pad

    palette = manifest.get("palette") or []
    if palette:
        draw.text((tx0, ty), "核心配色色卡", font=font(56, bold=True), fill=INK)
        ty += 84
        cols_p = min(3, max(1, len(palette)))
        sw_gap = 24
        sw_w = (tw - (cols_p - 1) * sw_gap) // cols_p
        sw_h = 160
        for idx_p, item in enumerate(palette[:6]):
            pr, pc = divmod(idx_p, cols_p)
            sx0 = tx0 + pc * (sw_w + sw_gap)
            sy0 = ty + pr * (sw_h + 24)
            color_hex = item["hex"]
            draw.rounded_rectangle((sx0, sy0, sx0 + sw_w, sy0 + sw_h),
                                   radius=20, fill="white", outline=COL_LINE, width=2)
            draw.rounded_rectangle((sx0 + 18, sy0 + 18, sx0 + 142, sy0 + sw_h - 18),
                                   radius=14, fill=color_hex, outline="#D0D3E2", width=2)
            lbl_f = fit_font(draw, item["name"], sw_w - 178, 42, minimum=24, bold=True)
            draw.text((sx0 + 160, sy0 + 28), item["name"], font=lbl_f, fill=INK)
            draw.text((sx0 + 160, sy0 + 92), color_hex.upper(), font=font(34), fill=MUTED)
        rows_p = (min(6, len(palette)) + cols_p - 1) // cols_p
        ty += rows_p * (sw_h + 24) + 38

    notes = manifest.get("design_highlights") or []
    if notes:
        draw.text((tx0, ty), "关键设定核对要点", font=font(56, bold=True), fill=INK)
        ty += 84
        nf = font(46)
        for line in notes:
            if ty > card_y0 + card_h - 240:
                break
            ty = draw_wrapped_text(draw, "• " + line, tx0, ty, tw, nf, INK, line_gap=16, max_lines=2)
            ty += 22

    credit_block = manifest.get("rights") or manifest.get("footnote", "")
    if credit_block and ty < card_y0 + card_h - 100:
        div_y = card_y0 + card_h - 204
        draw.line((tx0, div_y, tx0 + tw, div_y), fill=COL_LINE, width=3)
        draw_wrapped_text(draw, credit_block, tx0, div_y + 24, tw, font(38), MUTED, line_gap=14, max_lines=3)

    # ---- 粘贴全部 22 张 1:1 原生素材并逐字节自检 ----
    by_id = {a["id"]: a for a in assets}
    verification = []
    for place in placements:
        asset = by_id[place["id"]]
        cx, cy, cw, ch = place["cell"]
        draw.rounded_rectangle((cx, cy, cx + cw, cy + ch), radius=24,
                               fill=COL_BG, outline=COL_LINE, width=3)
        label = place["id"].split("_", 2)[-1]
        note = (asset.get("label") or "").strip()
        if note in ("", label):
            note = ""
        label_font = fit_font(draw, label, cw - PAD_X * 2, 44, minimum=22, bold=True)
        lw = draw.textlength(label, font=label_font)
        draw.text((cx + (cw - lw) / 2, cy + 14), label, font=label_font, fill=INK)
        with Image.open(ROOT / asset["path"]) as im:
            rgba = im.convert("RGBA")
            white = Image.new("RGBA", rgba.size, "white")
            white.alpha_composite(rgba)
            original_on_white = white.convert("RGB")
            board.paste(original_on_white, (place["x"], place["y"]))
            patch = board.crop((place["x"], place["y"],
                                place["x"] + place["width"], place["y"] + place["height"]))
            assert patch.tobytes() == original_on_white.tobytes(), f"像素校验失败：{asset['id']}"
        caption = f'{asset["dimensions"][0]} × {asset["dimensions"][1]} px · 1:1'
        if note:
            caption = f"{note} · {caption}"
        cap_font = fit_font(draw, caption, cw - PAD_X * 2, 30, minimum=18)
        cap_w = draw.textlength(caption, font=cap_font)
        draw.text((cx + (cw - cap_w) / 2, cy + ch - CELL_BOTTOM + 6), caption,
                  font=cap_font, fill=MUTED)
        verification.append(dict(id=asset["id"], pixel_match=True, scale=1.0,
                                 x=place["x"], y=place["y"],
                                 width=place["width"], height=place["height"]))

    footnote = manifest["footnote"]
    draw.text((MARGIN, board_h - 58), footnote,
              font=fit_font(draw, footnote, board_w - MARGIN * 2, 32, minimum=20), fill=MUTED)

    native = OUT / manifest["native_name"]
    board.save(native, optimize=False, compress_level=6)

    preview = board.copy()
    preview.thumbnail((4200, 4200), Image.Resampling.LANCZOS)
    preview_path = OUT / manifest["preview_name"]
    preview.save(preview_path, quality=92, subsampling=0)
    assert preview.size[0] > preview.size[1], "预览图未保持横版"

    with Image.open(native) as saved:
        assert saved.size == (board_w, board_h)
        saved.verify()

    layout = dict(
        character=manifest["character"], orientation="landscape",
        board_dimensions=[board_w, board_h],
        board_aspect_ratio=round(board_w / board_h, 4),
        preview_dimensions=list(preview.size),
        native_file=native.name, preview_file=preview_path.name,
        original_scale=1.0, geometry_resized=False, geometry_cropped=False,
        alpha_compositing="原图透明像素合成白底，独立原图保持原文件",
        layout_mode="compact（紧凑横版网格：左三视图+右4×2表情 / 中7列道具 / 左4列服装+右参考档案）",
        sections=[dict(group=s["group"], title=s["title"], note=s["note"],
                       x=s["x"], y=s["y"], width=s["width"], height=s["height"],
                       bounds=s["bounds"], count=s["count"]) for s in section_layout],
        selections=selections, assets=assets, placements=placements,
        verification=verification,
    )
    (OUT / "拼接布局与素材索引.json").write_text(
        json.dumps(layout, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(dict(status="success", layout_mode="compact",
                          native=str(native), preview=str(preview_path),
                          dimensions=[board_w, board_h],
                          aspect_ratio=round(board_w / board_h, 3),
                          preview_dimensions=list(preview.size),
                          asset_count=len(assets), pixel_match_count=len(verification)),
                     ensure_ascii=False))
    sys.exit(0)


if manifest.get("layout_mode") == "compact":
    compose_compact(manifest, selections, assets, record_dir)

# ---------------------------------------------------------------- 横版布局参数
MARGIN = 110
GAP_X = 56
GAP_Y = 56
PAD_X = 28
LABEL_H = 92
CELL_BOTTOM = 56
TITLE_H = 96
COL_BG = "#FAFAFD"
COL_LINE = "#E1E2EE"
INK = "#272840"
PURPLE = "#6767A9"
MUTED = "#666B7E"
ACCENT = manifest.get("accent", "#8E6FC0")

rows = []
for sec in manifest["sections"]:
    group_assets = [a for a in assets if a["group"] == sec["group"]]
    assert group_assets, f"分区没有素材：{sec['group']}"
    cell_w = max(a["dimensions"][0] for a in group_assets) + PAD_X * 2
    cell_h = max(a["dimensions"][1] for a in group_assets) + LABEL_H + CELL_BOTTOM
    row_w = len(group_assets) * cell_w + (len(group_assets) - 1) * GAP_X
    rows.append(dict(sec=sec, assets=group_assets, cell_w=cell_w, cell_h=cell_h,
                     row_w=row_w, count=len(group_assets)))

block_w = max(r["row_w"] for r in rows)
board_w = MARGIN * 2 + block_w
HEADER_H = 268
FOOTER_H = 132

cursor = HEADER_H
placements = []
section_layout = []
for r in rows:
    sec = r["sec"]
    section_layout.append(dict(group=sec["group"], title=sec["title"], note=sec.get("note", ""),
                               y=cursor, line_y=cursor + TITLE_H - 18,
                               row_width=r["row_w"], count=r["count"]))
    cursor += TITLE_H
    row_x0 = MARGIN + (block_w - r["row_w"]) // 2
    for i, asset in enumerate(r["assets"]):
        cell_x = row_x0 + i * (r["cell_w"] + GAP_X)
        cell_y = cursor
        w, h = asset["dimensions"]
        x = cell_x + PAD_X + (r["cell_w"] - PAD_X * 2 - w) // 2
        y = cell_y + LABEL_H + (r["cell_h"] - LABEL_H - CELL_BOTTOM - h) // 2
        placements.append(dict(id=asset["id"], file=asset["path"], group=asset["group"],
                               x=x, y=y, width=w, height=h, scale=1.0,
                               cell=[cell_x, cell_y, r["cell_w"], r["cell_h"]]))
    cursor += r["cell_h"] + GAP_Y

board_h = cursor - GAP_Y + FOOTER_H
assert board_w > board_h, f"未满足横版要求：{board_w} x {board_h}"

board = Image.new("RGB", (board_w, board_h), "white")
draw = ImageDraw.Draw(board)
draw.rectangle((0, 0, board_w, 16), fill=ACCENT)
info = f"横版 {board_w} × {board_h} px\n宽高比 {board_w / board_h:.2f} : 1"
info_font = fit_font(draw, max(info.split("\n"), key=len), int(board_w * 0.20), 44, minimum=26)
info_w = max(draw.textlength(line, font=info_font) for line in info.split("\n"))
head_right = board_w - MARGIN - info_w - 60
title_font = fit_font(draw, manifest["board_title"], head_right - MARGIN, 112,
                      minimum=48, bold=True)
draw.text((MARGIN, 62), manifest["board_title"], font=title_font, fill=INK)
subtitle_font = fit_font(draw, manifest["board_subtitle"], head_right - MARGIN, 48, minimum=24)
draw.text((MARGIN, 200), manifest["board_subtitle"], font=subtitle_font, fill=MUTED)
draw.multiline_text((board_w - MARGIN - info_w, 74), info, font=info_font, fill=MUTED,
                    spacing=12, align="right")

for s in section_layout:
    title_font = fit_font(draw, s["title"], int(board_w * 0.4), 68, minimum=40, bold=True)
    draw.text((MARGIN, s["y"]), s["title"], font=title_font, fill=PURPLE)
    if s["note"]:
        note_avail = board_w - MARGIN * 2 - int(board_w * 0.42)
        note_font = fit_font(draw, s["note"], note_avail, 40, minimum=24)
        note_w = draw.textlength(s["note"], font=note_font)
        draw.text((board_w - MARGIN - note_w, s["y"] + 24), s["note"],
                  font=note_font, fill=MUTED)
    draw.line((MARGIN, s["line_y"], board_w - MARGIN, s["line_y"]), fill=COL_LINE, width=4)

by_id = {a["id"]: a for a in assets}
verification = []
for place in placements:
    asset = by_id[place["id"]]
    cx, cy, cw, ch = place["cell"]
    draw.rounded_rectangle((cx, cy, cx + cw, cy + ch), radius=28,
                           fill=COL_BG, outline=COL_LINE, width=3)
    # 标签统一取任务名后缀，保证各行排版一致；记录里的补充说明放到底部小字。
    label = place["id"].split("_", 2)[-1]
    note = (asset.get("label") or "").strip()
    if note in ("", label):
        note = ""
    label_font = fit_font(draw, label, cw - PAD_X * 2, 50, minimum=22, bold=True)
    lw = draw.textlength(label, font=label_font)
    draw.text((cx + (cw - lw) / 2, cy + 22), label, font=label_font, fill=INK)
    with Image.open(ROOT / asset["path"]) as im:
        rgba = im.convert("RGBA")
        white = Image.new("RGBA", rgba.size, "white")
        white.alpha_composite(rgba)
        original_on_white = white.convert("RGB")
        board.paste(original_on_white, (place["x"], place["y"]))
        patch = board.crop((place["x"], place["y"],
                            place["x"] + place["width"], place["y"] + place["height"]))
        assert patch.tobytes() == original_on_white.tobytes(), f"像素校验失败：{asset['id']}"
    caption = f'{asset["dimensions"][0]} × {asset["dimensions"][1]} px · 独立原图 1:1'
    if note:
        caption = f"{note}　·　{caption}"
    cap_font = fit_font(draw, caption, cw - PAD_X * 2, 34, minimum=18)
    cap_w = draw.textlength(caption, font=cap_font)
    draw.text((cx + (cw - cap_w) / 2, cy + ch - CELL_BOTTOM + 8), caption,
              font=cap_font, fill=MUTED)
    verification.append(dict(id=asset["id"], pixel_match=True, scale=1.0,
                             x=place["x"], y=place["y"],
                             width=place["width"], height=place["height"]))

footnote = manifest["footnote"]
draw.text((MARGIN, board_h - 92), footnote,
          font=fit_font(draw, footnote, board_w - MARGIN * 2, 38, minimum=24), fill=MUTED)

native = OUT / manifest["native_name"]
board.save(native, optimize=False, compress_level=6)

preview = board.copy()
preview.thumbnail((4200, 4200), Image.Resampling.LANCZOS)
preview_path = OUT / manifest["preview_name"]
preview.save(preview_path, quality=92, subsampling=0)
assert preview.size[0] > preview.size[1], "预览图未保持横版"

with Image.open(native) as saved:
    assert saved.size == (board_w, board_h)
    saved.verify()

layout = dict(character=manifest["character"], orientation="landscape",
              board_dimensions=[board_w, board_h],
              board_aspect_ratio=round(board_w / board_h, 4),
              preview_dimensions=list(preview.size),
              native_file=native.name, preview_file=preview_path.name,
              original_scale=1.0, geometry_resized=False, geometry_cropped=False,
              alpha_compositing="原图透明像素合成白底，独立原图保持原文件",
              layout_mode="分区横向并排，每分区一行，行内从左到右",
              sections=[dict(group=s["group"], title=s["title"], note=s["note"],
                             y=s["y"], count=s["count"]) for s in section_layout],
              selections=selections, assets=assets, placements=placements,
              verification=verification)
(OUT / "拼接布局与素材索引.json").write_text(
    json.dumps(layout, ensure_ascii=False, indent=2), encoding="utf-8")

print(json.dumps(dict(status="success", native=str(native), preview=str(preview_path),
                      dimensions=[board_w, board_h],
                      aspect_ratio=round(board_w / board_h, 3),
                      preview_dimensions=list(preview.size),
                      asset_count=len(assets), pixel_match_count=len(verification)),
                 ensure_ascii=False))

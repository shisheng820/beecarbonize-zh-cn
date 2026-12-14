# -*- coding: utf-8 -*-
"""Generate crisp side-by-side before/after (EN vs ZH-CN) comparison images for Baidu Tieba & GitHub README."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

PROJ = pathlib.Path(__file__).resolve().parent.parent
EN_DIR = PROJ / "verification_evidence_en"
ZH_DIR = PROJ / "verification_evidence"
OUT_DIR = PROJ / "verification_comparisons"
FONT_PATH = next((PROJ / "vendor/fonts/LxgwMarkerGothic").rglob("LXGWMarkerGothic-Regular.ttf"))

PAIRS = [
    ("01_main_menu.png", "compare_01_main_menu.png", "主菜单对比：保留原版 Logo 字体 + 霞鹜漫黑圆体精配"),
    ("02_settings_panel.png", "compare_02_settings.png", "设置面板对比：原生注入“简中”按钮与开关汉化，随时一键切回英文"),
    ("03_help_screen.png", "compare_03_help.png", "帮助指南对比：1:1 匹配原版手绘黑色描边材质与内嵌图标"),
    ("04_encyclopedia_card.png", "compare_04_encyclopedia.png", "百科卡牌详情对比：思源黑体精校 + 硬编码“220秒”单位修复"),
    ("07_gameplay_sector_panel.png", "compare_05_gameplay_sector.png", "实机牌桌与领域面板对比：人文社会 / 生态系统 / 科学实时汉化"),
    ("08_gameplay_resource_panel.png", "compare_06_gameplay_resource.png", "实机资源面板对比：修复原版漏配“Production → 生产资源”与动态数值拼接"),
]


def make_compare(en_path: pathlib.Path, zh_path: pathlib.Path, out_path: pathlib.Path, title: str):
    en_img = Image.open(en_path).convert("RGB")
    zh_img = Image.open(zh_path).convert("RGB")

    # Resize each panel to 1120x700 (exact 16:10 ratio of 1920x1200) for sharp Tieba viewing
    pw, ph = 1120, 700
    en_r = en_img.resize((pw, ph), Image.Resampling.LANCZOS)
    zh_r = zh_img.resize((pw, ph), Image.Resampling.LANCZOS)

    pad = 28
    header_h = 84
    sub_h = 46
    canvas_w = pad * 3 + pw * 2
    canvas_h = header_h + sub_h + ph + pad

    canvas = Image.new("RGB", (canvas_w, canvas_h), (20, 18, 24))
    draw = ImageDraw.Draw(canvas)

    title_font = ImageFont.truetype(str(FONT_PATH), 34)
    badge_font = ImageFont.truetype(str(FONT_PATH), 26)

    # Top title bar
    draw.rectangle([(0, 0), (canvas_w, header_h)], fill=(30, 26, 36))
    draw.line([(0, header_h), (canvas_w, header_h)], fill=(235, 68, 160), width=3)
    draw.text((pad, 22), title, font=title_font, fill=(248, 245, 240))

    # Sub-labels
    y_sub = header_h + 10
    draw.text((pad, y_sub), "未汉化前（原版英文）", font=badge_font, fill=(175, 175, 185))
    draw.text((pad * 2 + pw, y_sub), "汉化后（v3.0 简体中文精校版）", font=badge_font, fill=(246, 198, 72))

    # Paste panels with subtle border
    y_img = header_h + sub_h
    draw.rectangle([(pad - 2, y_img - 2), (pad + pw + 1, y_img + ph + 1)], outline=(75, 70, 88), width=2)
    draw.rectangle([(pad * 2 + pw - 2, y_img - 2), (pad * 2 + pw * 2 + 1, y_img + ph + 1)], outline=(235, 68, 160), width=2)
    canvas.paste(en_r, (pad, y_img))
    canvas.paste(zh_r, (pad * 2 + pw, y_img))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="PNG", optimize=True)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for src_name, out_name, title in PAIRS:
        make_compare(EN_DIR / src_name, ZH_DIR / src_name, OUT_DIR / out_name, title)
        print(f"Generated {out_name}")


if __name__ == "__main__":
    main()

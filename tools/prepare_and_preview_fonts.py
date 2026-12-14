import json
import pathlib
import urllib.request
import zipfile
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

PROJ_DIR = pathlib.Path(__file__).resolve().parents[1]
VENDOR_DIR = PROJ_DIR / "vendor/fonts"
VENDOR_DIR.mkdir(parents=True, exist_ok=True)
EXT_DIR = PROJ_DIR / "extracted"


def download(url: str, dest: pathlib.Path):
    if not dest.exists():
        print(f"Downloading {dest.name} ...")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, dest.open("wb") as f:
            while True:
                chunk = r.read(1024 * 256)
                if not chunk:
                    break
                f.write(chunk)
    print(f"Ready: {dest.name} ({dest.stat().st_size} bytes)")


def check_coverage(font_path: pathlib.Path, chars: str):
    tt = TTFont(str(font_path))
    cmap = tt.getBestCmap() or {}
    missing = [ch for ch in chars if ord(ch) >= 32 and ord(ch) not in cmap]
    upm = tt["head"].unitsPerEm
    asc = tt["hhea"].ascent
    desc = tt["hhea"].descent
    os2_win_asc = tt["OS/2"].usWinAscent
    os2_win_desc = tt["OS/2"].usWinDescent
    print(f"Font {font_path.name}:")
    print(f"  Total glyphs in cmap : {len(cmap)}")
    print(f"  Missing from game set: {len(missing)} {missing[:20]}")
    print(f"  Metrics: UPM={upm}, hhea=({asc}, {desc}), win=({os2_win_asc}, {os2_win_desc})")
    return missing


def main():
    # 1. Download LXGW Marker Gothic v1.013 (SIL OFL 1.1) - rounded marker display font matching Mix Sassitude
    lxgw_zip = VENDOR_DIR / "LxgwMarkerGothic-v1.013.zip"
    download("https://github.com/lxgw/LxgwMarkerGothic/releases/download/v1.013/LxgwMarkerGothic-v1.013.zip", lxgw_zip)
    lxgw_dir = VENDOR_DIR / "LxgwMarkerGothic"
    if not lxgw_dir.exists():
        with zipfile.ZipFile(lxgw_zip) as zf:
            zf.extractall(lxgw_dir)
    for f in lxgw_dir.rglob("*"):
        if f.is_file():
            print("  LXGW file:", f.relative_to(lxgw_dir), f.stat().st_size)

    # 2. Download Source Han Sans HW SC 2.005R (SIL OFL 1.1) - official Adobe/Google Source Han Sans SC
    shs_zip = VENDOR_DIR / "14_SourceHanSansHWSC.zip"
    download("https://github.com/adobe-fonts/source-han-sans/releases/download/2.005R/14_SourceHanSansHWSC.zip", shs_zip)
    shs_dir = VENDOR_DIR / "SourceHanSansHWSC"
    if not shs_dir.exists():
        with zipfile.ZipFile(shs_zip) as zf:
            zf.extractall(shs_dir)
    for f in shs_dir.rglob("*"):
        if f.is_file():
            print("  SHS file:", f.relative_to(shs_dir), f.stat().st_size)

    # Load required characters from zh_CN_terms.json
    terms_data = json.loads((PROJ_DIR / "dist_data/zh_CN_terms.json").read_text(encoding="utf-8"))
    req_chars = terms_data["preload_characters"]
    cjk_only = "".join(ch for ch in req_chars if ord(ch) > 127)

    lxgw_ttf = next(lxgw_dir.rglob("*.ttf"))
    shs_bold = next(shs_dir.rglob("*Bold.otf"))
    shs_reg = next(shs_dir.rglob("*Regular.otf"))

    check_coverage(lxgw_ttf, cjk_only)
    check_coverage(shs_bold, cjk_only)
    check_coverage(shs_reg, cjk_only)

    # Render visual typography comparison sheet
    canvas = Image.new("RGB", (1100, 520), (34, 38, 46))
    draw = ImageDraw.Draw(canvas)

    f_disp_42 = ImageFont.truetype(str(lxgw_ttf), 42)
    f_disp_30 = ImageFont.truetype(str(lxgw_ttf), 30)
    f_body_28 = ImageFont.truetype(str(shs_bold), 28)
    f_body_22 = ImageFont.truetype(str(shs_reg), 22)

    draw.text((36, 28), "Role 1 [Display / Card Titles / Buttons] -> LXGW Marker Gothic (霞鹜漫黑, SIL OFL 1.1)", fill=(255, 215, 110), font=f_body_22)
    # Draw simulated outlined card title like Mix Sassitude_CZ_SDF_outline
    sample_titles = "22 世纪工业   全球绿洲   生态共生   行星恒温器   临界点   继续游戏"
    for dx in (-2, -1, 0, 1, 2):
        for dy in (-2, -1, 0, 1, 2):
            if dx or dy:
                draw.text((36 + dx, 72 + dy), sample_titles, fill=(0, 0, 0), font=f_disp_30)
    draw.text((36, 72), sample_titles, fill=(255, 255, 255), font=f_disp_30)
    draw.text((36, 126), "欢迎来到地球生态模拟。规则很简单——别让这个世界分崩离析！  +20%  70 秒", fill=(235, 68, 160), font=f_disp_30)

    draw.text((36, 200), "Role 2 [Encyclopedia / Stats / Tooltips] -> Source Han Sans HW SC (思源黑体 SC, SIL OFL 1.1)", fill=(158, 228, 255), font=f_body_22)
    draw.text((36, 245), "升级花费：3 + 2   |   升级耗时：70秒   |   每回合排放量：12   |   受事件 热浪来袭 威胁", fill=(255, 255, 255), font=f_body_28)
    para = (
        "气候变化是指大气中温室气体浓度不断升高所引发的地球长期变暖现象。\n"
        "新一代先进核裂变反应堆（Nuclear 2.0）结构更坚固、发电效率更高，\n"
        "产生的放射性核废料也大幅减少。“30×30”保护目标承诺在 2030 年前保护 30% 的陆地与海洋。"
    )
    draw.multiline_text((36, 305), para, fill=(220, 226, 235), font=f_body_22, spacing=12)

    preview_path = EXT_DIR / "font_refs/chinese_font_pairing_preview.png"
    canvas.save(preview_path)
    print("Saved preview:", preview_path)


if __name__ == "__main__":
    main()

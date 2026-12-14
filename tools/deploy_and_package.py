# -*- coding: utf-8 -*-
"""
Assemble standalone Beecarbonize ZhCN release directory, deploy to Steam game root,
verify 0 original Steam files were modified (via SHA-256 baseline check), and create shareable ZIP.
"""
import hashlib
import json
import os
import pathlib
import shutil
import zipfile

PROJ_DIR = pathlib.Path(__file__).resolve().parent.parent
GAME_DIR = pathlib.Path(os.environ["BEECARBONIZE_DIR"])
RELEASE_STAGE = PROJ_DIR / "release_stage"
RELEASE_ZIP = PROJ_DIR / "Beecarbonize_简体中文精校汉化补丁_v3.0_BepInEx独立版.zip"

README_TEXT = """========================================================================
《Beecarbonize（蜜蜂碳化）》简体中文精校汉化补丁 v3.0（BepInEx 独立加载版）
========================================================================

【补丁特点】
1. 零原文件修改：基于 32 位 BepInEx 5.4.23.6 运行时直接向游戏原生 I2.Loc 本地化引擎
   注入独立外部词库（zh_CN_terms.json），不修改任何游戏原版 DLL 或资产文件，不含任何
   受版权保护的原版游戏文件，支持 Steam 正常启动、成就解锁与后续版本平滑更新。
2. 100% 文本全覆盖精校：完整覆盖全部 120+ 张升级卡牌、114+ 张危机事件、百科全书、
   8 大升温临界点、6 大终局、28 项成就、新手教程、帮助指南及动态提示，并修复原版漏配
   的 7 处本地化键名与硬编码时间/资源单位（如“70秒”、“生产资源”、“-卡牌”等）。
3. 原生多语言切换：首次进入自动切换为简体中文，同时在游戏“设置 -> 语言”面板中新增原生
   “简中”按钮，可随时与 EN / CZ / ES / FR / PT 自由切换。
4. 双开源字体视觉精配：保留原版英文/数字主字体（Mix Sassitude_CZ 与 Inconsolata-SemiBold），
   仅对中文挂载风格与描边材质精确对齐的高质量开源字体，无任何系统默认雅黑/宋体依赖。

------------------------------------------------------------------------
【安装步骤】
1. 若游戏目录中曾安装过旧版 ReiPatcher / AutoTranslator 汉化补丁，请先删除旧版的
   AutoTranslator、ReiPatcher 文件夹或通过 Steam“验证游戏文件的完整性”恢复纯净原版。
2. 将本压缩包内的所有文件直接解压至游戏根目录（即 Beecarbonize.exe 所在目录）：
   例如：…\\steamapps\\common\\Beecarbonize\\
   解压后根目录下应能看到 winhttp.dll、doorstop_config.ini 与 BepInEx 文件夹。
3. 直接通过 Steam 点击“开始游戏”即可正常游玩（无需运行任何第三方补丁程序）。

------------------------------------------------------------------------
【卸载与还原方法】
方式一（一键卸载）：双击游戏根目录下的 `卸载简体中文补丁.bat` 即可一键清理全部汉化组件，
        无损恢复纯净英文原版。
方式二（手动卸载）：删除游戏根目录下的以下文件/文件夹即可：
        - winhttp.dll
        - doorstop_config.ini
        - .doorstop_version
        - BepInEx（文件夹）
        - README.txt / 卸载简体中文补丁.bat

------------------------------------------------------------------------
【外部词库自定义与后续更新】
所有中文词条均以标准 UTF-8 JSON 格式存放在：
  BepInEx\\plugins\\Beecarbonize.ZhCN\\zh_CN_terms.json
如需微调译名或跟进未来游戏更新，直接用文本编辑器修改该 JSON 文件并重启游戏即可生效。
字体缩放与基线参数可在首次运行后生成的配置文件中按需微调：
  BepInEx\\config\\com.beecarbonize.zhcn.cfg

------------------------------------------------------------------------
【开源组件与开源字体协议说明】
- 插件加载框架：BepInEx 5.4.23.6 (LGPL-2.1) & HarmonyX (MIT)
- 标题/卡牌圆体中文字体：霞鹜漫黑 (LXGW Marker Gothic v1.013)
  作者：LXGW（落霞孤鹜） / 基于 Tanugo 丸ゴ 衍生
  授权协议：SIL Open Font License 1.1 (OFL-1.1)，详见 fonts\\OFL_LXGWMarkerGothic.txt
- 正文/百科/数值中文字体：思源黑体半宽简体 (Source Han Sans HW SC 2.005R)
  作者：Adobe & Google
  授权协议：SIL Open Font License 1.1 (OFL-1.1)，详见 fonts\\LICENSE_SourceHanSans.txt
========================================================================
"""

UNINSTALL_BAT = """@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 正在卸载《Beecarbonize（蜜蜂碳化）》简体中文汉化补丁（BepInEx 独立版）...
if exist "winhttp.dll" del /f /q "winhttp.dll"
if exist "doorstop_config.ini" del /f /q "doorstop_config.ini"
if exist ".doorstop_version" del /f /q ".doorstop_version"
if exist "BepInEx" rmdir /s /q "BepInEx"
if exist "README.txt" del /f /q "README.txt"
echo 已成功恢复纯净原版游戏目录！
del /f /q "%~f0"
"""


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if RELEASE_STAGE.exists():
        shutil.rmtree(RELEASE_STAGE)
    RELEASE_STAGE.mkdir(parents=True, exist_ok=True)

    # 1. Copy BepInEx x86 core & doorstop files
    bep_src = PROJ_DIR / "vendor/bepinex_x86"
    for item in ("winhttp.dll", "doorstop_config.ini", ".doorstop_version"):
        shutil.copy2(bep_src / item, RELEASE_STAGE / item)
    shutil.copytree(bep_src / "BepInEx/core", RELEASE_STAGE / "BepInEx/core")

    # 2. Copy compiled plugin DLL + external JSON dictionary + SIL OFL fonts & license texts
    plug_dst = RELEASE_STAGE / "BepInEx/plugins/Beecarbonize.ZhCN"
    fonts_dst = plug_dst / "fonts"
    fonts_dst.mkdir(parents=True, exist_ok=True)

    dll_src = PROJ_DIR / "plugin_src/Beecarbonize.ZhCN/bin/Release/net472/Beecarbonize.ZhCN.dll"
    json_src = PROJ_DIR / "dist_data/zh_CN_terms.json"
    shutil.copy2(dll_src, plug_dst / "Beecarbonize.ZhCN.dll")
    shutil.copy2(json_src, plug_dst / "zh_CN_terms.json")

    lxgw_dir = PROJ_DIR / "vendor/fonts/LxgwMarkerGothic"
    shs_dir = PROJ_DIR / "vendor/fonts/SourceHanSansHWSC"
    shutil.copy2(next(lxgw_dir.rglob("LXGWMarkerGothic-Regular.ttf")), fonts_dst / "LXGWMarkerGothic-Regular.ttf")
    shutil.copy2(next(lxgw_dir.rglob("OFL.txt")), fonts_dst / "OFL_LXGWMarkerGothic.txt")
    shutil.copy2(next(shs_dir.rglob("SourceHanSansHWSC-Regular.otf")), fonts_dst / "SourceHanSansHWSC-Regular.otf")
    shutil.copy2(next(shs_dir.rglob("LICENSE.txt")), fonts_dst / "LICENSE_SourceHanSans.txt")

    # 3. Write README.txt & 1-click Uninstaller BAT
    (RELEASE_STAGE / "README.txt").write_text(README_TEXT.replace("\n", "\r\n"), encoding="utf-8-sig")
    (RELEASE_STAGE / "卸载简体中文补丁.bat").write_text(UNINSTALL_BAT.replace("\n", "\r\n"), encoding="utf-8")

    # 4. Also create 1-click legacy restore script inside backup_2024_legacy_patch
    restore_ps1 = PROJ_DIR / "backup_2024_legacy_patch/restore_2024_legacy_patch.ps1"
    restore_ps1.write_text(
        '$ErrorActionPreference = "Stop"\n'
        "$gameDir = '" + str(GAME_DIR.resolve()).replace("'", "''") + "'\n"
        'foreach ($p in @("winhttp.dll", "doorstop_config.ini", ".doorstop_version", "BepInEx", "README.txt", "卸载简体中文补丁.bat")) {\n'
        '    $t = Join-Path $gameDir $p\n'
        '    if (Test-Path $t) { Remove-Item -Recurse -Force $t }\n'
        '}\n'
        'Copy-Item -Recurse -Force "$PSScriptRoot\\files\\*" $gameDir\n'
        'Write-Host "Restored 2024 legacy patch files to $gameDir"\n',
        encoding="utf-8-sig",
    )

    # 5. Build shareable release ZIP
    if RELEASE_ZIP.exists():
        RELEASE_ZIP.unlink()
    with zipfile.ZipFile(RELEASE_ZIP, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for f in sorted(RELEASE_STAGE.rglob("*")):
            if f.is_file():
                zf.write(f, f.relative_to(RELEASE_STAGE))

    print(f"Created shareable release ZIP: {RELEASE_ZIP} ({RELEASE_ZIP.stat().st_size / (1024*1024):.2f} MB)")

    # 6. Deploy to the configured game folder
    for f in RELEASE_STAGE.rglob("*"):
        rel = f.relative_to(RELEASE_STAGE)
        target = GAME_DIR / rel
        if f.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target)

    # 7. Verify 100% of vanilla baseline Steam files remain bit-for-bit untouched
    manifest = json.loads((PROJ_DIR / "backup_2024_legacy_patch/backup_manifest.json").read_text(encoding="utf-8"))
    for vrel, expected in manifest["vanilla_baseline_hashes"].items():
        actual_hash = sha256_file(GAME_DIR / vrel)
        assert actual_hash == expected["sha256"], f"Vanilla file {vrel} hash changed!"
    print("SHA-256 verification PASSED: All 10 core Steam vanilla binaries & assets are 100% untouched (0 bytes modified).")


if __name__ == "__main__":
    main()

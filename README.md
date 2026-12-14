# 《Beecarbonize（蜜蜂碳化）》简体中文精校汉化补丁 v3.0（BepInEx 独立加载版）

> 零原文件修改 · 100% 全文本覆盖精校（654/654）· 双开源中文字体视觉精配 · 支持 Steam 正常启动与成就解锁

本项目为气候变化与碳中和题材策略卡牌游戏 **《Beecarbonize（蜜蜂碳化）》**（Unity 6000.0.59f2 / 32 位 x86 Mono）的开源简体中文汉化工程，采用 **BepInEx 5.4.23.6 + 运行时 `I2.Loc` 原生词库注入 + Harmony 精准补齐** 架构，不修改任何游戏原版 DLL 或资产文件，也不包含任何受版权保护的原版游戏文件。

---

## 核心特性

1. **零原文件修改，安全抗更新**
   - 通过 32 位 BepInEx 在游戏启动时将独立外部词库 [zh_CN_terms.json](dist_data/zh_CN_terms.json) 注入游戏原生 `I2.Loc` 本地化系统，经 SHA-256 校验原版核心文件 0 字节改动。
   - 后续 Steam 若有小版本更新，只需直接编辑 `zh_CN_terms.json` 增补词条即可平滑跟进。
2. **100% 有效文本全覆盖（654 / 654）与专业术语精校**
   - 完整覆盖 120+ 张升级卡、114+ 张危机事件卡、4 大领域、百科全书、8 大气候临界点、6 大终局、28 项成就、新手教程与帮助指南。
   - 补齐原版 7 处官方漏配键（如 `Production → 生产资源`、`tutorials/tip_people_starving2`）与 8 处硬编码文本（倒计时/升级耗时 `220s → 220秒`、事件效果 `-card / +card / game over → -卡牌 / +卡牌 / 游戏结束`）。
   - 统一气候科学、能源与农业生态学专业术语，详见 [GLOSSARY.md](GLOSSARY.md) 与自动化校验报告 [coverage_and_validation_report.json](docs/coverage_and_validation_report.json)。
3. **原生“简中”多语言切换**
   - 首次启动自动切换为简体中文，并在“设置 → 语言”面板原生注入单行 **`简中`** 按钮，可随时在 `简中 / EN / CZ / ES / FR / PT` 之间无损切换。
4. **双 SIL OFL 1.1 开源中文字体视觉精配（零系统默认字体）**
   - 严格禁用微软雅黑/宋体/黑体等系统默认字体，保留原版主字体（`Mix Sassitude_CZ`、`Inconsolata-SemiBold`）渲染英文、数字与符号。
   - 标题/卡牌/按钮挂载 **霞鹜漫黑（LXGW Marker Gothic）** 并 1:1 匹配原版手绘黑色描边材质；百科/正文/数值挂载 **思源黑体半宽简体（Source Han Sans HW SC）** 并微调 SDF 字重与基线。

---

## 汉化前后实机对比

### 主菜单与设置面板（原生“简中”按钮）
![主菜单对比](docs/screenshots/compare/compare_01_main_menu.png)
![设置面板对比](docs/screenshots/compare/compare_02_settings.png)

### 帮助指南（手绘描边大标题 & 内嵌图标）与百科卡牌详情（220秒修复）
![帮助指南对比](docs/screenshots/compare/compare_03_help.png)
![百科卡牌对比](docs/screenshots/compare/compare_04_encyclopedia.png)

### 实机牌桌、领域面板与生产资源详情
![实机领域面板对比](docs/screenshots/compare/compare_05_gameplay_sector.png)
![实机资源面板对比](docs/screenshots/compare/compare_06_gameplay_resource.png)

> 全部 8 张汉化后高清原图见 [docs/screenshots/zh/](docs/screenshots/zh/)，对应 8 张未汉化前英文原图见 [docs/screenshots/en/](docs/screenshots/en/)。

---

## 玩家快速安装与卸载

- **直接下载发布包**：[releases/Beecarbonize_简体中文精校汉化补丁_v3.0_BepInEx独立版.zip](releases/Beecarbonize_简体中文精校汉化补丁_v3.0_BepInEx独立版.zip)
- **安装步骤**：
  1. 如曾安装过旧版 `ReiPatcher / AutoTranslator` 补丁，请先清理旧文件或通过 Steam 验证游戏文件完整性恢复纯净原版。
  2. 将压缩包全部内容直接解压至游戏根目录（`Beecarbonize.exe` 所在目录），确保根目录可见 `winhttp.dll`、`doorstop_config.ini` 与 `BepInEx` 文件夹。
  3. 直接通过 Steam 点击“开始游戏”即可。
- **一键卸载**：双击游戏根目录下的 `卸载简体中文补丁.bat` 即可彻底清理补丁并还原纯净英文原版。

---

## 目录结构与二次开发指南

```text
beecarbonize-zh-cn/
├── plugin_src/Beecarbonize.ZhCN/   # BepInEx + Harmony C# 插件源码
├── translations/                   # 模块化中文词库源码（UI/卡牌/事件/百科）
├── tools/                          # 提取、构建校验、打包部署与对比图生成脚本
├── dist_data/zh_CN_terms.json      # 自动生成的外部运行时词库
├── releases/                       # 玩家解压即用的完整发布包 (.zip)
├── docs/                           # 覆盖率报告、实机对比截图与贴吧分享帖
└── GLOSSARY.md                     # 核心术语表与误译校准对照
```

### 修改词条与重新打包

编译或访问游戏文件前，将环境变量 `BEECARBONIZE_DIR` 设为本机游戏根目录。PowerShell 中可在游戏根目录执行 `$env:BEECARBONIZE_DIR = $PWD.Path`，再切回仓库根目录。编译需要将发布包中的 `BepInEx/core` 解压到 `vendor/bepinex_x86/BepInEx/core`。

1. 编辑 `translations/*.py`（或直接编辑 `dist_data/zh_CN_terms.json`）。
2. 运行词库生成与全量自动化校验（占位符 / 富文本标签 / 水印 / 空值）：
   ```bash
   python tools/build_and_validate_zh.py
   ```
3. 如修改了 C# 插件源码 `plugin_src/Beecarbonize.ZhCN/Plugin.cs`，编译 Release DLL：
   ```bash
   dotnet build plugin_src/Beecarbonize.ZhCN/Beecarbonize.ZhCN.csproj -c Release
   ```
4. 重新组装分享包并部署到本机游戏目录（自动校验原版核心文件 SHA-256）：
   ```bash
   python tools/deploy_and_package.py
   ```

---

## 开源组件与字体授权说明

- **BepInEx 5.4.23.6**（LGPL-2.1） & **HarmonyX**（MIT）
- **霞鹜漫黑 (LXGW Marker Gothic v1.013)**：作者 LXGW（落霞孤鹜），SIL Open Font License 1.1 (OFL-1.1)
- **思源黑体半宽简体 (Source Han Sans HW SC 2.005R)**：作者 Adobe & Google，SIL Open Font License 1.1 (OFL-1.1)

# 《Beecarbonize（蜜蜂碳化）》简体中文核心术语表（Glossary）

本术语表基于游戏原生 `I2.Loc` 词库（642 条）与全部卡牌/事件 `ScriptableObject` 机制关联制定，吸纳 2023 年 V2.0 人工汉化优质译名基准，并统一修正原包及 2026 机翻包中的术语分裂与学科误译。

## 一、四大核心领域与三大资源

| 英文原文 / 键名 | 统一简中译名 | 关联图标 / 说明 |
| :--- | :--- | :--- |
| `Sector` / `Sectors` | **领域** | 游戏桌面四大核心板块 |
| `Sector Area` | **领域场地** | 放置并激活卡牌的格子区域 |
| `Increase sector size` | **扩大领域规模** | 扩充领域场地上限的操作 |
| `Industry` | **工业** | 粉色领域（`#EB44A0`），产出 `<sprite=0>` |
| `Ecosystems` | **生态系统** | 绿色领域（`#41A40B`），产出 `<sprite=0>` |
| `People` | **人文社会** | 琥珀色领域（`#C8B445`），消耗 `<sprite=0>` 产出 `<sprite=1>` |
| `Science` | **科学** | 蓝色领域（`#6282E6`），产出 `<sprite=2>` |
| `Production` (`EResource.Production`) | **生产资源** | 粉色代币 `<sprite=0>`（工业与生态系统共同产出） |
| `Emissions` / `Emissions peak` | **排放量** / **排放峰值** | 灰色烟雾图标 `<sprite=3>` |
| `Tipping Point` | **临界点** | 气候科学标准译名（IPCC Climate Tipping Point），全局统一（消除旧版“引爆点/临界点”混用） |

## 二、核心玩法机制与界面交互

| 英文原文 / 键名 | 统一简中译名 | 语境与格式约束 |
| :--- | :--- | :--- |
| `Resume` / `Continue game` | **继续游戏** | 暂停菜单与主菜单存档续玩 |
| `Standard` / `Hardcore Mode` | **标准模式** / **硬核模式** | 模式选择与结算标识 |
| `Encyclopedia` / `General` | **百科** / **综合情况** | 图鉴系统与气候总览分类 |
| `Winning Card` / `gold winning card` | **胜利卡牌** / **黄金胜利卡牌** | 达成终局胜利的 6 张金色终极卡牌 |
| `Random Card` | **随机卡牌** | 创意孵化器/科学孵化器随机抽取产出 |
| `Create` / `Creating:` | **创建** / **正在创建：** | 不替换原卡的新增建造 |
| `Replace` / `Replace with` / `Can be replaced by` | **替换** / **替换为** / **可替换为** | 覆盖原卡的原位升级 |
| `Upgrade` / `Upgrades to` / `Upgrading To:` | **升级** / **可升级为** / **正在升级为：** | 卡牌科技树演进 |
| `Mitigate` | **缓解** | 投入资源解决顶部危机事件按钮 |
| `Each round` / `After expired` | **每回合** / **到期后** | 事件持续结算与倒计时结束结算 |
| `If you don't pay` / `Solve this to` | **若未支付** / **解决可获** | 事件资源不足惩罚与主动解决奖励 |
| `Endangered by event @` | **受事件 @ 威胁** | 严格保留 `@` 分隔符（代码通过 `Split('@')` 拼接事件名） |
| `s` / ` s`（倒计时与升级耗时后缀） | **秒** / ** 秒** | 严禁误译为“年代” |

## 三、六大终局黄金胜利卡牌（卡牌名 / 百科 / 结局 / 成就四处严格对齐）

| 卡牌键名 | 英文原文 | 统一简中译名 | 所属领域与对应成就 |
| :--- | :--- | :--- | :--- |
| `industry22` | `Industry 22nd century` | **22 世纪工业** | 工业（对应起始卡 `20 世纪工业`，成就：**工业巨擘**） |
| `ecosystems_of_22th_century` | `A global oasis` | **全球绿洲** | 生态系统（成就：**天人合一**） |
| `eco_symbiosis` | `Eco-symbiosis` | **生态共生** | 人文社会（成就：**环保主义者**） |
| `no_tech_civilisation` | `No tech civilisation` | **无科技文明** | 人文社会（成就：**返璞归真**） |
| `planet_b_colonised` | `Planet B colonised` | **殖民 B 星球** | 科学（成就：**火箭科学**） |
| `planetary_thermostat` | `Planetary thermostat` | **行星恒温器** | 科学（成就：**空调天堂**） |

## 四、重点专业术语校准与历史误译修正对照

| 英文原文 | 旧版 V2.0 / 2026 机翻问题 | 本版精校译名 | 校准依据 |
| :--- | :--- | :--- | :--- |
| `Carbon tax` → `Polluters pay` → `Net zero` → `Carbon negative` | V2 译为 `碳负值`，MT 译为 `净零` | **碳税** → **污染者付费** → **碳中和** → **负碳排放** | 四级减排政策科技树递进清晰、符合双碳标准术语 |
| `Permaculture` | V2 误译为 `生态文化` | **永续农业** | 生态农业专有名词（Permanent + Agriculture/Culture） |
| `Geoengineering` | V2 误译为 `地质工程学` | **地球工程** | 气候干预工程标准译名（Geological 才是地质） |
| `Humankind engineering` | V2 误译为 `人类工程学`（人机工程） | **人体改造工程** | 卡牌描述脑机接口、胚胎基因增强与人体机能强化 |
| `Goldilock's Zone` | V2 误译为 `金锁区` | **宜居带（金发姑娘区）** | 天体生物学标准术语 |
| `Anti-monoculture laws` | V2 误译为 `反单一文化法` | **反单一栽培法案** | 农业生态学中 Monoculture 指单一作物连作栽培 |
| `Desinformation campaign` / `Fossil backed dezinfo` | V2 误译为 `去信息化活动` / `石化支持详细信息` | **虚假信息攻势** / **石化资本造谣** | Disinformation / Dezinfo 指反气候科学的虚假宣传 |
| `Ecoterorism` / `Mass ecoterorism` | V2 漏译恐怖主义，误译为 `生态主义` | **生态恐怖主义** / **大规模生态恐怖主义** | 还原激进暴力环保事件本义 |
| `Mass flight to poles` | V2 误译为 `大规模飞往极地` | **向极地大逃亡** | Flight 在此指气候崩溃后人类逃离赤道迁往两极 |
| `War On science` | V2 误译为 `科学战争` | **反科学浪潮** | 指针对科学界与科研结论的政治打压运动 |
| `Social withdrawal` | V2 误译为 `社会撤回` | **社会退缩** | 社会心理学专有名词（沉迷虚拟世界导致的社交退缩） |
| `Nitrogen run-off` | V2 误译为 `氮气径流` | **氮肥径流污染** | 农业化肥氮素随地表径流流失导致的水体富营养化 |
| `Groves and pools` | MT 译为 `Groves和游泳池` | **林地与水塘** | 乡土微生态保水树篱与蓄水池塘（卡牌与同名事件统一） |
| `Share` | V2 误译为日式汉字 `共有` | **分享** | 结算界面截图分享按钮 |

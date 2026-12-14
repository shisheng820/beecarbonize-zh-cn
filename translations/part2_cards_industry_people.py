# -*- coding: utf-8 -*-
"""
Part 2: All Industry & People Upgrade Cards (Names + Encyclopedia Entries)
plus extra/unused card keys in I2Languages.
"""

PART2_TERMS: dict[str, str] = {
    # =========================================================================
    # INDUSTRY SECTOR CARDS (plus cross-sector Industry-spawned cards)
    # =========================================================================
    "card_name/industry20": "20 世纪工业",
    "card_enc_entry/industry20": "20 世纪见证了消费品制造、工程建设与现代工业的爆发式增长。由于这一体系高度依赖燃烧化石燃料，大量温室气体随之排入大气，对地球气候造成了深远的负面影响。",

    "card_name/Non_renewable_energy": "化石能源",
    "card_enc_entry/Non_renewable_energy": "泛指一切依赖燃烧或消耗有限矿产原料、且无法完全循环再生的能源形式，主要包括煤炭、石油、天然气以及核裂变所用的铀矿。",

    "card_name/more_coal": "燃煤发电厂",
    "card_enc_entry/more_coal": "煤炭能源曾是工业革命的支柱。尽管煤电成本低廉，却会排放巨量温室气体与污染物。只要我们继续依赖煤电，就几乎不可能真正化解环境危机。",

    "card_name/cleaner_fossil": "洁净煤技术",
    "card_enc_entry/cleaner_fossil": "危害相对较低的化石能源方案。诚然，我们可以加装过滤与捕集装置来拦截部分温室气体并提高燃煤电厂热效率，但煤炭终究是一种高污染能源，改良潜力有限，人类迟早必须彻底摆脱化石燃料。",

    "card_name/gas_power_plants": "燃气发电厂",
    "card_enc_entry/gas_power_plants": "消耗天然气进行发电的设施。欧洲许多国家的能源结构都高度依赖燃气电厂——相比受天气制约的风电与光伏，燃气机组调峰灵活，能迅速响应电网负荷波动。但天然气本质上仍是化石燃料，燃烧与开采过程中的温室气体排放同样不容小觑。",

    "card_name/massive_extraction": "大规模采矿",
    "card_enc_entry/massive_extraction": "从自然界大举开采矿产资源。随着现代工业与新兴技术对各类矿物的需求不断膨胀，高强度采矿往往会对生态环境造成沉重打击。",

    "card_name/fracking": "水力压裂",
    "card_enc_entry/fracking": "一种利用高压液体压裂地下深处岩层以开采页岩气与石油的技术。该技术虽能动用以往难以触及的油气矿藏，但对生态环境、空气质量与地下水源的破坏极为严重。",

    "card_name/deep_sea_mining": "深海采矿",
    "card_enc_entry/deep_sea_mining": "在深海海床开采稀有金属与矿产结核。随着陆地部分关键矿产日趋枯竭，深海采矿变得愈发有利可图，但这一过程会严重破坏脆弱的海洋生态系统并污染水体。",

    "card_name/desalination": "海水淡化",
    "card_enc_entry/desalination": "去除海水中盐分以制取淡水的技术。在许多国家，饮用水短缺已是严峻现实，污染加剧与极端热浪更令水危机雪上加霜。尽管海水淡化能耗高昂，但它仍是依靠工程技术缓解缺水困境的重要途径。",

    "card_name/renewable_energy": "可再生能源",
    "card_enc_entry/renewable_energy": "成本相对低廉的清洁电力来源，既可以是屋顶小型光伏与风电设施，也可以是大型清洁能源基地。不过尽管优势显著，可再生能源仍高度依赖天气条件，且设备制造往往需要消耗稀有矿产。",

    "card_name/wind_energy": "风力发电",
    "card_enc_entry/wind_energy": "利用风力驱动涡轮机发电的技术，是可再生能源的主力之一，即便在夜间也能持续运转且成本较低。但若要充分释放风能潜力，配套的大规模储能系统必不可少。",

    "card_name/home_wind_farms": "家用小型风电",
    "card_enc_entry/home_wind_farms": "面向小型社区与独立住宅的分布式小型风力发电设施，能提供廉价且可持续的清洁电力；但同样受风力条件限制，且可能伴随一定运行噪音与视觉遮挡。",

    "card_name/offshore_wind_farms": "海上风电场",
    "card_enc_entry/offshore_wind_farms": "将风力发电机组部署在近海海域的工程方案。海上风速更稳定强劲，且对居民生活与陆地景观干扰更小；尽管建设与运维成本较高，但随着规模化普及正迅速下降。",

    "card_name/solar_energy": "太阳能发电",
    "card_enc_entry/solar_energy": "普及度高、易于部署的代表性可再生能源。新一代光伏组件转化效率高、使用寿命长，可便捷地安装在各类公共建筑与民居屋顶。",

    "card_name/sahara_solar_field": "撒哈拉光伏矩阵",
    "card_enc_entry/sahara_solar_field": "在撒哈拉沙漠铺设超大型太阳能电站的宏伟构想。理论上只需覆盖沙漠很小一部分面积，所获电能便足以供应全世界；然而工程建设成本极高、跨洲远距离输电困难重重，且大面积改变地表反照率还可能对全球气候产生难以预料的连锁反应。\n\n\n",

    "card_name/solar_energy_2.0": "太阳能 2.0",
    "card_enc_entry/solar_energy_2.0": "新一代太阳能技术的核心突破在于：采用更高转化效率与耐久度的新型光伏材料，结合机器学习精准预测电网负荷需求，并搭配先进储能电池平抑电网波动。",

    "card_name/hydroenergy": "水力发电",
    "card_enc_entry/hydroenergy": "成熟可靠的清洁可再生电力来源。水电站使用寿命普遍较长，无需频繁重建；但水电依赖稳定的径流水源，大型水利工程还可能改变河流自然水文并影响流域生物多样性。",

    "card_name/giant_hydroplants": "巨型水电站",
    "card_enc_entry/giant_hydroplants": "超大规模水力发电工程，在具备可再生能源清洁高效优势的同时发电量极为可观；但修筑巨型大坝会对流域生态、水文循环、自然地貌与野生动物栖息地造成显著冲击。",

    "card_name/wave_hydro_plants": "波浪能电站",
    "card_enc_entry/wave_hydro_plants": "利用海洋波浪动能生产可再生电力的前沿技术。\n相比巨型水电站，波浪能设施对自然生态系统的干扰小得多；只要选址得当便可提供稳定电力，不过工程建造在技术上仍具挑战。",

    "card_name/nuclear_energy": "核能",
    "card_enc_entry/nuclear_energy": "利用核裂变反应生产电力的能源体系。建设核电站需要投入漫长周期与高昂资源，但建成后能提供稳定基荷电力且碳足迹较低。不过鉴于历史上曾发生过多起核事故，核安全与废料处置问题始终备受关注。",

    "card_name/nuclear2_0": "核能 2.0",
    "card_enc_entry/nuclear2_0": "新一代先进核裂变反应堆。它们结构更坚固、发电效率更高，建造成本与发电产出比更优，产生的放射性核废料也大幅减少。目前仍有诸多旨在进一步提升核电性能的技术正在研发之中。",

    "card_name/safer_nuclear": "高安全核能",
    "card_enc_entry/safer_nuclear": "现代核电站通过多重工程防护与严格法规保障安全：强制配备全方位安全监控系统、按极高安全标准建造反应堆，并接受独立监管机构的定期检修与审查。这些机制大幅降低了核灾难风险，但也进一步推高了核电建设与运维成本。",

    "card_name/modular_nuclear_reactor": "模块化核反应堆",
    "card_enc_entry/modular_nuclear_reactor": "小型模块化核反应堆（SMR）有望攻克当前核电最大的痛点——高昂造价。传统大型核电站建设与维护费用惊人，而按地方需求灵活建造小型模块化反应堆则能有效分摊并降低成本。",

    "card_name/fusion_power": "基础核聚变",
    "card_enc_entry/fusion_power": "被誉为人类终极清洁能源的受控核聚变技术。有朝一日，核聚变有望以前所未有的规模提供近乎无限的清洁电力。目前人类已在实验中首次实现聚变净能量增益（产出能量大于输入能量），尽管仍需投入海量科研与资源，但它有望成为能源转型的终极答案。",

    "card_name/fusion3_0": "商业核聚变",
    "card_enc_entry/fusion3_0": "核聚变研发与工程应用的高级阶段，可正式投入大规模电力生产。首批核聚变电站的建造成本预计极为高昂，并需要深厚的基础科研支撑。",

    "card_name/modular_fusion_reactors": "模块化聚变堆",
    "card_enc_entry/modular_fusion_reactors": "鉴于聚变堆本身尚处起步阶段，模块化聚变反应堆在当下仍属远期构想。但一旦实现，这种可灵活扩展、安全稳定且清洁可持续的能源必将对全球能源格局产生颠覆性影响。",

    "card_name/industry22": "22 世纪工业",
    "card_enc_entry/industry22": "面向未来的全新工业生产范式。我们尚不清楚届时它将以核聚变为核心、深度融合多少人工智能，抑或诞生何种全新黑科技；但可以肯定的是，未来的工业体系必须实现碳中和乃至负碳排放。",

    # =========================================================================
    # PEOPLE SECTOR CARDS
    # =========================================================================
    "card_name/societal_change": "社会变革",
    "card_enc_entry/societal_change": "从整个社会层面重塑人类生活方式的进程。无论是经济模式转型还是生态观念革新，归根结底都取决于人及其思想——我们为社会制度设定怎样的优先目标，就决定了世界未来的模样。",

    "card_name/idea_incubator": "创意孵化器",
    "card_enc_entry/idea_incubator": "扶持创新构想、小型初创团队、公益组织与研究机构的孵化平台，能够孕育出新颖思路与巧妙方案，协助化解人类面临的诸多棘手难题。",

    "card_name/guerrilla_gardening": "游击园艺",
    "card_enc_entry/guerrilla_gardening": "在城市各处空地上自发栽种花草、蔬菜或树木的民间行动——哪怕是在未经官方许可的闲置角落。当市政当局行动迟缓时，游击园艺能为钢筋水泥的城市增添宝贵绿意。",

    "card_name/refugee_integration": "难民融合",
    "card_enc_entry/refugee_integration": "协助气候与战乱难民融入新社区的安置机制。气候变化已令地球上许多地区变得难以居住，迫使大批民众背井离乡。投入资源帮助他们安顿生活、重新起步，不仅能有效预防社会冲突，长远来看也有益于经济活力。",

    "card_name/mass_airconditioning": "普及空调降温",
    "card_enc_entry/mass_airconditioning": "借助制冷设备人工帮助民众抵御酷暑的适应手段。即便在极端热浪袭来时，空调也能保障室内环境宜居；但其惊人的耗电量同样会推高碳排放，在以化石能源发电为主的地区尤为明显。",

    "card_name/energy_efficient_cities": "节能生态城市",
    "card_enc_entry/energy_efficient_cities": "兼顾社会、经济与环境三大支柱的可持续绿色城市设计，在大幅提升能源利用效率的同时，也为城市居民构筑起抵御极端天气的安全家园。",

    "card_name/decarbonisation_law": "脱碳法案",
    "card_enc_entry/decarbonisation_law": "旨在强制削减碳排放的法律法规体系。健全的立法监管对于督促经济活动中的各方主体主动降低环境负面影响至关重要。",

    "card_name/carbon_tax": "碳税",
    "card_enc_entry/carbon_tax": "向碳排放主体征收的专项税费，通常按每排放一吨二氧化碳（或当量温室气体）收取固定费用。这笔税收可用于资助可再生能源基础设施及其他绿色公共项目建设。",

    "card_name/carbon_tax_2.0": "污染者付费",
    "card_enc_entry/carbon_tax_2.0": "以碳排放权交易为核心的约束机制。例如欧盟碳排放交易体系（ETS）设定了逐年递减的排放配额总量上限，企业必须购买配额以抵消自身碳排放，从而倒逼其加快基础设施绿色升级。",

    "card_name/carbon_tax_3.0": "碳中和",
    "card_enc_entry/carbon_tax_3.0": "将人为温室气体净排放量压降至零的目标与庄严承诺——任何无法彻底消除的残余排放，都必须通过海洋、森林碳汇或碳捕集技术从大气中等量吸收。若要将全球升温控制在 1.5 °C 以内以避免最惨烈的气候灾难，人类必须在 2050 年前实现净零排放（碳中和）。",

    "card_name/net_zero": "负碳排放",
    "card_enc_entry/net_zero": "指全社会从大气中移除的二氧化碳总量超过排放总量，使大气温室气体浓度开始净减少的阶段。\n实现负碳排放的途径包括直接空气碳捕集技术，以及大规模修复陆地生态系统与海洋栖息地。",

    "card_name/transition_from_fossils": "摆脱化石能源",
    "card_enc_entry/transition_from_fossils": "旨在逐步淘汰高污染化石燃料消费的一揽子法规与政策导向，具体举措涵盖电动汽车购置激励、严苛排放标准、可再生能源扶持及碳定价机制，全面推动清洁能源替代。",

    "card_name/solar_subsidies": "太阳能补贴",
    "card_enc_entry/solar_subsidies": "当今多数国家都为个人与企业安装光伏组件提供财政激励，包括向电网输送余电的“上网电价补贴”（Feed-in Tariffs）以及专项补助与低息贷款。",

    "card_name/pollution_regulations": "污染管制法规",
    "card_enc_entry/pollution_regulations": "强制能源与工业企业严格限制环境污染物排放的监管立法。这类法规虽然会增加企业合规生产成本，并不可避免地招致既得利益游说集团的阻挠，却是保护生态的必要底线。",

    "card_name/electric_transport": "可持续交通",
    "card_enc_entry/electric_transport": "在社会效益与环境影响两方面均具备可持续性的交通体系。交通可持续性的高低，主要取决于运输系统的整体通行效率及其对生态环境与气候的影响程度。",

    "card_name/electric_transport_2.0": "可持续交通 2.0",
    "card_enc_entry/electric_transport_2.0": "可持续交通 2.0 不仅关乎技术迭代，更包含一整套便于日常普及的制度与配套措施：除了清洁动力公共交通、自动驾驶与平价电动汽车外，还融合了立法扶持、充换电基建、共享出行以及“智慧城市”空间优化。",

    "card_name/decentralised_power_grid": "分布式电网",
    "card_enc_entry/decentralised_power_grid": "依托小型化、本地化电源运行的现代电网模式。居民不再单纯依赖远方的大型中心电厂供电，而是可以自行利用屋顶光伏等设施发电，甚至将富余电力出售给邻里。",

    "card_name/lifestyle_changes": "生活方式转型",
    "card_enc_entry/lifestyle_changes": "顺应时代挑战而主动调整日常生活习惯。现代危机呼唤绿色低碳的生活理念，避免过度生态足迹透支未来的美好生活。聚敛钱财与物质并非人生意义所在，珍视生态环境同样意味着为自己营造更健康宜居的家园。",

    "card_name/voluntary_modesty": "自愿简朴生活",
    "card_enc_entry/voluntary_modesty": "通过主动节制消费水平来化解环境问题的社会实践。社会学家观察到，不少发达国家高收入家庭正主动转向节制消费与适度简朴。这种建立在自觉自律基础上的可持续生活方式，堪称当代文明演进的高阶体现。",

    "card_name/loss_damage": "损失与损害援助",
    "card_enc_entry/loss_damage": "“损失与损害”指人为气候变化已造成的现实伤害。在《联合国气候变化框架公约》（UNFCCC）框架下，它特指建立国际资金补偿与援助机制，帮助受气候冲击最严重的脆弱国家应对突发自然灾害。",

    "card_name/circular_economy": "循环经济",
    "card_enc_entry/circular_economy": "依靠既有资源循环再生与废弃物最小化运行的经济体系。循环经济能大幅减轻人类活动对自然环境的索取与冲击，同时保障经济长期可持续运转。",

    "card_name/decentralised_economy": "分布式经济",
    "card_enc_entry/decentralised_economy": "以本地生产者与消费者社区网络为主体、而非由大型跨国集团垄断主导的经济形态。分布式经济不仅大幅缩短了商品流通运输距离、降低碳足迹，还能营造融洽紧密的社区邻里关系！",

    "card_name/doughnut_economy": "甜甜圈经济",
    "card_enc_entry/doughnut_economy": "兼顾“地球生态承载上限”与“人类社会福祉底线”的可持续发展经济学框架——既不越过生态红线，也不让任何人跌入匮乏。",

    "card_name/degrowth": "去增长",
    "card_enc_entry/degrowth": "主张人类福祉重于资本利润的政治、经济与社会思潮：通过减少消耗地球资源、降低非必要物质消费，人类依然可以过上充实幸福的生活。",

    "card_name/eco_symbiosis": "生态共生",
    "card_enc_entry/eco_symbiosis": "人类社会与自然环境互利共荣的理想发展形态，涵盖农林复合经营等农业革新、城市绿色屋顶，以及顺应并模拟自然机理的仿生生态技术。简言之，生态共生就是全面践行基于自然的解决方案，将人类对地球的负面冲击降至最低。",

    "card_name/rage_againts_machines": "反机器浪潮",
    "card_enc_entry/rage_againts_machines": "人类历史上屡有将经济社会不满宣泄向机器与技术的先例，最著名的当属 19 世纪英国抗议工业化与机器取代手工劳动的“卢德运动”。如今的“新卢德主义”则主要指向反对自动化浪潮、担忧技术冲击劳工权益与就业岗位的社会运动。",

    "card_name/tribal_culture": "部落文化",
    "card_enc_entry/tribal_culture": "指人类社会决定在全球范围内摒弃现代工业技术、回归原始简朴生活形态后重新构建的部落式社会秩序。",

    "card_name/no_tech_civilisation": "无科技文明",
    "card_enc_entry/no_tech_civilisation": "彻底抛弃一切现代技术的社会将使我们习以为常的生活水准大幅倒退：远途出行、现代医疗、通信网络与集约农业都将不复存在。更何况，放弃一切科技未必真能挽救气候危机——因为人类也将随之失去研发科学手段以修复既有生态创伤的能力。",

    # =========================================================================
    # EXTRA / UNUSED CARD KEYS IN I2LANGUAGES (100% Full Dictionary Coverage)
    # =========================================================================
    "card_name/genetical_utopia": "基因乌托邦",
    "card_enc_entry/genetical_utopia": "借助基因科技彻底消除残障与疾病的假想社会：通过基因改造帮助人类耐受酷暑与极端潮湿、长出鳃以抵御洪涝，甚至演化出过滤绒毛以直接饮用污水，从而适应恶化的全球环境。科学界对这一设想究竟是否可行、又是否合乎伦理道德远未达成共识。",

    "card_name/no_limit_drilling": "无限制钻探",
    "card_enc_entry/no_limit_drilling": "不计后果地将地下资源开采殆尽的做法。许多尚未开发的稀有矿藏往往位于珍稀生态系统之下；若无视自然保护红线强行开采，虽能获取紧缺矿物，却可能令独特的生态系统万劫不复。",

    "card_name/nuclear2_0_safe": "高安全核能 2.0",
    "card_name/safer_nuclear2_0": "高安全核能 2.0",
    "card_enc_entry/nuclear_safe": "通过多重工程手段与严格法规强化安全性的现代核能 2.0 反应堆：实施定期检查、强制部署全方位安全控制系统、按极高安全标准建造并由独立机构定期维护审查。这些机制大幅降低了核事故风险，但也持续推高了核电站的建设与运维成本。",
    "card_enc_entry/safer_nuclear2_0": "高安全核反应堆 2.0 是更加坚固高效、安防体系全面升级的新一代核电装置：实行定期检查与强制性综合安控系统，按严苛标准建造并由独立机构常态化督查。尽管这显著压低了核灾难风险，却也进一步增加了核电建设与维护开支。",

    "card_name/vr_living": "虚拟现实生活",

    "card_name/wind_energy_2.0": "风力发电 2.0",
    "card_enc_entry/wind_energy_2.0": "能够更高效捕获并利用风能的进阶技术组合，包括借助人工智能优化顺风向风机叶片转速、采用更轻质耐用的新型复合材料、探索垂直轴风力涡轮机以及其他前沿风电方案。",
}

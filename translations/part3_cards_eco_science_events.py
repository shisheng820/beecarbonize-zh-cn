# -*- coding: utf-8 -*-
"""
Part 3: All Ecosystems & Science Upgrade Cards (Names + Encyclopedia Entries)
and All 116 Event Card Names in I2Languages.
"""

PART3_TERMS: dict[str, str] = {
    # =========================================================================
    # ECOSYSTEMS SECTOR CARDS
    # =========================================================================
    "card_name/nature_conservation": "自然保育",
    "card_enc_entry/nature_conservation": "自然保育既是一种生态伦理观，也是一场致力于守护生物多样性的保护运动。其核心理念认为过度的人类干预会对自然造成伤害，主张尽量减少人类活动对原生生态系统的侵扰。",

    "card_name/agroecology": "生态农业",
    "card_enc_entry/agroecology": "在不透支自然生态的前提下，顺应生态规律高效利用自然资源的农业生产方式，既能稳定产出可持续的绿色粮食，也能为农业社区提供可靠收益。",

    "card_name/agroforestry": "农林复合",
    "card_enc_entry/agroforestry": "将栽植乔木、灌木与农作物耕种或畜牧养殖有机结合的立体农业模式，兼具涵养水土、增强景观保水能力以及抵御极端天气等多重生态优势。",

    "card_name/carbon_storing_pasture": "固碳牧场",
    "card_enc_entry/carbon_storing_pasture": "模仿野生食草动物群落自然迁徙觅食规律的整体放牧管理体系。适度啃食扰动与休养生息交替循环，能促进牧草旺盛生长、丰富土壤生物多样性并高效固存碳元素；借助现代定位与围栏技术轮牧，更可大幅提升转场效率。",

    "card_name/regenerative_agriculture": "再生农业",
    "card_enc_entry/regenerative_agriculture": "注重保育与修复土壤生态的现代农耕体系，核心做法包括最大限度循环利用农场有机废弃物，并补充外部优质堆肥。随着土壤健康恢复，化肥农药投入显著减少，作物产量与土壤抵御极端气候、病虫害的韧性也随之增强。",

    "card_name/aquaponics": "鱼菜共生",
    "card_enc_entry/aquaponics": "将水产养殖（在养殖槽中饲养鱼、虾、螺等水生动物）与无土水培种植巧妙耦合的循环农业系统——富含养分的养殖尾水可直接输送给水培作物吸收净化，实现零排放互利共生。",

    "card_name/carbon_agriculture": "碳汇农业",
    "card_enc_entry/carbon_agriculture": "又称“碳耕作”，指旨在将大气中的碳元素高效固定并封存到土壤以及作物根系、枝干与叶片中的一系列农艺措施，目标是提升土壤与植被固碳速率，实现大气碳浓度的净削减。",

    "card_name/kelp_plantation": "巨藻农场",
    "card_enc_entry/kelp_plantation": "在近海海床规模化培育海带与巨藻的可持续海洋农业模式。海藻生长迅速且固碳能力强，收获后可广泛用于食品加工、饲料与生物材料。",

    "card_name/local_solutions": "本土生态方案",
    "card_enc_entry/local_solutions": "立足地方社区尺度解决生态问题。只要参与人数足够广泛，因地制宜的微小行动同样能汇聚成改变气候与修复自然的磅礴力量——例如收集利用雨水、在乡野重新引入河狸等“生态工程师”，或是改良本地耕作方式。",

    "card_name/rainwater_harvest": "雨水收集",
    "card_enc_entry/rainwater_harvest": "将降雨收集蓄存起来而非任由其白白流失的做法。通过屋顶等集水面汇集雨水，并引入蓄水箱、水窖、深井或渗水蓄水池，既可用于日常灌溉，也能回灌入地补充地下水层。",

    "card_name/natural_hedges": "林地与水塘",
    "card_enc_entry/natural_hedges": "树篱与乡土林塘是由紧密栽植的灌木、乔木与蓄水池构成的生态廊道与田间屏障。在许多国家，树篱因其对野生动植物栖息与乡村风貌的宝贵价值而被视为自然文化遗产；同时它在防止水土流失、拦截农业面源污染、涵养水源与削减洪峰方面也发挥着日益重要的作用。",

    "card_name/mangroves_planting": "红树林造林",
    "card_enc_entry/mangroves_planting": "红树林是生长在热带、亚热带海岸潮间带的木本植物群落。茂密的红树林能稳固海岸线，显著减轻风暴潮、洋流、海浪与潮汐的侵蚀；其盘根错节的水下根系更为鱼类等众多海洋生物提供了觅食与躲避天敌的天然庇护所。",

    "card_name/ecosystem_engineers": "自然生态工程师",
    "card_enc_entry/ecosystem_engineers": "“生态系统工程师”泛指能够塑造、显著改造、维护或重塑栖息地环境的物种（如筑坝蓄水的河狸）。它们能大幅提升区域的物种丰富度与景观异质性，对维系自然生态系统的健康与稳定功不可没。",

    "card_name/permaculture": "永续农业",
    "card_enc_entry/permaculture": "由“永久”（permanent）与“农业/文化”（culture）合成的概念，又称“朴门永续设计”，指师法自然运作机理与生态格局来规划土地景观、生产食物并组织社区生活的设计哲学与实践技术。",

    "card_name/ecosystem_restoration": "自然生态修复",
    "card_enc_entry/ecosystem_restoration": "抚平人类活动对自然生态系统创伤的修复工程。修复自然不仅能让珍贵生态系统重焕生机并恢复其生态服务功能，还能通过植被与土壤碳汇吸收封存大气中过量的二氧化碳。",

    "card_name/amazon_reforestation": "亚马孙再造林",
    "card_enc_entry/amazon_reforestation": "让亚马孙热带雨林恢复至原有自然疆界的生态工程。亚马孙雨林是维系整个南美大陆水汽循环与降雨的命脉；专家估算，一旦雨林砍伐面积达到总面积的 20%–25%（目前已逼近 18%），水循环就将发生不可逆转的崩溃。人类必须立刻扭转毁林趋势，让雨林休养恢复。",

    "card_name/protected_landscapes": "自然保护区",
    "card_enc_entry/protected_landscapes": "包括国家公园与自然保护地在内的受保护生态区域，严禁破坏其自然资源的开发活动。保护区不仅能在一定程度上吸存碳排放，更重要的是为地球生物多样性守住关键底线。",

    "card_name/30by30": "“30×30”保护目标",
    "card_enc_entry/30by30": "全球各国政府共同确立的生物多样性保护目标（简称 30×30）：承诺到 2030 年将全球至少 30% 的陆地面积和 30% 的海洋面积纳入有效保护，以遏制生物多样性丧失。",

    "card_name/biodiversity_credits": "生物多样性信用",
    "card_enc_entry/biodiversity_credits": "用于补偿与抵消经济开发项目所造成的生态价值损失的可交易生态信用额度。开发者可通过签署生物多样性托管协议资助生态保育地建设，从而生成、交易并核销相应信用额度。",

    "card_name/world_climate_fund": "世界气候基金",
    "card_enc_entry/world_climate_fund": "人类历史上规模最大的核心生态系统修复基金，汇聚各国政府、企业与富裕阶层投入的巨额资金，专项用于抢救、修复和守护地球上最富饶的生物群落。",

    "card_name/corals_restoration": "珊瑚礁修复",
    "card_enc_entry/corals_restoration": "抢救与修复珊瑚礁的综合技术手段，包括珊瑚断枝繁育（截取健康珊瑚培育新株并移植回海床）、投放人工鱼礁提供附着基质、清理死珊瑚并加固受损礁盘、划定海洋保护区以及治理栖息海域水质。",

    "card_name/green_deserts": "荒漠绿化工程",
    "card_enc_entry/green_deserts": "在生态工程师与科学规划的悉心引导下，让植被与野生动物重返撒哈拉等浩瀚荒漠的宏大生态改造工程。",

    "card_name/mass_reforestation": "大规模植树造林",
    "card_enc_entry/mass_reforestation": "大面积恢复森林植被以吸收大气二氧化碳的生态工程。植树造林还能丰富生物多样性、涵养水源，并在长远未来提供可持续木材资源。但造林绝非“只种不管”，幼林期的长期抚育同样关键，且需与其他减排政策协同推进才能真正见效。",

    "card_name/ecosystem_prioritization": "生态优先路径",
    "card_enc_entry/ecosystem_prioritization": "通过严格保护并主动修复大自然，我们完全可以在顺应生态的前提下创造经济资源并削减碳排放——因为健康的大自然本身就是减缓乃至扭转气候变化的核心力量。",

    "card_name/ecocentrism": "生态中心主义",
    "card_enc_entry/ecocentrism": "一种否定人类与自然界其他生命存在高低贵贱之分的生态哲学观：主张人类与万物生灵处于平等地位，彻底摒弃传统“人类中心主义”自诩高居自然之上的傲慢观念。",

    "card_name/biophilia": "亲生命理念",
    "card_enc_entry/biophilia": "源于美国生物学家爱德华·O·威尔逊提出的“亲生命假说”（Biophilia）：认为亲近自然与生命是人类与生俱来的天性需求，具体体现为让绿植融入办公楼与居所、让野生动物重返花园与城市空间等。",

    "card_name/ecosystems_of_22th_century": "全球绿洲",
    "card_enc_entry/ecosystems_of_22th_century": "依托全方位复合生态系统为人类营造理想宜居环境的未来构想。在这一“全球绿洲”体系下，重获新生的自然生态与革新后的粮食生产方式将源源不断地吸存大气碳排放，在经济、社会与大自然之间形成良性共荣闭环。",

    # =========================================================================
    # SCIENCE SECTOR CARDS (plus cross-sector tech cards)
    # =========================================================================
    "card_name/science_funding": "科研资助",
    "card_enc_entry/science_funding": "为科学研究项目筹措并投入充足资金支持。大力投资基础科研与创新能力，是确保人类知识与技术足以抗衡气候变化冲击的关键；目前已有诸多前景广阔的新技术正在研发，但若其他领域不协同行动，单靠科学本身仍不足以扭转气候危局。",

    "card_name/emission_clean": "排放源净化",
    "card_enc_entry/emission_clean": "直接在发电厂与重工业设施排放口部署的烟气碳捕集与净化技术。它被视为削减工业碳排放极具前景的手段，但目前仍处于早期商业化阶段且成本高昂。",

    "card_name/carbon_capture": "碳封存",
    "card_enc_entry/carbon_capture": "捕集并长期封存大气二氧化碳的技术流程。碳封存与碳捕集技术相辅相成，目前仍处于早期发展阶段；它更适合作为降低大气二氧化碳浓度的辅助减排手段，而非单凭自身就能彻底终结气候危机的万能解药。",

    "card_name/carbon_capture2": "碳封存 2.0",
    "card_enc_entry/carbon_capture2": "传统碳捕集多在化石燃料燃烧前、燃烧中或燃烧后通过化学分离回收二氧化碳；而新一代技术正测试利用过滤装置直接从环境空气中捕集碳元素。但即便大规模部署，它也绝非灵丹妙药，唯有配合经济体系的快速脱碳才能发挥实效。",

    "card_name/carbon_capture3": "碳封存 3.0",
    "card_enc_entry/carbon_capture3": "前沿碳捕集与封存技术涵盖新型分离膜、固态吸附材料及碳资源化利用工艺。理想的碳捕集方案应当具备高捕集率、低成本、低能耗、易规模化与高安全性，并能将捕获的碳转化为绿色建材等实用产品。",

    "card_name/smog_sucking_vacuum": "直接空气碳捕集",
    "card_enc_entry/smog_sucking_vacuum": "直接从空气中过滤雾霾与捕获二氧化碳排放的净化技术，有助于减少滞留在大气中的过量温室气体；不过高昂的建造与运行能耗仍是制约其大规模普及的主要瓶颈。",

    "card_name/incubator": "科学孵化器",
    "card_enc_entry/incubator": "为科研初创团队、创新企业与独立研究者提供资源扶持的组织形态，最早兴起于 20 世纪 50 年代。科学孵化器通常依托高校、科研院所或政府支持，提供办公与实验室空间、精密科研设备、专家指导及跨界交流平台。",

    "card_name/batteries": "高容量储能电池",
    "card_enc_entry/batteries": "高效储能技术是削减温室气体排放的关键一环：大容量电池既能储存光伏与风电等间歇性可再生能源产出的电力，也是电动汽车的核心部件。鉴于当前锂离子电池开采矿产的环境代价较高，新一代电池技术正致力于降低制造成本并大幅提升储能密度。",

    "card_name/robobees": "仿生机械蜜蜂",
    "card_enc_entry/robobees": "模仿蜜蜂为花朵授粉行为的微型仿生机器人。目前仿生机械蜂仍处于实验室探索阶段，能否实用化尚无定论；虽然它被视为应对蜂群数量锐减的潜在技术备选，但从当下视角来看，直接保护野生传粉昆虫种群或采用人工辅助授粉显然现实得多。",

    "card_name/therma_drill": "深层地热井",
    "card_enc_entry/therma_drill": "利用地球内部地质活动产生的天然热能进行清洁发电与供暖的技术。",

    "card_name/miracle_enzym": "奇迹固碳酶",
    "card_enc_entry/miracle_enzym": "现实中尚未真正问世的理想生物酶：在气候危机语境下，指能够高效吸收空气中的二氧化碳、或直接催化生成充足清洁能源的超级生物酶。目前最接近这一设想的是新发现的 Huc 氢化酶，它能利用空气中微量的氢气发电，但产率极微，相关研究仍处起步阶段。",

    "card_name/space_research": "太空探索研究",
    "card_enc_entry/space_research": "不断拓展人类宇宙认知边界的科学研究领域。发射探测器造访邻近行星是一回事，而在外星球长期维持人类群体生存则远非当下技术所能企及——若想研发星际生存科技、搜寻潜在宜居行星并实施行星地球化改造，势必需要倾注天文数字般的资源。",

    "card_name/moon_commuting": "地月常态通勤",
    "card_enc_entry/moon_commuting": "实现地球与月球之间常态化往返飞行的远期构想。当前人类技术距离在其他行星建立永久定居点仍十分遥远，而距离最近、环境相对明确的月球无疑是难度最低的第一站，可作为迈向跨行星栖居长远目标的试验跳板，但仍需付出极其浩大的努力与资源。",

    "card_name/habitable_planet": "新宜居行星",
    "card_enc_entry/habitable_planet": "过去十余年间，天文学家已发现数千颗太阳系外行星，银河系中或许存在不少能够维系人类生命的类地行星。“第二地球”必须具备适宜的质量体积、拥有液态水，且恰好运行在恒星周围不冷不热的“宜居带（金发姑娘区）”内。但截至目前，我们唯一确知真正适宜人类生存的星球依然只有地球。",

    "card_name/chosen_people_left": "少数精英撤离",
    "card_enc_entry/chosen_people_left": "部分热衷投资商业航天的富豪与企业家抱持的设想：将太空飞船当作地球崩溃时供少数精英逃往外星的方舟。这一计划在经济与技术上本就疑点重重，对留在地球上的绝大多数民众更是极度不公，频繁的火箭发射还会进一步加剧环境破坏。或许团结互助、共同拯救地球才是人类渡过危机的正途？",

    "card_name/planet_b_colonised": "殖民 B 星球",
    "card_enc_entry/planet_b_colonised": "尽管曾有斯蒂芬·霍金等著名物理学家呼吁人类向外星殖民以防备地球浩劫，但把移民外星当作地球灾难“保险单”的美梦在现实中面临无数难关：高昂到难以承受的经济代价、火星等外星球的恶劣生存环境，以及运送数十亿地球人口的绝无可能。它终究只是一个弊端重重的幻想。",

    "card_name/research centers": "科研中心",
    "card_enc_entry/research centers": "科研中心与学术机构是我们深入理解气候变化机理并制定应对方案的中流砥柱。其研究课题横跨气候适应策略、地球工程评估、高精度气候建模以及社会经济抗风险准备等诸多关键领域。",

    "card_name/advanced_robotics": "先进机器人技术",
    "card_enc_entry/advanced_robotics": "在人工智能加持下更具自主性与灵活度的现代机器人，不仅将在工业制造中大显身手，还会深入物流配送、客户服务、教育乃至养老照护等日常生活场景，涵盖无人机、专用特种机器人以及通用人形机器人。",

    "card_name/massive_automation": "大规模自动化",
    "card_enc_entry/massive_automation": "制造业的全面自动化有望大幅提升生产效率，在降低经济成本的同时削减单位产出的资源能耗与环境代价；若能配以妥善的社会分配改革，还将推动更深远的政治与社会进步。",

    "card_name/human_engineering": "人体改造工程",
    "card_enc_entry/human_engineering": "将生物与电子工程技术植入人体以增强生理与心智机能的设想：初级阶段可用于矫正视力或治疗糖尿病等慢性疾病；更激进的形态则涉及脑机接口，甚至改造人体以适应极端气候环境。该领域虽有望改善人类健康，却也伴随着严峻的伦理与社会争议。",

    "card_name/modified_babies": "定制婴儿",
    "card_enc_entry/modified_babies": "通过编辑人类胚胎 DNA 以消除特定遗传疾病或强化特定性状的技术。这一做法至今争议极大，不仅可能给后代带来难以预料的遗传并发症，更极易诱发基于“基因歧视”的深层社会不平等。",

    "card_name/vr_worlds": "虚拟现实世界",
    "card_enc_entry/vr_worlds": "利用数字技术构建的沉浸式虚拟现实空间。在应对气候变化方面，虚拟现实技术大有用武之地：不仅能减少大量商务差旅与通勤碳排放，更有望重塑人类远程协作与日常社交的方式。",

    "card_name/vr_fully_utopia": "虚拟现实乌托邦",
    "card_enc_entry/vr_fully_utopia": "让全人类彻底“生活”在逼真虚拟幻境中的假想社会。这一构想在科幻作品与部分未来主义者中颇为流行，却牵涉深刻的伦理与社会悖论——当人们不再关心虚拟世界之外的现实处境时，自然也会对现实中愈演愈烈的环境与社会危机彻底麻木。",

    "card_name/geoengineering": "地球工程",
    "card_enc_entry/geoengineering": "旨在对地球自然气候系统实施超大规模人为工程干预以抵消全球变暖的一系列方案。除了棘手的伦理、地缘政治与技术可行性争议外，地球工程还潜藏着因未知副作用而令气候危机雪上加霜的巨大风险。",

    "card_name/meteo_models": "气象预测模型",
    "card_enc_entry/meteo_models": "帮助人类深度解析气候变化规律的高性能计算机数值模型。精密的气候与气象模型能准确预测气候变化对全球生态、农业收成乃至传染病传播的冲击，从而指导决策者提前部署最具针对性的防灾减灾措施。",

    "card_name/controlled_weather": "人工干预天气",
    "card_enc_entry/controlled_weather": "通过向云层播撒碘化银等催化剂来改变云微物理过程、促使其提前降水的气象干预技术，可用于局部缓解旱情或调控强降水。",

    "card_name/precision_agriculture": "精准农业",
    "card_enc_entry/precision_agriculture": "依托卫星精准定位、无人机遥感监测与自动化农机，实现定量播种与精确施用化肥农药的现代农业体系，广泛适用于农作物种植与畜牧养殖，能显著提升农情诊断、科学决策与资源利用效率。",

    "card_name/resistant_crops": "抗逆转基因作物",
    "card_enc_entry/resistant_crops": "通过基因工程改良性状以应对农业严峻挑战并减缓气候冲击的新型作物：例如耐除草剂作物可在除草作业中安然无恙，抗虫转基因作物则通过引入杀虫蛋白基因有效抵御害虫侵袭，减少农药滥用与歉收风险。",

    "card_name/lab_food": "实验室培育食品",
    "card_enc_entry/lab_food": "在生物实验室内利用细胞培养技术生产的肉类与乳制品，无需饲养和屠宰活体动物。尽管并非传统天然食材，这类培养食品未来有望大幅减少大规模畜牧养殖所需的土地、饲料消耗以及巨量牲畜温室气体排放。",

    "card_name/hydropony": "水培农业",
    "card_enc_entry/hydropony": "不依赖传统土壤，而是直接调配精准营养液在受控环境中高效培育瓜果蔬菜的现代无土栽培技术。",

    "card_name/artificial_ecosystems": "人工生态系统",
    "card_enc_entry/artificial_ecosystems": "由人工模拟构建的功能性生态设施，例如利用水生植物与微生物群落净化污水的人工湿地，或为濒危物种专门营造的庇护栖息地与退化生态修复区；此外也可用于提升作物产量或驱动生物燃料反应器。",

    "card_name/coastal_bariers": "海岸防洪屏障",
    "card_enc_entry/coastal_bariers": "旨在抵御海平面上升与风暴潮侵袭的海岸防护基础设施，包括人工沙坝、防波海堤与巨型挡潮闸坝。随着洪涝灾害愈发频繁，修筑海岸屏障虽耗资不菲，但相比整体搬迁沿海人口稠密城市或任由洪灾肆虐，其代价仍低得多。",

    "card_name/artificial_corals": "人工珊瑚礁",
    "card_enc_entry/artificial_corals": "通过投放人造礁体为鱼类及原本栖息于天然珊瑚礁的海洋生物重建家园的技术。天然珊瑚礁正饱受海水酸化威胁，人工珊瑚礁是缓解栖息地丧失的手段之一；然而倘若海水温度持续攀升，单靠这项技术也无法挽救海洋生物多样性。",

    "card_name/atmospheric_aerosols": "平流层气溶胶",
    "card_enc_entry/atmospheric_aerosols": "向平流层喷洒硫酸盐等气溶胶微粒以反射部分太阳辐射、从而为地球降温的太阳地球工程设想。然而一旦中途停止喷洒，被压制的温室效应将瞬间反弹导致气温飙升（终止冲击），给全球生命带来灭顶之灾；此外削弱日照还会扰乱全球季风与生态，甚至诱发大饥荒。",

    "card_name/reflective_sheets": "冰川反光毯",
    "card_enc_entry/reflective_sheets": "又称“太阳毯”，是一种旨在延缓冰川与冰山消融的试验性方案：在冰体表面铺设高反射率覆盖材料，将更多太阳辐射热反射回太空而非被冰层吸收。该构想目前仍属未经大规模验证的初步探索，尚无定论性的成效研究。",

    "card_name/radiative_cooling": "辐射制冷材料",
    "card_enc_entry/radiative_cooling": "能够以特定红外波段穿透大气窗口、将地表吸收的热量直接辐射排向浩瀚外太空的特种涂料、薄膜与超材料。若能在全球建筑与地表大面积铺设，有望辅助降低环境温度；但大规模实施成本极高，实际气候效应亦存在不确定性。",

    "card_name/space_mirrors": "太空反射镜阵",
    "card_enc_entry/space_mirrors": "在地球轨道或拉格朗日点部署巨型反射镜阵列，通过遮挡或偏转一小部分射向地球的阳光来实现全球降温的太空工程构想。尽管概念早已有之，但其工程可行性至今成疑，不仅造价堪称天文数字，还对地球生态系统潜藏极高风险。",

    "card_name/planetary_thermostat": "行星恒温器",
    "card_enc_entry/planetary_thermostat": "集多种地球工程手段于大成、使人类得以随心所欲精准调控地球气候与温度的终极构想。目前我们既不清楚究竟需要突破哪些具体技术才能令其可靠运转，在地球生态系统如此脆弱复杂的前提下，这一宏大愿景能否真正实现更是未知数。",

    # =========================================================================
    # ALL 116 EVENT CARD NAMES IN I2LANGUAGES (113 unique SO keys + 3 extra keys)
    # =========================================================================
    "events/100_year_floods": "百年一遇大洪水",
    "events/Peatland_drying": "泥炭地干涸",
    "events/acidic_oceans": "海洋酸化",
    "events/aging_demography": "人口老龄化",
    "events/agricultural_calamity": "农业大灾",
    "events/ai_gone_rogue": "失控人工智能",
    "events/all_wildlife_extinct": "野生动物灭绝",
    "events/amazon_forest_collapse": "亚马孙雨林崩溃",
    "events/antarctic_collaps": "南极冰盖崩塌",
    "events/anti_clima_movement": "反环保运动",
    "events/asteroid_swarm": "小行星群掠袭",
    "events/biodiversity_breakdown": "生物多样性崩溃",
    "events/boreal_forest_collapse": "北方针叶林崩溃",
    "events/chaos": "天下大乱",
    "events/chaotic_monsoons": "季风紊乱",
    "events/clima_apathy": "气候冷漠症",
    "events/climate_change_refusal_campaign": "石化游说攻势",
    "events/climate_refugees": "气候难民潮",
    "events/coastal_refugees": "沿海难民潮",
    "events/concrete_recycling": "混凝土循环再生",
    "events/coral_bleaching": "珊瑚大规模白化",
    "events/crop_failure": "农作物歉收",
    "events/crumbling_infrastructure": "基础设施坍塌老化",
    "events/dead_corals": "珊瑚礁死亡",
    "events/dead_oceans": "海洋死寂",
    "events/deadly_heatwaves": "致命热浪",
    "events/decadent_lifestyles": "奢靡享乐风气",
    "events/deep_see_fishing": "深海过度捕捞",
    "events/desinformation_campaign": "虚假信息攻势",
    "events/destructive_hurricanes": "毁灭性飓风",
    "events/draws_and_pools": "林地与水塘",
    "events/ecological_disbalanc": "生态失衡",
    "events/ecosystem_breakdown": "生物圈崩溃",
    "events/ekoterorism": "生态恐怖主义",
    "events/end_of_pollutant_regulation": "未受控污染物",
    "events/energy_shortage": "能源短缺",
    "events/enviro_refusal": "否认气候变化",
    "events/extinction_of_pollinators": "传粉昆虫灭绝",
    "events/fake_enviro_labels": "伪造环保标签",
    "events/fall_of_civilizations": "文明覆灭",
    "events/financial_crisis": "金融危机",
    "events/food_chain_disruption": "食物链断裂",
    "events/food_conflicts": "粮食冲突",
    "events/food_shortage_at_equator": "赤道大饥荒",
    "events/food_wasting_campaign": "杜绝浪费粮食",
    "events/forest_fires": "森林大火",
    "events/fossil_backed_desinformation": "石化资本造谣",
    "events/fringe_research": "前沿边缘研究",
    "events/garbage_landslides": "垃圾山滑坡",
    "events/gas_shortage": "天然气短缺",
    "events/general_strike": "全面大罢工",
    "events/greenwashing": "漂绿营销",
    "events/heatwaves": "热浪来袭",
    "events/hunger_strikes": "绝食抗议",
    "events/intense_drought": "严重干旱",
    "events/invasive_plants": "入侵杂草蔓延",
    "events/kelp_forest_breakdown": "巨藻林退化崩溃",
    "events/kessler_syndrom": "凯斯勒综合征",
    "events/lack_drinking water": "饮用水短缺",
    "events/lack_nuclear_fuel": "铀燃料短缺",
    "events/lack_of_fossil_fuels": "化石燃料枯竭",
    "events/lack_rare_metals": "稀有矿产短缺",
    "events/last_elephants": "最后的大象",
    "events/local_hunger_revolutions": "地方饥荒暴动",
    "events/local_protests": "地方抗议",
    "events/locl_conflicts": "地区武装冲突",
    "events/marine_life_decline": "海洋生物衰退",
    "events/mass_ekoterorism": "大规模生态恐怖主义",
    "events/mass_flight_to_poles": "向极地大逃亡",
    "events/mass_protests": "大规模抗议",
    "events/massive_floods": "特大洪灾",
    "events/massive_migration": "大规模人口迁徙",
    "events/mega_drought": "超级大旱",
    "events/melting_arctic_ice": "北极海冰消融",
    "events/monocultur_prohibition": "反单一栽培法案",
    "events/new_clima_deal": "新气候协议",
    "events/nitrogen_run_off": "氮肥径流污染",
    "events/no_arctic_reflections": "北极反照率丧失",
    "events/no_drinking_water": "饮用水断绝",
    "events/no_greenland": "格陵兰野火",
    "events/no_more_coffee": "咖啡短缺",
    "events/no_to_consumerism": "抵制消费主义",
    "events/nuclear_catastrophe": "核灾难",
    "events/nuclear_cleanup": "核污染清理",
    "events/nuclear_spill": "放射性泄漏",
    "events/ocean_current_disruption": "洋流循环中断",
    "events/oil_rig_explosion": "钻井平台爆炸",
    "events/pandemic": "全球大流行病",
    "events/people_starving": "民众饥荒",
    "events/permafrost_collapse": "永久冻土崩解",
    "events/permafrost_melting": "永久冻土融化",
    "events/poverty_protests": "反贫困抗议",
    "events/private_geoengineering": "私营地球工程",
    "events/private_space_travels": "私人太空旅游",
    "events/radical_clima_deal": "激进气候协议",
    "events/regional_clima": "区域气候崩溃",
    "events/resource_wars": "资源争夺战",
    "events/revolutions": "社会革命",
    "events/rising_ocean_levels": "海平面上升",
    "events/science_refusal": "反科学浪潮",
    "events/sinking_of_coastal_countries": "沿海国家淹没",
    "events/slowdown_gulf_stream": "墨西哥湾流减缓",
    "events/social_withdrawal": "社会退缩",
    "events/solar_storm": "太阳风暴",
    "events/super_bacteria": "超级细菌爆发",
    "events/the_end": "世界末日",
    "events/tragic_harvest": "惨淡收成",
    "events/uninhabitable_30pct": "半数陆地荒芜",
    "events/unpredictable_weather": "极端无常天气",
    "events/unregulated_polluters": "失控排污企业",
    "events/wave_of_protectionism": "贸易保护主义浪潮",
    "events/widespread_cancer": "癌症高发蔓延",
    "events/wild_deforestation": "疯狂毁林开荒",
    "events/windless_dark_winter": "无风暗冬",
    "events/world_hunger": "全球大饥荒",
    "events/youth_revolt": "青年抗争浪潮",
}

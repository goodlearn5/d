#!/usr/bin/env python3
"""生成嵹基環保清潔工程：嘉南高 18 個「行政區 × 工項」在地 SEO 獨立專頁、總覽頁 areas/index.html 與 sitemap.xml"""

import html
import json
import os

ROOT = "/Users/lijingyan/Desktop/阿姨"
BASE_URL = "https://goodlearn5.github.io/d"
AREAS_DIR = os.path.join(ROOT, "areas")
os.makedirs(AREAS_DIR, exist_ok=True)

TODAY = "2026-12-19"

AREAS = [
    # ------------------------------------------------------------------ 嘉義 (5)
    {
        "slug": "chiayi-city",
        "region": "嘉義",
        "admin_area": "嘉義市",
        "short_name": "嘉義市（東區・西區）",
        "h1_area": "嘉義市東區・西區",
        "prefill": "嘉義市",
        "zones": ["文化路商圈", "嘉義車站周邊", "後站工業住宅帶", "湖子內重劃區"],
        "meta_desc": "嘉義市（東區、西區）專業疏濬清淤、高壓水刀通管、餐飲截油槽抽取、18米深層抽污泥與管內水泥油塊切除。服務湖子內重劃區、文化路商圈與老透天防火巷。電話 0978-771-779。",
        "hero_lead": "針對嘉義市東區、西區高密度餐飲街區、老舊連棟透天窄小防火巷與湖子內新建重劃工地，提供免開挖高壓水刀切除、截油槽抽取與地下室筏基深槽抽泥。",
        "cases": [
            ("文化路・站前餐飲截油槽與油塊切除", "商圈餐廳與飲料街長期累積油脂皂化結成硬塊，造成廚房地排回水。採用全槽真空抽泥＋隔板濾籃高壓清洗，並以旋轉水刀剝離幹管油垢。"),
            ("湖子內重劃區工地水泥堵管與筏基抽泥", "新建案灌漿或室內泥作後水泥漿誤入排水管凝固，免敲磁磚直接伸入旋轉銑削刀頭破碎切除；地下 B2–B4 筏基深坑泥漿同步高揚程抽吸。"),
            ("市區老透天狹窄防火巷水溝長距清疏", "面對工程車難以駛入的舊社區窄巷暗溝，將機具停於外圍道路接駁長距離高壓水刀管與抽泥軟管，分段沖散淤泥並回收廢水。"),
        ],
        "faqs": [
            ("嘉義市文化路或中山路巷弄太窄、車子開不進去也能清溝或水刀通管嗎？", "可以。我們常在嘉義市區執行長距離接管作業，機具停妥於安全道路邊後延伸高壓水刀管與吸泥軟管進入防火巷或店面後方施工。"),
            ("嘉義市湖子內新建透天或大樓發現排水管被水泥堵死，一定得敲地板嗎？", "不一定。建議先由清潔口或人孔評估管徑與堵塞長度，多數未完全壓扁或整段灌實之水泥殘漿塊，皆可嘗試高壓旋轉銑削水刀免開挖切除。"),
            ("嘉義市區餐廳或大樓管委會委外抽截油槽與洗污水幹管，可以開報帳憑證嗎？", "可以。嵹基環保清潔工程為政府核准立案商號（統一編號：61536769），可配合公司行號與管委會核銷程序開立正式合法稅務憑證。"),
        ],
    },
    {
        "slug": "chiayi-minxiong",
        "region": "嘉義",
        "admin_area": "嘉義縣",
        "short_name": "民雄・頭橋工業區",
        "h1_area": "嘉義民雄・頭橋工業區",
        "prefill": "嘉義縣民雄鄉",
        "zones": ["民雄工業區", "頭橋工業區", "中正大學商圈", "民雄市區"],
        "meta_desc": "嘉義民雄與頭橋工業區專業疏濬、18米深層污泥抽取、廠區箱涵涵管清淤、高壓水刀通管與截油槽抽取。嵹基環保清潔工程（統編 61536769）電話 0978-771-779。",
        "hero_lead": "深耕民雄工業區、頭橋工業區廠務歲修需求，同時支援中正大學周邊餐飲商圈與密集集合住宅之截油槽抽取、防火巷清溝與硬塊切除。",
        "cases": [
            ("民雄／頭橋工業區深層沉澱池 18 米抽泥", "工廠廢水處理單元與沉砂深槽底泥經年壓實，一般抽肥車超過 8 公尺即吸不上來；配置高揚程深抽機組搭配水力造漿抽清底部濃泥。"),
            ("廠區雨水箱涵與聯外涵管清淤防淹水", "汛期豪雨前針對廠內大型箱涵、過路涵管與製程側溝實施大流量高壓水刀沖推，下游人孔同步抽吸避免二次污染。"),
            ("學區商圈餐廳截油槽定期保養與水刀洗管", "解決學區高周轉餐飲店面油水外溢、截油槽異味與主幹管反覆堵塞，可依營業時間安排施作時段。"),
        ],
        "faqs": [
            ("民雄工業區工廠深達 12 至 16 米的廢水調節池底泥抽得起來嗎？", "可以評估施作。我們的深抽機組最大垂直作業深度可達 18 公尺，現勘時請先告知人孔開口尺寸與車輛可停靠距離。"),
            ("頭橋工業區老廠房排水管線內累積多年硬垢與泥砂，能用高壓水刀一次洗淨嗎？", "高壓水刀採前後向 360 度反推噴頭，可剝離管壁附著油垢與沉砂，相較傳統電動鐵條更能恢復原有通水斷面。"),
            ("工廠配合環保申報或歲修排程，能否假日進場施作？", "可提前來電 0978-771-779 預約勘查與排定歲修時段，並配合現場廠務職安檢點與報帳憑證需求。"),
        ],
    },
    {
        "slug": "chiayi-taibao",
        "region": "嘉義",
        "admin_area": "嘉義縣",
        "short_name": "太保・嘉太・馬稠後",
        "h1_area": "嘉義太保・嘉太工業區・馬稠後",
        "prefill": "嘉義縣太保市",
        "zones": ["嘉太工業區", "馬稠後產業園區", "嘉義高鐵特區", "縣治特區"],
        "meta_desc": "嘉義太保、嘉太工業區、馬稠後產業園區與高鐵特區：18米深層污泥抽取、工地水泥塊免開挖切除、箱涵涵管清淤與水刀通管。電話 0978-771-779。",
        "hero_lead": "支援嘉太工業區與馬稠後產業園區廠房廢水深槽抽泥，以及嘉義高鐵特區周邊新建案地下筏基抽泥與灌漿水泥堵管緊急搶通。",
        "cases": [
            ("高鐵特區新建工程水泥殘漿堵管救援", "大型建案地下室吊管與排水幹管於灌漿後遭水泥漿凝結封管，以旋轉水刀切刀噴頭免開挖定向破碎切除。"),
            ("馬稠後／嘉太工業區製程深槽與箱涵疏濬", "廠區雨水排放箱涵、製程沉砂井與深層廢水池清淤，依職安局限空間標準優先採用免入槽遠端抽吸工法。"),
            ("縣治特區社區大樓地下室污水坑保養", "協助集合住宅管委會抽除 B2–B4 污水坑淤泥並清洗公共污水幹管，降低幫浦卡死與地下室淹水風險。"),
        ],
        "faqs": [
            ("馬稠後產業園區新設食品廠或加工廠需要定期抽取截油槽嗎？", "建議依實際排水量每月至每季巡檢抽取浮油與底泥，並視管壁油垢累積情況搭配水刀清洗幹管。"),
            ("太保工地連續壁泥漿池深達 15 至 18 米，一般抽水機抽不動怎麼辦？", "可由我們調派高揚程深層抽泥系統並搭配槽底高壓擾動造漿，將高比重沉積泥漿穩定抽升至地面槽體。"),
            ("配合營造廠或科技廠承攬進場，有執行氣體偵測等安全檢點嗎？", "有。涉及箱涵、人孔與深槽作業前皆實施通風換氣與氣體檢點，並優先採地面遠端操作避免無防護入槽。"),
        ],
    },
    {
        "slug": "chiayi-shuishang",
        "region": "嘉義",
        "admin_area": "嘉義縣",
        "short_name": "水上・南靖產業園區",
        "h1_area": "嘉義水上・南靖產業園區",
        "prefill": "嘉義縣水上鄉",
        "zones": ["水上鄉", "南靖產業園區", "水上工業聚落", "台一線周邊商圈"],
        "meta_desc": "嘉義水上鄉與南靖產業園區專業疏濬清淤、箱涵涵管清疏、防火巷水溝清理、截油槽抽取、18米深抽污泥與水泥油塊切除。電話 0978-771-779。",
        "hero_lead": "迅速支援嘉義水上鄉與南靖產業園區之工廠排水涵管清淤、深井沉砂槽抽泥、住宅社區防火巷暗溝疏通及餐飲截油槽維護。",
        "cases": [
            ("工廠側溝、涵管與箱涵汛期前清淤", "排除長期堆積的廠區泥砂與樹根雜物，於颱風梅雨季來臨前恢復完整通水斷面，避免低窪廠房積水倒灌。"),
            ("透天社區防火巷狹窄水溝深度清洗", "長距離接駁高壓清洗與抽泥管線深入防火巷清除黏稠油垢與黑泥，同步回收廢水並復歸溝蓋。"),
            ("深層集水井抽泥與硬質水泥塊排除", "處理工地與老舊廠房深達 18 公尺之底泥抽除，並以旋轉水刀免開挖粉碎管內凝固水泥漿與皂化硬塊。"),
        ],
        "faqs": [
            ("水上鄉一般住家後方水溝積水發臭，只有幾十公尺也能預約嗎？", "可以。請先來電 0978-771-779 說明水溝長度與巷口停車狀況，我們將評估最合適的接管方式與透明報價。"),
            ("南靖產業園區周邊廠房需要清理大口徑排水涵管，如何估價？", "依涵管口徑、總長度、淤泥板結硬度及人孔蓋距離評估，現場實勘後明確報價。"),
            ("水泥漿堵住排水管已經找過一般通管機鑽不動，還能搶救嗎？", "可先安排現勘確認是否為管內局部水泥塊堵塞；若管體尚未壓毀變形，旋轉水刀銑削切除多能免開挖救回。"),
        ],
    },
    {
        "slug": "chiayi-puzi",
        "region": "嘉義",
        "admin_area": "嘉義縣",
        "short_name": "朴子・大埔美周邊",
        "h1_area": "嘉義朴子・大埔美園區周邊",
        "prefill": "嘉義縣朴子市",
        "zones": ["朴子市", "朴子工業區", "大埔美精密機械園區", "長庚醫療周邊商圈"],
        "meta_desc": "嘉義朴子、朴子工業區與大埔美精密機械園區周邊：18米深層污泥抽取、食品廠截油槽清洗、水刀通管、箱涵清淤與水泥油塊切除。電話 0978-771-779。",
        "hero_lead": "涵蓋朴子市區、朴子工業區並支援大埔美精密機械園區食品／科技廠房之深層廢水池抽泥、團膳截油槽抽取與雨水箱涵清疏。",
        "cases": [
            ("園區精密與食品廠 18 米深槽污泥抽除", "協助廠務處理大型沉澱池、調節池與沉砂深槽底泥，配合歲修時段高效率造漿抽吸清除。"),
            ("長庚醫療周邊餐飲街截油槽與油垢水刀", "解決醫療商圈與團膳央廚截油槽溢油及排水管油塊硬化問題，定期抽洗避免影響營業排水。"),
            ("朴子舊城區排水溝渠與過路涵管清淤", "排除低窪路段與老屋巷弄溝渠長年淤沙積葉，保持雨季排水順暢無異味。"),
        ],
        "faqs": [
            ("大埔美園區食品廠的截油槽與後端污水幹管能一次一起處理嗎？", "可以。我們常採「全槽抽油泥＋高壓沖洗隔板濾籃＋後端幹管水刀清洗」一次完成，避免只洗槽體卻留著後管油垢。"),
            ("朴子或海線低窪區廠房雨水箱涵長期積泥，會不會沖洗後又流回別家水溝？", "不會。施作時皆於下游集水人孔同步進行真空抽吸回收，確保淤泥集中清除、不造成二次污染。"),
            ("企業或機關學校需要事先提供報價單與統編資料建檔嗎？", "可以。嵹基為核准立案商號（統編 61536769），可配合廠務採購流程提供報價與合法稅務憑證。"),
        ],
    },
    # ------------------------------------------------------------------ 台南 (7)
    {
        "slug": "tainan-yongkang",
        "region": "台南",
        "admin_area": "臺南市",
        "short_name": "永康・永康科工區",
        "h1_area": "台南永康（永康工業區・科工區）",
        "prefill": "台南市永康區",
        "zones": ["永康工業區", "永康科技工業區", "中華路／大橋商圈", "東橋重劃區"],
        "meta_desc": "台南永康專業水刀通管、18米深層污泥抽取、截油槽抽取、水泥塊油塊切除與箱涵水溝清淤。支援永康工業區、永康科工區、東橋重劃區。電話 0978-771-779。",
        "hero_lead": "專攻台南永康工業區與永康科技工業區廠務深槽抽泥、中華路／大橋高密度餐飲截油槽與硬油塊切除，以及東橋新大樓工地水泥堵管免開挖搶通。",
        "cases": [
            ("永康／科工區工廠深層廢水池 18 米抽泥", "針對金屬加工、食品製造與電子協力廠之深層沉砂槽與厭氧池，突破傳統抽肥車 8 米吸程限制徹底抽清底泥。"),
            ("中華路・大橋餐飲商圈硬油塊水刀切除", "連鎖餐廳與大型央廚排水管壁長期累積厚重皂化油塊，以 360 度高壓水刀與旋轉切刀頭剝離除垢，免敲地磚停業。"),
            ("東橋重劃區新建案水泥漿堵管與筏基坑", "工地灌漿後水泥流入排水橫管凝固堵死，現場評估免開挖高壓銑削切除；地下多層筏基坑同步支援深層抽吸。"),
        ],
        "faqs": [
            ("台南永康工廠深達 15 米的廢水池抽泥，需要提前準備什麼？", "請先告知槽體開口尺寸、預估深度、車輛停靠位置與現場水源，我們將配置對應的高揚程深抽設備與通風安全裝備。"),
            ("永康中華路或大橋社區大樓地下室污水幹管反覆堵塞，水刀通管能撐多久？", "高壓水刀是將管壁 360 度油垢與泥砂徹底剝離並沖出，相較只鑽小洞的彈簧條更能恢復通水斷面，實際週期視住戶與店面油脂排放量而定。"),
            ("台南跨區派工會另外亂收高額車馬費嗎？", "嘉義、台南、高雄皆屬本公司主力服務區，報價前皆依現場難度與距離事先透明說明，絕不現場任意加價。"),
        ],
    },
    {
        "slug": "tainan-nanke",
        "region": "台南",
        "admin_area": "臺南市",
        "short_name": "南科（善化・新市・安定）",
        "h1_area": "台南南科（善化・新市・安定）",
        "prefill": "台南市善化／新市／安定（南科）",
        "zones": ["南部科學園區", "善化區", "新市區", "安定區"],
        "meta_desc": "台南南科（善化、新市、安定）科技廠務 18 米深抽污泥、廠區箱涵涵管清淤、新建工地水泥塊切除、高壓水刀通管與員工餐廳截油槽抽取。電話 0978-771-779。",
        "hero_lead": "配合南科科技廠房與協力營造廠之高標準工安要求，提供地下深槽 18 米抽泥、園區箱涵清疏、LM 特區新建案水泥殘漿切除及團膳截油槽保養。",
        "cases": [
            ("南科廠務與營造工地 18 米深槽／筏基抽泥", "針對地下多層筏基坑、連續壁泥漿槽與廠內大型沉澱深池，實施免入槽優先之高揚程抽吸造漿作業。"),
            ("善化 LM 特區／新市新建住宅水泥堵管搶通", "驗收前發現排水管誤灌水泥漿結塊，利用旋轉水刀定向銑削碎石，保護既有管壁並免除敲地復原延誤交屋。"),
            ("科技廠員工餐廳截油槽與雨水箱涵歲修", "依廠區停機或離峰時段排程執行全槽抽油泥、高壓洗管及聯外排水涵管清疏，提供合法稅務憑證利於核銷。"),
        ],
        "faqs": [
            ("南科廠區對局限空間作業要求很嚴，你們有遵循相關職安規定嗎？", "有。涉及人孔、箱涵與深槽作業前皆落實強制通風與氣體濃度檢點，並優先採取地面遠端抽吸與水刀機械化操作。"),
            ("善化、新市、安定一帶的廠房或餐廳可以定期簽約保養截油槽嗎？", "可以，可依排油量規劃每月或每季定期巡檢抽洗與幹管水刀清洗保養，歡迎來電 0978-771-779 洽談。"),
            ("工地急件水泥塊堵管最快怎麼安排勘查？", "請直接撥打專線說明管徑、堵塞位置與棟別，或於下方表單留下聯絡電話，專人會優先回電評估機具進場時間。"),
        ],
    },
    {
        "slug": "tainan-annan",
        "region": "台南",
        "admin_area": "臺南市",
        "short_name": "安南・科工區・九份子",
        "h1_area": "台南安南（科工區・和順工業區・九份子）",
        "prefill": "台南市安南區",
        "zones": ["台南科技工業區", "和順工業區", "九份子重劃區", "海佃／安中商圈"],
        "meta_desc": "台南安南區、台南科工區、和順工業區與九份子重劃區：18米深污泥抽取、大型箱涵清淤、水刀通管、水泥塊切除與截油槽抽取。電話 0978-771-779。",
        "hero_lead": "涵蓋台南科技工業區與和順工業區重型廠房清淤，並支援九份子重劃區高樓筏基深坑抽泥、工地水泥殘漿切除及密集住宅暗溝清疏。",
        "cases": [
            ("科工區／和順工業區沉砂深池與箱涵疏濬", "處理製程污泥沉澱槽 18 米深抽與廠區聯外大口徑涵管泥砂清推，降低豪雨倒灌與環保稽查風險。"),
            ("九份子高樓建案 B3–B5 筏基坑與水泥切塊", "地下深層筏基泥漿難以用一般抽水機排除，調派高揚程深抽機組搭配管內水泥結塊免開挖切除一次處理。"),
            ("安南透天與餐飲聚落防火巷水溝／截油槽", "針對海佃路、安中路周邊餐飲油垢硬化堵塞與窄巷排水溝黑泥淤積，提供長距離接管清洗與廢水回收。"),
        ],
        "faqs": [
            ("台南科工區廠區內有數百公尺長的雨水箱涵，能分段清淤嗎？", "可以。會依現場人孔間距分段進行高壓水刀沖推，並於下游人孔端同步真空抽吸回收泥砂。"),
            ("九份子新建大樓地下室有車道限高問題，怎麼進場抽深坑？", "請於勘查時告知車道淨高與集水坑位置，我們會評估將主機停於地面並延伸長距離強化管線進入地下室施作。"),
            ("廠房抽除的廢污泥與截油槽油泥會怎麼處理？", "嚴禁隨意傾倒或排入側溝，悉依現場一般／事業廢棄物屬性配合合法清運處理規範辦理。"),
        ],
    },
    {
        "slug": "tainan-downtown",
        "region": "台南",
        "admin_area": "臺南市",
        "short_name": "台南市區（東/中西/北/南/安平）",
        "h1_area": "台南市區（東區・中西區・北區・南區・安平）",
        "prefill": "台南市區（東／中西／北／南／安平）",
        "zones": ["中西區餐飲街", "東區商圈", "北區／南區", "安平觀光區"],
        "meta_desc": "台南市區（東區、中西區、北區、南區、安平）截油槽抽取、硬化油塊免開挖切除、高壓水刀通管、老屋防火巷水溝清淤與地下室抽泥。電話 0978-771-779。",
        "hero_lead": "專為台南中西區／安平高密度餐飲小吃與飯店、東區／北區集合住宅地下室與老城區狹窄巷弄，提供不傷裝潢之高壓水刀清洗與長距離清溝服務。",
        "cases": [
            ("觀光餐飲與飯店截油槽＆皂化硬油塊切除", "台南老店與觀光餐廳管線常累積磚塊級硬化油脂，免敲復古磁磚地板，直接以旋轉水刀頭破碎並抽吸油塊。"),
            ("老城區超窄防火巷暗溝長距離高壓清淤", "針對工程車完全無法駛入的歷史巷弄與連棟老屋後方水溝，外圍停車拉長管深入沖刷淤泥並抽除異味源。"),
            ("東區・安平大樓地下室污水坑與主幹管保養", "協助管委會年度清洗吊管、抽取深層地下室污水坑底泥，並開立正式報帳憑證供財務核銷。"),
        ],
        "faqs": [
            ("中西區或安平餐飲店面白天做生意，可以配合非尖峰時段來抽截油槽嗎？", "可以提前來電 0978-771-779 預約合適時段，減少對門市出餐與客流的干擾。"),
            ("台南老屋改建餐廳的鑄鐵管或 PVC 管很脆，水刀通管會不會打破？", "不會硬灌最高壓。我們會依管材新舊與堵塞物硬度調整壓力與噴頭孔徑，安全剝離管壁油脂與硬化結塊。"),
            ("舊社區巷弄窄小，只用電排孔或清潔口也能做水刀通管嗎？", "需視孔徑與轉折數現場評估，多數情況皆能從既有清潔口或屋外陰井逆沖清通。"),
        ],
    },
    {
        "slug": "tainan-rende",
        "region": "台南",
        "admin_area": "臺南市",
        "short_name": "仁德・歸仁・沙崙",
        "h1_area": "台南仁德・歸仁（保安工業區・高鐵沙崙）",
        "prefill": "台南市仁德／歸仁區",
        "zones": ["仁德工業區", "保安工業區", "歸仁區", "高鐵沙崙特區"],
        "meta_desc": "台南仁德、歸仁、保安工業區與沙崙特區：18米深層污泥抽取、工廠箱涵涵管清淤、高壓水刀通管、截油槽抽取與水泥塊切除。電話 0978-771-779。",
        "hero_lead": "支援仁德與保安工業區傳產及食品廠深層廢水池 18 米抽泥，並協助歸仁／高鐵沙崙新建工程水泥殘漿堵管切除與廠外涵管疏濬。",
        "cases": [
            ("仁德／保安工業區 18 米深池與廢水涵管清淤", "針對大型廢水處理槽底部壓實重泥進行造漿深抽，同步清疏廠外排放涵管防止雨季回淹。"),
            ("沙崙綠能特區與新建工地水泥堵管救援", "排除施工期間誤灌進排水管之凝固水泥塊，以旋轉水刀免開挖粉碎並回抽碎礫。"),
            ("食品廠截油槽與社區防火巷暗溝清理", "徹底抽除浮油及底層澱粉渣泥，並針對仁德歸仁密集住宅後方防火巷進行長距水刀清溝。"),
        ],
        "faqs": [
            ("仁德工業區低窪廠房每逢大雨就積水，清理箱涵涵管有什麼要注意的？", "建議於梅雨或颱風前檢查聯外涵管淤砂高度，清淤時由下游往上游分段沖推並抽吸回收，確保通水斷面真正打開。"),
            ("沙崙工地地下筏基積滿高濃度泥漿水，深度超過 12 米能抽嗎？", "可以。我們專精處理 18 公尺以內之深層污泥抽吸，現場確認開口與停靠距離即可安排進場。"),
            ("公司與管委會需要事先評估報價，可以直接約現勘嗎？", "可以，請直接來電 0978-771-779 或於下方表單留下聯絡方式，專人將安排現場勘查。"),
        ],
    },
    {
        "slug": "tainan-xinying",
        "region": "台南",
        "admin_area": "臺南市",
        "short_name": "新營・柳營工業區",
        "h1_area": "台南新營・柳營（新營工業區・柳營科工區）",
        "prefill": "台南市新營／柳營區",
        "zones": ["新營工業區", "柳營科技工業區", "新營市區", "鹽水／後壁周邊"],
        "meta_desc": "台南新營與柳營工業區、柳營科工區專業疏濬清淤、18米深層污泥抽取、箱涵涵管清疏、水刀通管、截油槽抽取與水泥油塊切除。電話 0978-771-779。",
        "hero_lead": "駐點鄰近台南溪北核心，機動支援新營工業區、柳營科技工業區廠務深層厭氧／沉澱池抽泥、箱涵疏濬及市區大樓污水幹管水刀清洗。",
        "cases": [
            ("新營／柳營工業區厭氧槽與深層沉澱池抽泥", "配置高揚程深抽機組處理深達 18 米之高濃度工業污泥，降低人員進入缺氧深槽的風險。"),
            ("廠區排水箱涵與過路涵管高壓水刀清疏", "針對長年沉積泥砂、水垢與落葉進行分段大流量沖推並同步真空抽吸回收。"),
            ("新營市區大樓幹管、餐飲截油槽與防火巷", "處理老大樓污水管反覆反水、餐飲業油脂硬化堵塞與透天社區後方窄溝淤塞問題。"),
        ],
        "faqs": [
            ("新營到柳營科工區一帶，可以安排當天或隔天現場勘查嗎？", "因地處主力服務圈內，請直接致電 0978-771-779 確認當日車組排程，通常可迅速安排勘查。"),
            ("食品或畜產相關加工廠的厚重油脂槽與硬油管也能一起清嗎？", "可以，截油槽全槽抽洗後可直接銜接旋轉水刀清洗後端排水幹管，徹底移除皂化硬塊。"),
            ("完工後能否配合提供正式發票憑證報帳？", "可以，統一編號 61536769 政府立案商號，可配合企業廠務與公家單位核銷程序開立正式合法稅務憑證。"),
        ],
    },
    {
        "slug": "tainan-guantian",
        "region": "台南",
        "admin_area": "臺南市",
        "short_name": "官田・麻豆・佳里",
        "h1_area": "台南官田・麻豆・佳里（官田／麻豆工業區）",
        "prefill": "台南市官田／麻豆／佳里區",
        "zones": ["官田工業區", "麻豆工業區", "佳里區", "六甲／下營周邊"],
        "meta_desc": "台南官田工業區、麻豆工業區與佳里區：食品廠截油槽抽取、18米深層污泥抽吸、溝渠涵管清淤、高壓水刀通管與水泥油塊切除。電話 0978-771-779。",
        "hero_lead": "支援官田工業區、麻豆工業區與佳里周邊之食品加工、傳產工廠廢水深池抽泥、截油槽保養與低窪區域溝渠箱涵清疏。",
        "cases": [
            ("官田／麻豆工業區廢水池 18 米深抽與洗管", "解決高濃度底泥長期沉積造成有效池容縮減，搭配製程管線高壓水刀除垢維持正常排放效率。"),
            ("食品廠與團膳央廚截油槽與硬油塊切除", "全槽抽除黃褐凝固油脂與殘渣，高壓沖洗濾籃隔板，避免油塊流進後段涵管凝固堵死。"),
            ("麻豆・佳里低窪排水溝渠與涵管清淤", "排除雨水溝渠泥砂與農作落葉淤積，並承接住宅防火巷暗溝長距離高壓清洗。"),
        ],
        "faqs": [
            ("官田工業區工廠的沉砂池裡面污泥板結很硬，抽得動嗎？", "我們會搭配高壓水力先於池底進行擾動造漿，再透過高揚程深抽管路穩定抽升清除。"),
            ("佳里或麻豆市區餐飲業排水管常冒油水，建議做水刀還是通管條？", "若已找過傳統通管條卻反覆堵塞，代表管壁附著厚重皂化油垢，建議改用高壓水刀 360 度洗淨管壁。"),
            ("施工前可以先把現場狀況描述給你們初步判斷嗎？", "可以，歡迎直接致電 0978-771-779 或填寫本頁預約表單，我們會迅速評估回覆。"),
        ],
    },
    # ------------------------------------------------------------------ 高雄 (6)
    {
        "slug": "kaohsiung-renwu",
        "region": "高雄",
        "admin_area": "高雄市",
        "short_name": "仁武・大社（仁大工業區）",
        "h1_area": "高雄仁武・大社（仁大工業區・澄觀重劃區）",
        "prefill": "高雄市仁武／大社區",
        "zones": ["仁大工業區", "仁武產業園區", "澄觀／八卦寮重劃區", "大社區"],
        "meta_desc": "高雄仁武、大社、仁大工業區與澄觀重劃區：18米深層污泥抽取、工地水泥塊免開挖切除、箱涵涵管清淤、高壓水刀通管與截油槽抽取。電話 0978-771-779。",
        "hero_lead": "專攻仁大工業區與仁武產業園區廠房深槽 18 米抽泥，以及八卦寮／澄觀重劃區大量透天大樓新建案之水泥殘漿堵管切除與筏基抽泥。",
        "cases": [
            ("仁大／仁武工業區 18 米深層廢水池抽泥", "針對石化、金屬加工及製造廠區大型深層沉澱池與集水井，克服一般抽肥車吸程不足難題徹底清除底泥。"),
            ("八卦寮／澄觀新建案水泥漿堵管免開挖切除", "工地泥作或灌漿後水泥流入排水管硬化，以高壓旋轉銑削水刀頭破碎碎塊並回抽，保住新交屋地坪結構。"),
            ("廠區排水涵管、雨水箱涵與密集社區清溝", "排除廠區與住宅周邊排水溝泥砂淤積，減少夏季豪雨淹水與蚊蟲惡臭問題。"),
        ],
        "faqs": [
            ("仁武新建案交屋前才發現排水幹管卡水泥塊，免敲地磚真的能切掉嗎？", "多數管內水泥殘漿結塊在管體尚未壓扁變形前提下，可藉由旋轉水刀切刀噴頭免開挖破碎並沖吸排除，現場勘查後會誠實告知可行性。"),
            ("仁大工業區工廠歲修需要抽除深達 15 米的沉澱池底泥，如何配合？", "可提前來電 0978-771-779 預約排程，並配合廠區職安檢點與開立正式合法稅務憑證核銷。"),
            ("跨縣市到高雄仁武施工需要額外準備水源或電源嗎？", "視現場工況與抽吸水量需求不同，勘查階段會事先向廠務或工地主任確認所有配合事項。"),
        ],
    },
    {
        "slug": "kaohsiung-nanzi",
        "region": "高雄",
        "admin_area": "高雄市",
        "short_name": "楠梓・左營（楠梓科園）",
        "h1_area": "高雄楠梓・左營（楠梓科技園區・巨蛋商圈）",
        "prefill": "高雄市楠梓／左營區",
        "zones": ["楠梓科技園區", "巨蛋／裕誠餐飲商圈", "高鐵左營特區", "高雄大學特區"],
        "meta_desc": "高雄楠梓、左營、楠梓科技園區與巨蛋商圈：科技廠務 18 米深抽污泥、大型餐飲截油槽與硬油塊切除、高壓水刀通管與大樓筏基坑清淤。電話 0978-771-779。",
        "hero_lead": "支援楠梓科技園區廠務深層廢水池清淤與水刀洗管，同時承接巨蛋裕誠商圈大型餐飲截油槽、硬油塊切除及左營／高大特區大樓 B3–B5 筏基抽泥。",
        "cases": [
            ("楠梓科園廠務深槽 18 米抽泥與管線洗淨", "配合科技廠區高標準工安規範，採免入槽遠端抽吸與氣體偵測檢點，清除深層污泥並清洗製程排水管。"),
            ("巨蛋・裕誠商圈餐飲截油槽與硬化油塊切除", "大型餐廳與美食商場油污極重，一次完成截油槽全槽抽洗與幹管皂化硬油塊旋轉水刀切除。"),
            ("高鐵左營・高大特區大樓筏基與水泥堵管", "協助管委會抽取地下多層污水坑底泥，並救援新建案施工期水泥漿流入排水管之死堵問題。"),
        ],
        "faqs": [
            ("左營巨蛋周邊大型餐廳不想敲開廚房磁磚，油塊結得像石頭怎麼清？", "可先評估管徑與清潔口位置，採用高壓水刀搭配旋轉銑削噴頭逐步打碎硬油塊並抽除碎渣，免大面積打石停業。"),
            ("高雄大學特區或左營大樓地下 B4 筏基坑太深，抽水機只抽得到清水怎麼辦？", "一般自吸泵浦超過 8 米吸程會嚴重衰退；我們的深層抽泥系統最大垂直作業深度可達 18 公尺，並會攪拌底泥造漿抽清。"),
            ("科技廠或連鎖餐飲需要定期簽約保養，也能提供正式報帳憑證嗎？", "可以，統一編號 61536769 政府核准立案商號，可依企業核銷程序開立正式合法稅務憑證。"),
        ],
    },
    {
        "slug": "kaohsiung-gangshan",
        "region": "高雄",
        "admin_area": "高雄市",
        "short_name": "岡山・路竹・永安",
        "h1_area": "高雄岡山・路竹・永安（本洲工業區・路科）",
        "prefill": "高雄市岡山／路竹／永安區",
        "zones": ["本洲工業區", "南部科學園區高雄園區（路科）", "永安工業區", "岡山市區"],
        "meta_desc": "高雄岡山、路竹、永安、本洲工業區與路科：重油泥 18 米深層抽吸、製程管線水刀清洗、廠區箱涵涵管清淤、截油槽抽取與水泥塊切除。電話 0978-771-779。",
        "hero_lead": "重度工業聚落專屬支援：針對本洲工業區、路科與永安工業區之金屬扣件、加工廠重油泥 18 米深抽與廠區排水箱涵全面清疏。",
        "cases": [
            ("本洲／永安扣件金屬廠重油泥 18 米深抽", "面對比重高、黏稠度強之金屬加工沉澱池底泥，以高壓造漿攪拌配合高揚程抽吸系統徹底清除。"),
            ("路科與廠房製程油污管線高壓水刀洗淨", "利用 360 度前後向反推噴頭剝離附著於管壁的切削油泥與水垢，恢復既有排水斷面與廢水處理效能。"),
            ("廠外箱涵、過路涵管與岡山市區暗溝清疏", "於汛期前清疏廠區內外大型箱涵與社區防火巷水溝，避免低窪地帶豪雨積水倒灌。"),
        ],
        "faqs": [
            ("本洲工業區加工廠沉砂池累積非常厚重的金屬泥砂，能抽乾淨嗎？", "我們會視泥砂板結程度於池底先進行水力攪拌稀釋造漿，再連續抽升，並於現勘時誠實說明所需工時與配置。"),
            ("路竹科學園區周邊新建廠辦如果管內卡到水泥漿，能派機具來切嗎？", "可以，請提供管徑、堵塞長度估計與現場清潔口照片／說明，我們會安排旋轉水刀切刀機組評估。"),
            ("工業區事業單位配合廢棄物清運申報，你們的立場是什麼？", "嚴格遵守《廢棄物清理法》，抽出之污泥絕不非法棄置，請於報價階段主動揭露廢棄物代碼與屬性以依法銜接合法清運流向。"),
        ],
    },
    {
        "slug": "kaohsiung-daliao",
        "region": "高雄",
        "admin_area": "高雄市",
        "short_name": "大寮・鳳山（大發/和發）",
        "h1_area": "高雄大寮・鳳山（大發工業區・和發園區）",
        "prefill": "高雄市大寮／鳳山區",
        "zones": ["大發工業區", "和發產業園區", "鳳山密集住宅區", "鳳山餐飲商圈"],
        "meta_desc": "高雄大寮、鳳山、大發工業區與和發產業園區：18米深層污泥抽取、箱涵涵管清淤、鳳山防火巷水溝清疏、截油槽抽取與水泥油塊切除。電話 0978-771-779。",
        "hero_lead": "同時涵蓋大發工業區／和發產業園區大型工廠深槽抽泥與箱涵清淤，以及鳳山高密度住宅防火巷窄溝清疏與餐飲街截油槽保養。",
        "cases": [
            ("大發／和發園區廢水池 18 米深抽與箱涵疏濬", "協助製造與加工廠處理深層調節池、沉砂井底泥與廠內排水箱涵泥砂，配合廠務歲修排程進場。"),
            ("鳳山密集住宅區窄小防火巷水溝清淤", "針對車道狹窄難以進入的透天社區防火巷，採外圍停車長距離拉管沖洗與真空抽吸回收，消除惡臭積水。"),
            ("鳳山餐飲街截油槽抽取與油塊水刀切除", "徹底抽除浮油與底層殘渣並高壓清洗濾籃隔板，排除陳年油脂結塊造成之反覆堵塞。"),
        ],
        "faqs": [
            ("鳳山區連棟透天後面的防火巷不到 1.5 米寬，抽泥車進不去怎麼做？", "防火巷水溝清淤屬常見工法，我們會將主機停妥鄰近道路安全處，延伸長距離高壓清洗管與吸泥軟管入巷作業。"),
            ("大發工業區或和發園區的新建廠房水泥塊堵管，支援免開挖切除嗎？", "可以，現勘確認管材完整且未完全實心灌死後，即可採用旋轉銑削水刀頭免開挖破碎排除。"),
            ("報價是否透明？企業與管委會能報帳核銷嗎？", "所有報價皆於勘查確認工況後事先講清楚，並可開立正式合法稅務憑證（統編 61536769）。"),
        ],
    },
    {
        "slug": "kaohsiung-xiaogang",
        "region": "高雄",
        "admin_area": "高雄市",
        "short_name": "小港・前鎮（臨海工業區）",
        "h1_area": "高雄小港・前鎮（臨海工業區・前鎮科園）",
        "prefill": "高雄市小港／前鎮區",
        "zones": ["臨海工業區", "前鎮科技產業園區", "水產食品加工帶", "草衙／五甲商圈"],
        "meta_desc": "高雄小港、前鎮、臨海工業區與前鎮科技產業園區：大型深井 18 米抽污泥、大口徑箱涵清淤、水產食品廠截油槽與高壓水刀通管。電話 0978-771-779。",
        "hero_lead": "支援臨海工業區重工業大型沉砂深井 18 米抽泥與大口徑雨水箱涵清疏，以及前鎮水產食品廠、中央廚房截油槽與油垢硬塊水刀切除。",
        "cases": [
            ("臨海工業區大型沉砂深井 18 米高揚程抽泥", "重型廠區大型深井與沉澱槽底泥量龐大且深度超過常規吸程，配置高揚程深抽機組並落實局限空間檢點。"),
            ("水產食品廠・中央廚房截油槽與油塊清除", "高蛋白與高油脂廢水易皂化凝固成硬塊，一次完成截油槽全槽抽洗與主幹管旋轉水刀切塊清洗。"),
            ("大口徑排水箱涵清淤與住宅防火巷清溝", "配合廠區歲修與汛期防淹水需求，以大流量水刀分段沖推泥砂並於下游人孔同步抽吸回收。"),
        ],
        "faqs": [
            ("臨海工業區工廠需要抽除十多米深的廢水池底泥，會不會影響其他廠區排水？", "不會。施作過程以高揚程抽吸收集廢泥並配合合法清運流向處理，沖洗污水亦同步回收，避免二次污染。"),
            ("前鎮漁港周邊食品加工廠管線內厚厚的硬化油塊，水刀切得掉嗎？", "可以針對硬化皂化油塊使用專用旋轉銑削切刀噴頭破碎並反沖抽除，相較傳統通管條更能恢復完整管徑。"),
            ("如何安排小港或前鎮廠房現場勘查？", "請直接撥打專線 0978-771-779，或填寫本頁預約表單說明預估深度與人孔條件。"),
        ],
    },
    {
        "slug": "kaohsiung-downtown",
        "region": "高雄",
        "admin_area": "高雄市",
        "short_name": "高雄市區（三民/苓雅/鼓山/前金/新興）",
        "h1_area": "高雄市區（三民・苓雅・鼓山・前金・新興）",
        "prefill": "高雄市區（三民／苓雅／鼓山／前金／新興）",
        "zones": ["美術館／農十六豪宅區", "百貨飯店美食商圈", "三民・苓雅密集住宅", "前金／新興商辦"],
        "meta_desc": "高雄市區（三民、苓雅、鼓山、前金、新興）大樓地下筏基坑 18 米抽污泥、百貨飯店截油槽與硬化油塊切除、水刀通管與防火巷清淤。電話 0978-771-779。",
        "hero_lead": "專精高雄核心都會區之商辦豪宅地下 B3–B5 筏基坑 18 米抽泥、百貨飯店美食街截油槽與硬油塊切除，以及密集連棟透天防火巷暗溝清疏。",
        "cases": [
            ("商辦・豪宅地下室 B3–B5 筏基坑 18 米抽泥", "解決高樓深層污水坑、雨水筏基坑抽水機失效或底泥淤積問題，確認淨高與孔徑後配置延伸深抽管路。"),
            ("百貨美食街・飯店截油槽與硬油塊切除", "配合商場打烊後離峰時段作業，抽除高濃度油脂並以水刀旋轉切刀破碎幹管皂化硬塊，免破壞營業裝潢。"),
            ("三民・苓雅老社區防火巷水溝長距離清淤", "針對狹小防火巷內長期沉積之油泥、落葉與污水異味，採外圍接管沖洗並同步抽吸回收。"),
        ],
        "faqs": [
            ("高雄市中心大樓地下室車道限高 2.1 米，抽泥車進不去怎麼辦？", "許多都會大樓皆採主機停於地面道路或車道口，再延伸高強度管路進入地下室深度抽吸，勘查時將確認管長與位置。"),
            ("百貨商場或飯店美食街可以配合夜間打烊後施作嗎？", "請提前致電 0978-771-779 預約溝通工期與現場進出申請，以減少對營業與住戶的干擾。"),
            ("社區管委會辦理年度污水幹管清洗保養，可提供報價與核銷憑證嗎？", "可以。嵹基為政府核准立案商號（統一編號：61536769），可開立正式合法稅務憑證配合管委會審核與報帳。"),
        ],
    },
]


def esc(s):
    return html.escape(s, quote=True)


def render_area_portfolio_and_ba(area):
    """在 18 個地區頁嵌入雲端即時完工實績牆（由阿姨手機 10 秒發布自動餵養）與前後對比滑桿"""
    return f"""
          <div class="live-portfolio-wrap" style="margin-bottom: 36px;">
            <div class="live-portfolio-head">
              <div class="live-portfolio-head__title">
                <h3>{esc(area['short_name'])}與周邊近期完工實拍</h3>
                <span class="live-dot-badge">工地實拍同步</span>
              </div>
              <span id="area-live-portfolio-note" style="font-size:13.5px;color:#475569;">
                由工程車現場完工直接拍照上傳之近期工地實績
              </span>
            </div>

            <div
              class="live-portfolio-grid"
              id="area-live-portfolio"
              data-area-slug="{esc(area['slug'])}"
              data-area-region="{esc(area['region'])}"
              aria-live="polite"
            >
              <article class="live-case-card">
                <div class="ba-slider live-case-card__media">
                  <img class="ba-slider__img ba-slider__img--after" src="../assets/img/ba-pipe-after.jpg" alt="施作後：高壓水刀銑削清洗後管壁乾淨暢通" loading="lazy" />
                  <img class="ba-slider__img ba-slider__img--before" src="../assets/img/ba-pipe-before.jpg" alt="施作前：排水管內堆積凝固水泥漿塊與硬化油塊" loading="lazy" />
                  <span class="ba-slider__label ba-slider__label--before">施作前</span>
                  <span class="ba-slider__label ba-slider__label--after">完工後</span>
                  <div class="ba-slider__divider" aria-hidden="true"></div>
                  <div class="ba-slider__handle" aria-hidden="true">⇄</div>
                  <input class="ba-slider__range" type="range" min="0" max="100" value="48" aria-label="左右拖曳比較管內水泥油塊切除前後" />
                </div>
                <div class="live-case-card__body">
                  <div class="live-case-card__meta">
                    <span class="live-case-card__area">免敲地磚救援</span>
                    <span class="live-case-card__tag">水泥塊／油塊切除</span>
                  </div>
                  <h3 class="live-case-card__title">旋轉銑削水刀破碎管底凝固水泥與皂化硬油</h3>
                  <p class="live-case-card__desc">從清潔口或人孔進管定向粉碎硬塊並同步回抽碎渣，恢復完整管徑。</p>
                </div>
              </article>

              <article class="live-case-card">
                <div class="live-case-card__media">
                  <img class="live-case-card__img" src="../assets/img/service-deep18m.jpg" alt="地下深層沉澱池高揚程深抽作業" loading="lazy" />
                  <span class="live-case-card__corner-badge">18M 高揚程深抽</span>
                </div>
                <div class="live-case-card__body">
                  <div class="live-case-card__meta">
                    <span class="live-case-card__area">突破 8M 吸程限制</span>
                    <span class="live-case-card__tag">專抽 18 米深污泥</span>
                  </div>
                  <h3 class="live-case-card__title">地下筏基坑與工業沉澱深槽水力造漿抽清</h3>
                  <p class="live-case-card__desc">地面遠端延管配合池底水力擾動造漿，徹底抽除高比重壓實底泥。</p>
                </div>
              </article>

              <article class="live-case-card">
                <div class="ba-slider live-case-card__media">
                  <img class="ba-slider__img ba-slider__img--after" src="../assets/img/ba-tank-after.jpg" alt="施作後：截油槽抽洗完畢隔板潔淨" loading="lazy" />
                  <img class="ba-slider__img ba-slider__img--before" src="../assets/img/ba-tank-before.jpg" alt="施作前：截油槽厚重凝固油脂" loading="lazy" />
                  <span class="ba-slider__label ba-slider__label--before">施作前</span>
                  <span class="ba-slider__label ba-slider__label--after">完工後</span>
                  <div class="ba-slider__divider" aria-hidden="true"></div>
                  <div class="ba-slider__handle" aria-hidden="true">⇄</div>
                  <input class="ba-slider__range" type="range" min="0" max="100" value="48" aria-label="左右拖曳比較截油槽抽洗前後" />
                </div>
                <div class="live-case-card__body">
                  <div class="live-case-card__meta">
                    <span class="live-case-card__area">餐飲央廚／廠房</span>
                    <span class="live-case-card__tag">截油槽抽取清洗</span>
                  </div>
                  <h3 class="live-case-card__title">全槽抽除浮油底泥＋隔板濾籃與後管水刀洗淨</h3>
                  <p class="live-case-card__desc">依環保規範配合合法清運流向，並可開立正式稅務憑證（統編 61536769）。</p>
                </div>
              </article>
            </div>
          </div>"""


def render_shared_header():
    return """    <header class="site-header">
      <div class="container site-header__inner">
        <a class="brand" href="../index.html" aria-label="嵹基環保清潔工程首頁">
          <img class="brand__mark" src="../assets/img/favicon.svg" alt="" width="40" height="40" />
          <span class="brand__text">
            <span class="brand__name">嵹基環保清潔工程</span>
            <span class="brand__sub mono">政府立案商號 · 統一編號 61536769</span>
          </span>
        </a>

        <nav class="main-nav" aria-label="主導覽選單">
          <a href="../index.html#work">真實實績與對比</a>
          <a href="../index.html#services">6 大工程工法</a>
          <a href="index.html">嘉南高 18 區</a>
          <a href="#faq">本區問答</a>
          <a href="#contact">傳圖影報修</a>
        </nav>

        <div class="header-cta-group">
          <a class="btn btn--outline-navy btn--sm mono" href="tel:0978771779">0978-771-779</a>
          <a class="btn btn--line btn--sm" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 詢價</a>
          <a class="btn btn--primary btn--sm" href="#contact">傳圖報修</a>
          <button
            class="menu-toggle"
            type="button"
            aria-expanded="false"
            aria-controls="mobile-drawer"
            id="menu-toggle-btn"
          >
            選單
          </button>
        </div>
      </div>

      <nav class="mobile-drawer" id="mobile-drawer" aria-label="行動版導覽">
        <ul class="mobile-drawer__list">
          <li><a href="../index.html">返回官方首頁</a></li>
          <li><a href="../index.html#services">6 大核心工法與標準流程</a></li>
          <li><a href="index.html">嘉南高 18 區服務總覽</a></li>
          <li><a href="#faq">本區常見工程問答</a></li>
          <li><a href="#contact">傳現場照片／短片極速報修</a></li>
        </ul>
        <div class="mobile-drawer__cta">
          <a class="btn btn--primary mono" href="tel:0978771779">直撥 0978-771-779</a>
          <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 傳照詢價</a>
        </div>
      </nav>
    </header>"""


def render_shared_footer():
    return """    <footer class="site-footer">
      <div class="container">
        <div class="footer-grid">
          <div class="footer-col">
            <p class="footer-brand">嵹基環保清潔工程</p>
            <p>
              統一編號：<span class="mono">61536769</span><br />
              登記機關：嘉義縣政府（核准設立）<br />
              服務地區：嘉義・台南・高雄<br />
              專線電話：<a class="mono" href="tel:0978771779">0978-771-779</a><br />
              LINE 官方帳號：<a class="mono" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">@155hormp（點擊加好友）</a>
            </p>
          </div>

          <div class="footer-col">
            <h4>核心工程項目</h4>
            <ul>
              <li><a href="../index.html#services">箱涵・涵管・溝渠清淤</a></li>
              <li><a href="../index.html#services">防火巷水溝清疏</a></li>
              <li><a href="../index.html#services">污水管線清洗・水刀通管</a></li>
              <li><a href="../index.html#services">截油槽抽取與清洗</a></li>
              <li><a href="../index.html#services">專抽 18 米深層污泥</a></li>
              <li><a href="../index.html#services">管內水泥・硬化油塊切除</a></li>
            </ul>
          </div>

          <div class="footer-col">
            <h4>嘉南高服務地區</h4>
            <ul>
              <li><a href="index.html">服務地區總覽（18 區）</a></li>
              <li><a href="chiayi-city.html">嘉義市・民雄・太保</a></li>
              <li><a href="tainan-yongkang.html">台南永康・南科・安南</a></li>
              <li><a href="tainan-downtown.html">台南市區・仁德・新營</a></li>
              <li><a href="kaohsiung-renwu.html">高雄仁武・楠梓・岡山</a></li>
              <li><a href="kaohsiung-downtown.html">高雄大寮・小港・市區</a></li>
            </ul>
          </div>

          <div class="footer-col">
            <h4>法遵與企業資料</h4>
            <ul>
              <li><a href="../privacy.html">隱私權保護政策（個資法第8條）</a></li>
              <li><a href="../terms.html">網站使用條款與工程合規聲明</a></li>
              <li><a href="../index.html#company-info">商工登記資料查驗</a></li>
              <li><a href="javascript:window.print()">列印本頁規格簡介（A4）</a></li>
            </ul>
          </div>
        </div>

        <div class="footer-bottom">
          <span>© 2026 嵹基環保清潔工程 版權所有｜統一編號 61536769</span>
          <span>依《公平交易法》、《個人資料保護法》、《職業安全衛生法》及《廢棄物清理法》合規揭露</span>
        </div>
      </div>
    </footer>

    <div class="floating-cta" aria-label="快速聯絡懸浮列">
      <a class="floating-cta__item floating-cta__item--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer" aria-label="加 LINE 官方帳號傳照詢價">
        <span class="floating-cta__label">加 LINE 傳照詢價</span>
        <span class="floating-cta__circle" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="currentColor">
            <path d="M19.365 9.863c.349 0 .63.285.63.631 0 .345-.281.63-.63.63H17.61v1.125h1.755c.349 0 .63.283.63.63 0 .344-.281.629-.63.629h-2.386c-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63h2.386c.346 0 .627.285.627.63 0 .349-.281.63-.63.63H17.61v1.125h1.755zm-3.855 3.016c0 .27-.174.51-.432.596-.064.021-.133.031-.199.031-.211 0-.391-.09-.51-.25l-2.443-3.317v2.94c0 .344-.279.629-.631.629-.346 0-.626-.285-.626-.629V8.108c0-.27.173-.51.43-.595.06-.023.136-.033.194-.033.195 0 .375.104.495.254l2.462 3.33V8.108c0-.345.282-.63.63-.63.345 0 .63.285.63.63v4.771zm-5.741 0c0 .344-.282.629-.631.629-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63.346 0 .628.285.628.63v4.771zm-2.466.629H4.917c-.345 0-.63-.285-.63-.629V8.108c0-.345.285-.63.63-.63.348 0 .63.285.63.63v4.141h1.756c.348 0 .629.283.629.63 0 .344-.282.629-.629.629M24 10.314C24 4.943 18.615.572 12 .572S0 4.943 0 10.314c0 4.811 4.27 8.842 10.035 9.608.391.082.923.258 1.058.59.12.301.079.766.038 1.08l-.164 1.02c-.045.301-.24 1.186 1.049.645 1.291-.539 6.916-4.078 9.436-6.975C23.176 14.393 24 12.458 24 10.314" />
          </svg>
        </span>
      </a>
      <a class="floating-cta__item" href="tel:0978771779" aria-label="立即來電 0978-771-779">
        <span class="floating-cta__label mono">直撥 0978-771-779</span>
        <span class="floating-cta__circle" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
          </svg>
        </span>
      </a>
      <a class="floating-cta__item floating-cta__item--navy" href="#contact" aria-label="傳圖影線上報修">
        <span class="floating-cta__label">傳圖影極速報修</span>
        <span class="floating-cta__circle" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z" />
            <circle cx="12" cy="13" r="4" />
          </svg>
        </span>
      </a>
    </div>

    <div class="mobile-sticky-bar" aria-label="手機快速聯絡列">
      <a href="tel:0978771779">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
        </svg>
        <span>撥電話</span>
      </a>
      <a class="mobile-sticky-bar__line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">
        <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
          <path d="M19.365 9.863c.349 0 .63.285.63.631 0 .345-.281.63-.63.63H17.61v1.125h1.755c.349 0 .63.283.63.63 0 .344-.281.629-.63.629h-2.386c-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63h2.386c.346 0 .627.285.627.63 0 .349-.281.63-.63.63H17.61v1.125h1.755zm-3.855 3.016c0 .27-.174.51-.432.596-.064.021-.133.031-.199.031-.211 0-.391-.09-.51-.25l-2.443-3.317v2.94c0 .344-.279.629-.631.629-.346 0-.626-.285-.626-.629V8.108c0-.27.173-.51.43-.595.06-.023.136-.033.194-.033.195 0 .375.104.495.254l2.462 3.33V8.108c0-.345.282-.63.63-.63.345 0 .63.285.63.63v4.771zm-5.741 0c0 .344-.282.629-.631.629-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63.346 0 .628.285.628.63v4.771zm-2.466.629H4.917c-.345 0-.63-.285-.63-.629V8.108c0-.345.285-.63.63-.63.348 0 .63.285.63.63v4.141h1.756c.348 0 .629.283.629.63 0 .344-.282.629-.629.629M24 10.314C24 4.943 18.615.572 12 .572S0 4.943 0 10.314c0 4.811 4.27 8.842 10.035 9.608.391.082.923.258 1.058.59.12.301.079.766.038 1.08l-.164 1.02c-.045.301-.24 1.186 1.049.645 1.291-.539 6.916-4.078 9.436-6.975C23.176 14.393 24 12.458 24 10.314" />
        </svg>
        <span>加 LINE</span>
      </a>
      <a href="#contact">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z" />
          <circle cx="12" cy="13" r="4" />
        </svg>
        <span>傳圖報修</span>
      </a>
    </div>

    <aside class="notice-banner" id="notice-banner" hidden aria-label="隱私與本機儲存告知">
      <div>
        本網站不植入跨站廣告追蹤 Cookie，報修圖影採用加密權限儲存保護客戶隱私；詳見
        <a href="../privacy.html">隱私權保護政策</a>。
      </div>
      <div class="notice-banner__actions">
        <a href="../terms.html">使用條款與合規聲明</a>
        <button type="button" class="btn btn--outline-light btn--sm" id="notice-dismiss-btn">
          我知道了
        </button>
      </div>
    </aside>

    <script src="../assets/js/site-config.js" defer></script>
    <script src="../assets/js/photo-markup.js" defer></script>
    <script src="../assets/js/main.js" defer></script>"""


def build_area_page(area):
    canonical = f"{BASE_URL}/areas/{area['slug']}.html"
    title = f"{area['h1_area']}水刀通管・18米深抽污泥・水泥油塊切除・箱涵水溝清淤｜嵹基環保清潔工程"

    ld_breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首頁", "item": f"{BASE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "嘉南高服務地區", "item": f"{BASE_URL}/areas/"},
            {"@type": "ListItem", "position": 3, "name": area["short_name"], "item": canonical},
        ],
    }

    ld_business = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "name": f"嵹基環保清潔工程（{area['short_name']}服務區）",
        "url": canonical,
        "image": f"{BASE_URL}/assets/img/og-cover.png",
        "taxID": "61536769",
        "telephone": "+886-978-771-779",
        "sameAs": ["https://lin.ee/78j4KvY"],
        "description": area["meta_desc"],
        "areaServed": [
            {"@type": "AdministrativeArea", "name": area["admin_area"]},
            *[{"@type": "Place", "name": z} for z in area["zones"]],
        ],
    }

    ld_faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in area["faqs"]
        ],
    }

    zones_html = "\n".join(
        f'              <span class="area-zone-tag">{esc(z)}</span>' for z in area["zones"]
    )
    cases_html = "\n".join(
        f"""            <article class="area-case-card">
              <span class="area-case-card__num">LOCAL CASE 0{i}</span>
              <h3>{esc(t)}</h3>
              <p>{esc(d)}</p>
            </article>"""
        for i, (t, d) in enumerate(area["cases"], 1)
    )
    faqs_html = "\n".join(
        f"""            <details class="faq-item"{' open' if i == 1 else ''}>
              <summary>Q{i}. {esc(q)}</summary>
              <div class="faq-item__body"><p>{esc(a)}</p></div>
            </details>"""
        for i, (q, a) in enumerate(area["faqs"], 1)
    )

    same_region = [a for a in AREAS if a["region"] == area["region"] and a["slug"] != area["slug"]]
    other_regions = [a for a in AREAS if a["region"] != area["region"]][:6]
    neighbor_chips = "\n".join(
        f'                  <a class="area-chip" href="{a["slug"]}.html">{esc(a["short_name"])}</a>'
        for a in same_region
    )
    other_chips = "\n".join(
        f'                  <a class="area-chip" href="{a["slug"]}.html">{esc(a["short_name"])}</a>'
        for a in other_regions
    )

    page = f"""<!doctype html>
<html lang="zh-Hant-TW">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(area['meta_desc'])}" />
    <meta name="theme-color" content="#0066B8" />
    <meta name="format-detection" content="telephone=no" />
    <link rel="canonical" href="{canonical}" />

    <meta property="og:type" content="website" />
    <meta property="og:locale" content="zh_TW" />
    <meta property="og:site_name" content="嵹基環保清潔工程" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(area['meta_desc'])}" />
    <meta property="og:image" content="{BASE_URL}/assets/img/og-cover.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />

    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{esc(title)}" />
    <meta name="twitter:description" content="{esc(area['meta_desc'])}" />
    <meta name="twitter:image" content="{BASE_URL}/assets/img/og-cover.png" />

    <link rel="icon" type="image/svg+xml" href="../assets/img/favicon.svg" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Noto+Sans+TC:wght@400;500;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/css/styles.css" />

    <script type="application/ld+json">{json.dumps(ld_breadcrumb, ensure_ascii=False)}</script>
    <script type="application/ld+json">{json.dumps(ld_business, ensure_ascii=False)}</script>
    <script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>
  </head>

  <body data-root-prefix="../">
    <a class="skip-link" href="#main-content">跳至主要內容</a>

{render_shared_header()}

    <main id="main-content">
      <section class="area-hero">
        <div class="container">
          <nav class="breadcrumb-nav" aria-label="麵包屑導覽">
            <a href="../index.html">首頁</a>
            <span aria-hidden="true">/</span>
            <a href="index.html">嘉南高服務地區</a>
            <span aria-hidden="true">/</span>
            <span>{esc(area['short_name'])}</span>
          </nav>

          <span class="hero__pill">政府核准立案商號 · 統一編號 61536769 · {esc(area['region'])}地區派工</span>
          <h1>{esc(area['h1_area'])}<br /><span style="color:#38bdf8;">水刀通管・18米深抽污泥・水泥油塊切除</span></h1>
          <p class="area-hero__lead">{esc(area['hero_lead'])}</p>

          <div class="area-zone-tags" aria-label="本頁重點支援範圍">
{zones_html}
          </div>

          <div class="hero__actions" style="margin-bottom: 0;">
            <a class="btn btn--primary" href="#contact">傳現場圖影・極速報修</a>
            <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 傳照詢價</a>
            <a class="btn btn--outline-light mono" href="tel:0978771779">直撥專線 0978-771-779</a>
          </div>
        </div>
      </section>

      <!-- 該區三大常見現場型態 ＋ 雲端真實完工實績 -->
      <section class="section section--gray">
        <div class="container">
          <div class="section-heading">
            <span class="section-kicker">Local Field Scenarios</span>
            <h2>{esc(area['short_name'])}常見現場施作型態</h2>
            <p>依本區產業聚落、管路配置與建築型態量身規劃機組，不做無效硬通或盲目開挖。</p>
          </div>
          <div class="area-case-grid" style="margin-bottom: 44px;">
{cases_html}
          </div>

{render_area_portfolio_and_ba(area)}
        </div>
      </section>

      <!-- 該區專屬常見問答 -->
      <section class="section section--ice section--stacked" id="faq">
        <div class="container">
          <div class="section-heading">
            <span class="section-kicker">Local Technical FAQ</span>
            <h2>{esc(area['short_name'])}常見工程問答</h2>
          </div>
          <div class="faq-list">
{faqs_html}
          </div>
        </div>
      </section>

      <!-- 鄰近地區內部連結 -->
      <section class="section section--white section--stacked section--stacked-2">
        <div class="container">
          <div class="area-hub-grid" style="grid-template-columns: repeat(2, minmax(0, 1fr));">
            <div class="area-hub-card">
              <h3>{esc(area['region'])}地區鄰近服務範圍 <span>NEARBY</span></h3>
              <div class="area-chip-list">
{neighbor_chips}
              </div>
            </div>
            <div class="area-hub-card">
              <h3>嘉南高其他重點工業區 <span>ALL AREAS</span></h3>
              <div class="area-chip-list">
{other_chips}
                  <a class="area-chip" href="index.html">查看全部 18 區 →</a>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 本區專屬極速雙媒體報修表單（預填該行政區） -->
      <section class="section section--navy section--stacked section--stacked-3" id="contact">
        <div class="container">
          <div class="section-heading">
            <span class="section-kicker">Fast Dispatch &amp; Quote</span>
            <h2>{esc(area['short_name'])} 傳現場圖影・極速報修</h2>
            <p>填電話與勾選工項即可建檔派工；附上「紅圈標註照片」或「5～10 秒排水短片」可加速師傅精準報價。</p>
          </div>

          <div class="contact-grid">
            <div class="form-card">
              <div class="form-card__top">
                <h3>線上極速報修單</h3>
                <span class="form-speed-badge">雲端直通師傅手機・零漏單</span>
              </div>
              <p class="form-card__intro">
                施作地區已預填「<strong>{esc(area['prefill'])}</strong>」（可自行修改），急件搶修請直撥 <a class="mono" href="tel:0978771779"><strong>0978-771-779</strong></a>。
              </p>

              <form id="quote-form" data-area-slug="{esc(area['slug'])}" novalidate>
                <div style="display:none;" aria-hidden="true">
                  <label for="form-honey">請勿填寫此欄位</label>
                  <input type="text" id="form-honey" name="_honey" tabindex="-1" autocomplete="off" />
                </div>
                <div class="form-grid">
                  <div class="form-field">
                    <label class="form-field__label" for="contact-phone">聯絡電話／手機 <span class="req-mark">*</span></label>
                    <input class="form-control mono" id="contact-phone" name="contactPhone" type="tel" inputmode="tel" autocomplete="tel" placeholder="例：0912-345-678" required />
                  </div>
                  <div class="form-field">
                    <label class="form-field__label" for="location">施作縣市與鄉鎮區 <span class="req-mark">*</span></label>
                    <input class="form-control" id="location" name="location" type="text" value="{esc(area['prefill'])}" data-prefill="{esc(area['prefill'])}" required />
                  </div>
                  <div class="form-field form-field--full">
                    <span class="form-field__label">需求工項（點選膠囊，可複選）<span class="req-mark">*</span></span>
                    <div class="service-check-group" id="service-check-group">
                      <label class="check-pill"><input type="checkbox" name="serviceItems" value="箱涵／涵管清淤" /><span>箱涵／涵管清淤</span></label>
                      <label class="check-pill"><input type="checkbox" name="serviceItems" value="防火巷水溝／溝渠清淤" /><span>防火巷水溝／溝渠清淤</span></label>
                      <label class="check-pill"><input type="checkbox" name="serviceItems" value="污水管線清洗／水刀通管" /><span>污水管線清洗／水刀通管</span></label>
                      <label class="check-pill"><input type="checkbox" name="serviceItems" value="截油槽抽取清洗" /><span>截油槽抽取清洗</span></label>
                      <label class="check-pill"><input type="checkbox" name="serviceItems" value="專抽 18 米深污泥" /><span>專抽 18 米深污泥</span></label>
                      <label class="check-pill"><input type="checkbox" name="serviceItems" value="水泥塊／油塊切除" /><span>水泥塊／油塊切除</span></label>
                      <label class="check-pill"><input type="checkbox" name="serviceItems" value="其他專案" /><span>其他專案</span></label>
                    </div>
                  </div>
                  <div class="form-field form-field--full">
                    <span class="form-field__label">現場照片畫圈標註 ＆ 5～10 秒排水／反水短片（選填）</span>
                    <div class="media-upload-grid">
                      <div class="photo-upload" id="photo-dropzone">
                        <input class="photo-upload__input" type="file" id="site-photos" name="sitePhotos" accept="image/*" multiple aria-describedby="photo-upload-hint" />
                        <svg class="media-upload-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
                          <path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z" />
                          <circle cx="12" cy="13" r="4" />
                        </svg>
                        <span class="photo-upload__title">拍／選現場照片（可手指畫紅圈）</span>
                        <span class="photo-upload__hint" id="photo-upload-hint">最多 3 張；點縮圖即可畫紅圈／箭頭標示堵點</span>
                      </div>
                      <div class="video-upload">
                        <input class="video-upload__input" type="file" id="site-video" name="siteVideo" accept="video/mp4,video/quicktime,video/webm,video/*" aria-describedby="video-upload-hint" />
                        <svg class="media-upload-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
                          <polygon points="23 7 16 12 23 17 23 7" />
                          <rect x="1" y="5" width="15" height="14" rx="2" ry="2" />
                        </svg>
                        <span class="photo-upload__title">拍／傳 5～10 秒排水或反水短片</span>
                        <span class="photo-upload__hint" id="video-upload-hint">手機直接錄下冒泡／倒灌畫面（上限 25 MB）</span>
                      </div>
                    </div>
                    <p class="photo-upload__status" id="photo-upload-status" hidden></p>
                    <div class="photo-preview-grid" id="photo-preview-list" hidden aria-live="polite"></div>
                    <p class="photo-upload__status" id="video-upload-status" hidden></p>
                    <div class="video-preview-box" id="video-preview-box" hidden aria-live="polite"></div>
                  </div>
                  <div class="form-field form-field--full">
                    <label class="form-field__label" for="pipe-size-ref">目測管徑或深槽規模（選填）</label>
                    <select class="form-control" id="pipe-size-ref" name="pipeSizeRef">
                      <option value="">不確定（交由師傅看照片／短片判讀）</option>
                      <option value="約寶特瓶粗（2–3 吋支管）">約寶特瓶粗（2–3 吋支管）</option>
                      <option value="約碗公大（4–6 吋幹管）">約碗公／便當盒大（4–6 吋主幹管）</option>
                      <option value="大型箱涵／過路涵管">大型雨水箱涵／過路涵管／明暗水溝</option>
                      <option value="地下深槽／人孔（8–18 米）">地下深槽／筏基坑／沉澱池（8～18 米深）</option>
                    </select>
                  </div>
                  <div class="form-field form-field--full">
                    <details class="form-optional-drawer">
                      <summary>＋ 填寫聯絡人稱謂、公司報帳統編或詳細現場描述（選填）</summary>
                      <div class="form-optional-drawer__body">
                        <div class="form-field">
                          <label class="form-field__label" for="contact-name">聯絡人稱謂／公司單位</label>
                          <input class="form-control" id="contact-name" name="contactName" type="text" placeholder="例：陳主任／○○公司" />
                        </div>
                        <div class="form-field">
                          <label class="form-field__label" for="company-tax-id">公司報帳統一編號（8 碼）</label>
                          <input class="form-control mono" id="company-tax-id" name="companyTaxId" type="text" inputmode="numeric" maxlength="8" placeholder="需開立報帳憑證請填寫" />
                        </div>
                        <div class="form-field">
                          <label class="form-field__label" for="site-type">施作場域類型</label>
                          <select class="form-control" id="site-type" name="siteType">
                            <option value="">未指定</option>
                            <option value="營造工地／土木排水">營造工地／土木排水</option>
                            <option value="工業廠房／廠務設施">工業廠房／廠務設施</option>
                            <option value="餐飲業／中央廚房／食品廠">餐飲業／中央廚房／食品廠</option>
                            <option value="社區大樓／管委會／商辦">社區大樓／管委會／商辦</option>
                            <option value="住家透天／巷弄水溝">住家透天／巷弄水溝</option>
                            <option value="機關學校／公共設施">機關學校／公共設施</option>
                          </select>
                        </div>
                        <div class="form-field">
                          <label class="form-field__label" for="contact-email">電子信箱（需信件報價選填）</label>
                          <input class="form-control" id="contact-email" name="contactEmail" type="email" placeholder="name@company.com" />
                        </div>
                        <div class="form-field form-field--full">
                          <label class="form-field__label" for="site-notes">現場狀況補充說明</label>
                          <textarea class="form-control" id="site-notes" name="siteNotes" placeholder="例：深槽深度、管徑、巷道寬度或停靠距離"></textarea>
                        </div>
                      </div>
                    </details>
                  </div>
                  <div class="form-field form-field--full">
                    <div class="form-consent">
                      <input type="checkbox" id="privacy-consent" name="privacyConsent" required />
                      <label for="privacy-consent">
                        我已閱讀並同意 <a href="../privacy.html" target="_blank" rel="noopener noreferrer">《隱私權保護政策暨個人資料蒐集告知聲明》</a>，同意嵹基環保清潔工程於現勘評估與派工聯繫目的內處理所填資料與現場圖影。
                      </label>
                    </div>
                  </div>
                  <div class="form-field form-field--full" id="form-error-box" hidden>
                    <p class="form-error" id="form-error-msg" role="alert"></p>
                  </div>
                  <div class="form-field form-field--full">
                    <button type="submit" class="btn btn--primary form-submit-btn" id="quote-submit-btn">立即送出報修／預約現勘</button>
                  </div>
                </div>
              </form>

              <div class="form-result" id="form-result" hidden aria-live="polite">
                <h4 id="form-result-title">報修／現勘單已建檔成功！</h4>
                <p class="form-result__desc" id="form-result-desc"></p>
              </div>
            </div>

            <div class="contact-left">
              <div class="phone-spotlight">
                <span class="phone-spotlight__kicker">{esc(area['short_name'])} 專人評估</span>
                <a class="phone-spotlight__num" href="tel:0978771779">0978-771-779</a>
                <p>即時通話初判深度、管徑與停靠條件，迅速安排勘查報價。</p>
              </div>

              <div class="line-spotlight">
                <div class="line-spotlight__head">
                  <span class="line-spotlight__badge">LINE 官方帳號即時對話</span>
                  <span class="line-spotlight__id mono">ID：@155hormp</span>
                </div>
                <h3>習慣用 LINE 傳現場照片或影片？</h3>
                <p>一鍵加入嵹基官方 LINE，直接傳送本區現場堵塞照片或冒水短片快速估價。</p>
                <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer" style="width:100%;">加 LINE 好友傳圖詢價</a>
              </div>

              <div class="reg-card">
                <div class="reg-card__head">
                  <h3>政府立案商工登記公開資料</h3>
                  <span class="reg-card__badge">核准設立</span>
                </div>
                <table class="reg-table">
                  <tbody>
                    <tr><th scope="row">商業名稱</th><td><strong>嵹基環保清潔工程</strong></td></tr>
                    <tr>
                      <th scope="row">統一編號</th>
                      <td>
                        <div class="copy-inline">
                          <strong class="mono" id="tax-id-text">61536769</strong>
                          <button type="button" class="copy-btn" data-copy-target="tax-id-text">複製統編</button>
                        </div>
                      </td>
                    </tr>
                    <tr><th scope="row">登記機關</th><td>嘉義縣政府（核准設立）</td></tr>
                    <tr><th scope="row">服務地區</th><td>嘉義・台南・高雄（全區現勘評估）</td></tr>
                    <tr><th scope="row">報帳憑證</th><td>可配合企業、管委會與機關核銷開立正式合法稅務憑證。</td></tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

{render_shared_footer()}
  </body>
</html>
"""
    return page


def build_index_hub():
    canonical = f"{BASE_URL}/areas/"
    title = "嘉義・台南・高雄 服務地區總覽｜水刀通管・18米深抽污泥・水泥油塊切除｜嵹基環保清潔工程"
    desc = "嵹基環保清潔工程服務嘉義、台南、高雄 18 大行政區與核心工業園區：箱涵涵管疏濬、防火巷水溝清淤、污水管線清洗、截油槽抽取、18米深污泥抽吸與水泥油塊切除。"

    groups = []
    for region, code in [("嘉義", "CHIAYI · 5 AREAS"), ("台南", "TAINAN · 7 AREAS"), ("高雄", "KAOHSIUNG · 6 AREAS")]:
        items = [a for a in AREAS if a["region"] == region]
        cards = "\n".join(
            f"""              <article class="area-case-card">
                <span class="area-case-card__num">{esc(a['region'])}地區</span>
                <h3><a href="{a['slug']}.html" style="text-decoration:none;color:inherit;">{esc(a['short_name'])}</a></h3>
                <p style="margin-bottom:12px;">{esc(a['hero_lead'])}</p>
                <a class="btn btn--outline-navy btn--sm" href="{a['slug']}.html">查看本區說明與預約 →</a>
              </article>"""
            for a in items
        )
        groups.append(
            f"""          <div style="margin-bottom: 44px;">
            <div class="section-heading section-heading--left" style="margin-bottom: 20px;">
              <span class="section-kicker">{code}</span>
              <h2 style="font-size: 28px;">{region}地區服務專區</h2>
            </div>
            <div class="area-case-grid">
{cards}
            </div>
          </div>"""
        )

    ld_breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首頁", "item": f"{BASE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "嘉南高服務地區總覽", "item": canonical},
        ],
    }

    return f"""<!doctype html>
<html lang="zh-Hant-TW">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(desc)}" />
    <meta name="theme-color" content="#0066B8" />
    <link rel="canonical" href="{canonical}" />
    <meta property="og:type" content="website" />
    <meta property="og:locale" content="zh_TW" />
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(desc)}" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:image" content="{BASE_URL}/assets/img/og-cover.png" />
    <link rel="icon" type="image/svg+xml" href="../assets/img/favicon.svg" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Noto+Sans+TC:wght@400;500;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/css/styles.css" />
    <script type="application/ld+json">{json.dumps(ld_breadcrumb, ensure_ascii=False)}</script>
  </head>
  <body data-root-prefix="../">
    <a class="skip-link" href="#main-content">跳至服務地區列表</a>
{render_shared_header().replace('href="#faq"', 'href="../index.html#faq"').replace('href="#contact"', 'href="../index.html#contact"')}
    <main id="main-content">
      <section class="area-hero">
        <div class="container">
          <nav class="breadcrumb-nav" aria-label="麵包屑導覽">
            <a href="../index.html">首頁</a>
            <span aria-hidden="true">/</span>
            <span>嘉南高服務地區總覽</span>
          </nav>
          <span class="hero__pill">嘉義・台南・高雄 18 大區域＆重點工業園區</span>
          <h1>嵹基環保清潔工程 <span style="color:#38bdf8;">嘉南高服務地區總覽</span></h1>
          <p class="area-hero__lead">{esc(desc)}</p>
          <div class="hero__actions" style="margin-bottom: 0;">
            <a class="btn btn--primary" href="../index.html#contact">傳現場圖影・極速報修</a>
            <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 傳照詢價</a>
            <a class="btn btn--outline-light mono" href="tel:0978771779">直撥專線 0978-771-779</a>
          </div>
        </div>
      </section>

      <section class="section section--gray">
        <div class="container">
{chr(10).join(groups)}
        </div>
      </section>
    </main>
{render_shared_footer().replace('href="#contact"', 'href="../index.html#contact"')}
  </body>
</html>
"""


def build_sitemap():
    urls = [
        (f"{BASE_URL}/", "1.0", "weekly"),
        (f"{BASE_URL}/areas/", "0.9", "monthly"),
    ]
    for a in AREAS:
        urls.append((f"{BASE_URL}/areas/{a['slug']}.html", "0.8", "monthly"))
    urls.extend([
        (f"{BASE_URL}/privacy.html", "0.3", "yearly"),
        (f"{BASE_URL}/terms.html", "0.3", "yearly"),
    ])

    entries = "\n".join(
        f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>"""
        for loc, prio, freq in urls
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}
</urlset>
"""


def main():
    for area in AREAS:
        out_path = os.path.join(AREAS_DIR, f"{area['slug']}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(build_area_page(area))

    with open(os.path.join(AREAS_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_index_hub())

    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(build_sitemap())

    print(f"Generated {len(AREAS)} area pages + areas/index.html + sitemap.xml ({len(AREAS)+4} URLs).")


if __name__ == "__main__":
    main()

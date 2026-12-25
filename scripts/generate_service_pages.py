#!/usr/bin/env python3
"""
生成嵹基環保清潔工程：12 大「車種 × 工項 × 現場俗稱」高密度 SEO 著陸專頁 (services/*.html) 與全詞庫總覽頁 services/index.html
每一頁針對台灣工地、廠務、餐廳、管委會與一般民眾常用口語搜尋詞建立獨立 <title>、<h1>、Service Schema (alternateName 同義詞陣列) 與 24 縣市交叉內鏈。
"""

import html
import json
import os

ROOT = "/Users/lijingyan/Desktop/阿姨"
BASE_URL = "https://www.xn--ruqq1ruueomay97dpzbl8pr7k.com"
SERVICES_DIR = os.path.join(ROOT, "services")
os.makedirs(SERVICES_DIR, exist_ok=True)
TODAY = "2026-12-24"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


AREA_LINKS = [
    ("taipei-newtaipei", "台北・新北"),
    ("taoyuan-industrial", "桃園各工業區"),
    ("hsinchu-miaoli", "新竹・苗栗"),
    ("taichung-industrial", "台中市・台中工業區"),
    ("changhua-nantou-yunlin", "彰化・南投・雲林"),
    ("chiayi-city", "嘉義市東區・西區"),
    ("chiayi-minxiong", "嘉義民雄・頭橋"),
    ("chiayi-taibao", "嘉義太保・嘉太・馬稠後"),
    ("chiayi-shuishang", "嘉義水上・南靖"),
    ("chiayi-puzi", "嘉義朴子・大埔美"),
    ("tainan-yongkang", "台南永康・永康科工"),
    ("tainan-nanke", "台南南科・善化新市"),
    ("tainan-annan", "台南安南・九份子"),
    ("tainan-downtown", "台南市區"),
    ("tainan-rende", "台南仁德・歸仁"),
    ("tainan-xinying", "台南新營・柳營"),
    ("tainan-guantian", "台南官田・麻豆佳里"),
    ("kaohsiung-renwu", "高雄仁武・大社"),
    ("kaohsiung-nanzi", "高雄楠梓・左營"),
    ("kaohsiung-gangshan", "高雄岡山・路竹本洲"),
    ("kaohsiung-daliao", "高雄大寮・鳳山大發"),
    ("kaohsiung-xiaogang", "高雄小港・前鎮臨海"),
    ("kaohsiung-downtown", "高雄市區"),
    ("pingtung-east", "屏東・宜花東專案"),
]

SERVICES = [
    {
        "slug": "hydro-jet-truck",
        "code": "VEHICLE & SERVICE 01",
        "name": "高壓水刀車通管・超高壓洗管車",
        "h1": "高壓水刀車・水刀通管車・污水管線 360° 超高壓洗管",
        "title": "高壓水刀車・水刀通管車・超高壓洗管車服務（全台出車）｜嵹基環保清潔工程",
        "meta_desc": "嵹基環保清潔工程自有重裝高壓水刀車（水刀通管車、超高壓洗管車、高壓沖洗車），360度水柱剝離排水管硬化油垢、水垢、尿垢與水泥結塊，解決傳統通管條通完又塞問題。全台服務統編 61536769，主師傅專線 0978-771-779。",
        "img": "../assets/img/hero-banner.jpg",
        "after_img": "",
        "synonyms": [
            "水刀車", "高壓水刀車", "水刀通管車", "超高壓水刀車", "高壓洗管車", "高壓沖洗車", "通管車",
            "水刀通管", "水刀洗水管", "高壓水柱通管", "水柱洗管", "高壓水機通管", "水刀疏通", "水刀除垢",
            "高壓通管", "高壓清洗排水管", "旋轉水刀通管", "重型水刀車出勤", "排水幹管水刀清洗", "地下室吊管水刀洗管"
        ],
        "summary": "當排水管、污水幹管或工廠製程管線因長年油脂皂化、水垢結晶、泥砂淤積或水泥殘漿導致縮徑死堵時，傳統電動彈簧通管條僅能刺穿小孔且極易短期復發。嵹基出動車載式大流量高壓水刀車，利用前後向 360 度高速反推水束與旋轉銑削噴頭，將管壁整層硬垢徹底剝離並同步回收碎渣，真正還原新管通水斷面。",
        "points": [
            ("車載重裝大流量高壓水刀機組", "非一般小型家用洗車機改裝；具備穩定高壓與大水量推進力，可長距離深入 4 吋、6 吋、8 吋至大型主幹管徹底沖削。"),
            ("依管材耐壓精準調校不傷管", "針對 PVC 塑膠管、鑄鐵管、不鏽鋼管與 RCP 水泥管分別配置對應噴嘴角度與工作水壓，安全除垢不傷老舊管壁。"),
            ("50 米以上長距離延伸水帶", "巷弄狹窄或地下室限高 2.1 米內皆可將高壓水刀車停於外圍道路，拉設耐高壓水帶直達室內清潔口或地下人孔作業。"),
        ],
        "faqs": [
            ("叫一台高壓水刀車來通管，跟一般水電師傅帶手提通管機差在哪？", "手提電動彈簧機靠鋼索在油泥中間戳洞，管壁四周硬油塊完全沒掉；車載高壓水刀車則是以 360 度高壓水束將整圈管壁油垢、皂垢與沉砂剝離沖出，通完維持暢通的時間遠勝傳統通管。"),
            ("高壓水刀車可以進地下室或窄巷嗎？", "若地下室限高或窄巷車子進不去，水刀車可停在一樓路邊安全處，延伸 50 公尺以上高壓水刀管進入施工，威力不減。"),
        ],
    },
    {
        "slug": "ditch-cleaning-truck",
        "code": "VEHICLE & SERVICE 02",
        "name": "清水溝・清溝車・暗溝沖洗・溝渠清淤",
        "h1": "清水溝・沖吸兩用清溝車・暗溝沖洗與明暗溝渠清淤",
        "title": "清水溝・清溝車・暗溝沖洗・溝渠清淤・排水溝清理（全台出車）｜嵹基環保清潔工程",
        "meta_desc": "專業清水溝、暗溝沖洗、沖吸兩用清溝車（吸泥清溝車、水溝車）出勤服務！承攬明溝暗溝清淤、封蓋暗溝高壓沖洗、溝渠疏濬、地下室車道截水溝與廠區排水溝清理、同步真空吸泥回收。統編 61536769 全台服務 0978-771-779。",
        "img": "../assets/img/ba-culvert-before.jpg",
        "after_img": "../assets/img/ba-culvert-after.jpg",
        "synonyms": [
            "清水溝", "暗溝沖洗", "清溝車", "水溝沖洗", "洗水溝", "通水溝", "沖吸清溝車", "沖吸兩用清溝車",
            "吸泥清溝車", "水溝車", "溝渠清淤", "溝渠清理", "清溝渠", "水溝清淤", "水溝疏通", "明溝清淤",
            "暗溝清淤", "暗溝疏通", "封蓋暗溝沖洗", "車道截水溝清淤", "盲溝疏通", "人孔陰井清淤", "道路側溝沖洗"
        ],
        "summary": "無論是工業廠區外圍側溝、社區連棟透天排水暗溝、餐飲商圈後巷水溝或農工排水溝渠，長年累積的落葉腐植黑泥、餐飲廢油塊與營建砂石會造成豪雨積水倒灌與嚴重惡臭蚊蟲。嵹基採用「高壓水刀反推沖散＋大吸力真空吸泥管同步抽回車上」之沖吸清溝工法，暗溝死角也能徹底洗淨見底。",
        "points": [
            ("高壓沖刷溝壁＋真空吸泥同步完成", "不像人工挖溝只清得到開口處，反推水刀可深入封蓋暗溝數十公尺將硬泥打散拖回，並由真空吸泥管直接吸上車，不留臭水。"),
            ("嚴防二次污染符合環保規範", "沖洗下來的油泥與黑砂全程於下游人孔或集水口真空抽吸回收，絕不直接沖入外部公共下水道造成堵塞或環保罰單。"),
            ("完工放水實測與水溝蓋復歸", "清疏完畢現場放水確認流向順暢無倒坡積水，並將掀開之水泥溝蓋、鍍鋅格柵蓋整齊復位及沖淨路面。"),
        ],
        "faqs": [
            ("清溝車清暗溝時，被水泥封住沒有水溝蓋的段落也清得到嗎？", "可以！只要前後端有落水口、集水井或活動溝蓋開口，高壓水刀推進管就能穿入長距離封閉暗溝內部，把深處淤泥與硬油塊往回拖出抽走。"),
            ("工廠或社區管委會請清溝車做年度溝渠清淤，可以開統編報帳嗎？", "可以，嵹基環保清潔工程（統一編號 61536769）為政府核准立案商號，可開立正式合法稅務憑證並提供 A4 規格書供簽呈報帳。"),
        ],
    },
    {
        "slug": "grease-oil-tank-cleaning",
        "code": "TANK & SERVICE 03",
        "name": "油槽清理・抽油槽・洗油槽・截油槽抽取",
        "h1": "油槽清理・抽油槽・洗油槽・餐飲工廠截油槽全槽抽取清洗",
        "title": "油槽清理・抽油槽・洗油槽・餐廳截油槽抽取高壓清洗｜嵹基環保清潔工程",
        "meta_desc": "餐廳廚房、中央廚房、百貨美食街與食品加工廠專業「油槽清理、抽油槽、洗油槽、截油槽抽取清洗」。全槽真空抽除硬化浮油與底泥、高壓水刀洗淨隔板濾籃與後端排水管油塊。統編 61536769 全台服務 0978-771-779。",
        "img": "../assets/img/ba-tank-before.jpg",
        "after_img": "../assets/img/ba-tank-after.jpg",
        "synonyms": [
            "油槽", "油槽清理", "清油槽", "抽油槽", "洗油槽", "油槽清洗", "油槽抽取", "餐廳油槽",
            "廚房油槽", "截油槽", "截油槽清理", "截油槽抽取", "截油槽清洗", "抽截油槽", "洗截油槽",
            "油脂截留槽", "油水分離槽清洗", "隔油池清理", "地下油槽抽油泥", "中央廚房抽油槽", "食品廠廢油槽清淤"
        ],
        "summary": "餐飲業、團膳中央廚房、飯店美食街與食品廠常說的「油槽（正式名稱：截油槽／油水分離槽／油脂截留池）」，若只撈表面浮油而未抽除槽底厚重澱粉骨渣黑泥，油脂會直接越過隔板衝進後端排水管皂化結成硬塊。嵹基一次包辦「大吸力真空抽油槽見底＋高壓水槍洗油槽隔板濾網＋水刀車疏通後端排油幹管」。",
        "points": [
            ("全槽抽乾見底（浮油層＋乳化層＋槽底重渣）", "強力真空抽泥系統將硬如石膏的表層皂化油餅與槽底發臭食物殘渣一次抽清，非一般人工僅撈表面。"),
            ("隔板、攔渣籃與進出水 T 管高壓洗淨", "用高壓水束徹底刷洗不鏽鋼／RC 油槽內壁、導流隔板與出水管彎頭，恢復正常油水分離功能。"),
            ("密封回收合法清運＋離峰時段配合", "抽除之廢油脂與油泥全程密封上車，嚴禁傾倒店外水溝；可配合餐廳打烊後或工廠休假日進場，並設定定期保養提醒。"),
        ],
        "faqs": [
            ("為什麼別家來抽完油槽沒多久，廚房地板排水孔還是冒水？", "因為只抽油槽沒通後面的管子！油槽出口往外排的那段橫管通常已卡滿皂化硬油塊；我們現場可同步搭配高壓水刀車把油槽後端幹管 360 度洗通，一次斷根。"),
            ("地下室美食街共用大型油槽車子下不去也能抽油槽、洗油槽嗎？", "可以，主機可停於一樓車道口或卸貨區，拉設 50 米以上長距離耐壓抽吸軟管與高壓水帶至地下室油槽作業。"),
        ],
    },
    {
        "slug": "sludge-pumping-truck-18m",
        "code": "VEHICLE & SERVICE 04",
        "name": "18米深抽泥車・吸泥車・深井筏基抽污泥",
        "h1": "18米高揚程抽泥車（吸泥車）・深井筏基坑與廢水池抽污泥",
        "title": "抽泥車・吸泥車・專抽18米深污泥・地下筏基坑與廢水池清淤｜嵹基環保清潔工程",
        "meta_desc": "突破傳統抽肥車 8 米吸程極限！嵹基配備 18 米高揚程抽泥車（吸泥車、抽污泥車、污泥抽吸機組）搭配池底高壓水力造漿，專抽大樓 B3~B6 筏基坑、工地連續壁泥漿池、工廠 10~18 米深廢水沉澱池與厭氧槽重泥。電話 0978-771-779。",
        "img": "../assets/img/service-deep18m.jpg",
        "after_img": "",
        "synonyms": [
            "抽泥車", "吸泥車", "抽污泥車", "抽汙泥車", "污泥車", "汙泥車", "高揚程抽泥車", "深層抽泥",
            "專抽18米深污泥", "18米抽汙泥", "抽污泥", "抽汙泥", "污泥清淤", "汙泥清淤", "廢水池抽污泥",
            "沉澱池抽泥", "沉砂池抽泥", "調節池清淤", "厭氧池抽污泥", "地下室筏基坑抽泥", "連續壁泥漿池抽除", "深井抽泥"
        ],
        "summary": "受限於 1 標準大氣壓物理極限，一般傳統真空抽水肥車或抽泥車在垂直落差超過 6～8 公尺後吸力便大幅衰退，只能吸走池面清水而留下一整層壓實重泥。嵹基採用「池底高壓水力擾動造漿＋高揚程複合深抽系統」，垂直抽吸深度直達 GL -18.0 公尺，將板結硬泥打散混漿後徹底抽升清底。",
        "points": [
            ("垂直 18 公尺高揚程深抽能力", "專治商辦豪宅 B3～B6 地下室深層筏基污水坑、營造深開挖泥漿坑與大型工廠深井式沉澱槽。"),
            ("池底水力破拱造漿不留硬泥餅", "針對長年沉積如黏土般的高比重壓實底泥、金屬切削油泥與皂土漿，邊造漿邊抽吸，恢復池體完整有效容積。"),
            ("標準局限空間通風與四用氣體檢點", "嚴格遵循職安法規，開蓋強制送風並監測 O₂、H₂S、CO、LEL，優先採地面遠端延管免入槽作業。"),
        ],
        "faqs": [
            ("之前叫過別台抽水肥車來抽地下室深坑，結果只抽掉水、底泥都沒動，你們抽得起來嗎？", "這正是我們的主力專長！一般真空車超過 8 米物理上就吸不動高比重底泥；我們用池底高壓水力造漿搭配 18 米高揚程深抽機組，專門處理別人吸不上來的深槽重泥。"),
            ("預約 18 米抽泥車前要先確認哪些現場資料？", "請告知：1. 預估垂直深度、2. 人孔開口尺寸、3. 停車處至人孔拉管距離與車道限高、4. 現場有無自來水源，傳張現場照片即可快速估價。"),
        ],
    },
    {
        "slug": "cement-pipe-milling",
        "code": "SPECIALTY MILLING 05",
        "name": "水泥堵管切除・灌漿塞管免敲磚",
        "h1": "水泥堵管免敲地磚切除・工地灌漿水泥塞管高壓旋轉水刀銑削",
        "title": "水泥堵管切除・排水管水泥塞死免敲磚・高壓水刀切水泥｜嵹基環保清潔工程",
        "meta_desc": "工地灌漿水泥流進排水管凝固堵死、裝潢泥作砂漿磁磚黏著劑塞管怎麼辦？嵹基採用高壓水刀車搭配專用旋轉銑削切刀噴頭伸入管內定向粉碎水泥塊並真空回抽，免打石敲地磚、不傷防水層！全台救援 0978-771-779。",
        "img": "../assets/img/ba-pipe-before.jpg",
        "after_img": "../assets/img/ba-pipe-after.jpg",
        "synonyms": [
            "水泥堵管", "水泥塞管", "排水管水泥堵塞", "水管流進水泥", "灌漿水泥堵死", "水泥塊切除", "水刀切水泥",
            "免敲磚通水泥", "免開挖切水泥", "泥作砂漿塞水管", "磁磚黏著劑塞管", "混凝土堵管", "工地交屋水管水泥塞住",
            "旋轉銑削水刀", "管內水泥結塊清除", "地排灌漿死堵", "陽台排水管水泥塞死", "新成屋水管水泥堵塞"
        ],
        "summary": "新建大樓灌漿、透天泥作粉光或室內翻修貼磚時，水泥漿與益膠泥誤入排水管硬化後堅硬如石；若用傳統彈簧通管條硬鑽極易扭斷卡死在彎頭，若直接打石敲開磁磚又會破壞防水層並延誤交屋驗收。嵹基主師傅以高壓水刀車搭配專用旋轉銑削切刀頭由清潔口進管定向擊碎水泥塊，同步真空抽除碎砂。",
        "points": [
            ("免敲毀磁磚、免重做浴室防水層、免切樓板", "直接從既有清潔口、存水彎拆卸口或下游集水人孔進刀銑削，守住營造廠與統包商的交屋工期與裝潢成本。"),
            ("旋轉水力銑削＋反沖真空回抽碎礫", "將管底凝固水泥層逐段擊碎剝離，並藉反推水流帶回開口即時吸除，防止碎水泥滑入下游彎頭二次卡死。"),
            ("誠實可行性評估不硬沖傷管", "依 PVC／鑄鐵管徑調壓；若現勘確認管體已遭壓扁錯位或數公尺整管 100% 實心封死，亦會精準定位死點協助將局部換管範圍縮至最小。"),
        ],
        "faqs": [
            ("已經請水電用電動彈簧條通了半天通不過，還能用水刀切水泥嗎？", "可以，只要彈簧條沒有斷在管子裡面卡死，且管內還有些微滲水或導引空間，高壓旋轉銑削水刀成功免敲磚打通的機率非常高！"),
            ("可否先傳現場照片或倒水短片幫工地初判？", "非常歡迎！請直接用官網報修單拍管口照片（可用手指畫紅圈標註）並錄一段 5～10 秒倒水反應短片，主師傅立刻幫您判斷。"),
        ],
    },
    {
        "slug": "hard-grease-pipe-cutting",
        "code": "SPECIALTY MILLING 06",
        "name": "硬化油塊切除・餐廳廚房排水反水根治",
        "h1": "硬化油塊高壓水刀切除・餐廳廚房陳年皂化油垢死堵搶通",
        "title": "硬化油塊切除・廚房水管油垢死堵・高壓水刀洗油塊｜嵹基環保清潔工程",
        "meta_desc": "餐廳廚房、便當店、火鍋店與大樓共用廚房幹管「皂化硬化油塊」反覆塞死冒水？傳統通管條通完兩週又塞！嵹基出動高壓水刀車搭配旋轉切刀 360 度切碎剝離硬油塊，徹底還原管徑。全台服務 0978-771-779。",
        "img": "../assets/img/ba-pipe-before.jpg",
        "after_img": "../assets/img/ba-pipe-after.jpg",
        "synonyms": [
            "油塊切除", "硬化油塊", "皂化油塊", "硬油垢堵塞", "廚房水管油塊塞死", "餐廳排水管反水",
            "水刀切油塊", "水刀洗油垢", "通完水管又塞", "廚房地排冒水", "大樓廚房共用立管油垢", "美食街排水管死堵",
            "陳年油垢清洗", "油脂皂化結石", "餐飲幹管高壓水刀除油", "火鍋店排水管塞住", "中央廚房水管硬化油泥"
        ],
        "summary": "高溫食用油與強鹼洗碗精在排水管內混合後會產生化學皂化反應，逐年累月硬化成有如白黃色石塊般的「皂化硬油塊」。傳統通管鋼索只能在油塊中刺出小縫，幾天後油脂再次合攏立刻在營業尖峰大淹水。嵹基高壓旋轉水刀可將硬油塊徹底切碎並 360 度刷淨管壁，真正根治反覆淹水。",
        "points": [
            ("360° 管壁全面剝離而非只戳小洞", "前後向高壓水束配合旋轉切油噴頭將整圈附著皂垢削落沖出，讓 4 吋／6 吋幹管恢復原本滿管排水量。"),
            ("可連同截油槽（油槽）一次抽乾洗淨", "前段抽油槽見底＋後段水刀車洗管一次到位，阻斷油脂繼續溢流入公管的源頭。"),
            ("配合餐飲打烊離峰時段進場", "可預約下午空班或夜間打烊後施工，不影響餐廳正常營業出餐。"),
        ],
        "faqs": [
            ("二樓以上住戶一洗碗，一樓或地下室就從地排冒油水出來，這是哪裡塞住？", "這是典型的大樓「一樓轉折彎頭至地下室水平橫吊管」被長年皂化油塊縮徑堵死；從清潔口伸入高壓水刀車洗管即可徹底解除反水。"),
            ("洗出來的大量碎油塊會流去哪裡？", "我們會於下游集水井或截油槽人孔同步以真空吸泥管抽吸回收，避免碎油塊卡在更下游的市政暗管。"),
        ],
    },
    {
        "slug": "industrial-drum-tank-cleaning",
        "code": "INDUSTRIAL TANK 07",
        "name": "工業桶槽清洗・FRP與不鏽鋼污泥槽抽洗",
        "h1": "工業污泥桶槽抽泥與高壓清洗・FRP桶槽／不鏽鋼貯槽免入槽清淤",
        "title": "桶槽清洗・FRP污泥桶槽抽取・工廠廢水貯槽高壓洗槽｜嵹基環保清潔工程",
        "meta_desc": "工廠廢水處理場大型 FRP 桶槽、不鏽鋼污泥貯槽、混凝沉澱桶、中和反應槽與冷卻水塔底泥抽取與高壓水刀洗槽。落實局限空間強制通風與四用氣體檢點，優先採槽外遠端免入槽抽洗。統編 61536769 全台歲修 0978-771-779。",
        "img": "../assets/img/ba-drumtank-before.jpg",
        "after_img": "../assets/img/ba-drumtank-after.jpg",
        "synonyms": [
            "桶槽清洗", "洗桶槽", "抽桶槽", "桶槽污泥抽取", "工業桶槽清淤", "FRP桶槽清洗", "不鏽鋼桶槽清洗",
            "污泥貯槽抽泥", "污泥濃縮槽清淤", "廢水桶槽清理", "混凝沉澱桶清洗", "中和槽清淤", "化學反應槽底泥抽除",
            "儲槽清洗", "局限空間桶槽免入槽清洗", "工廠廢水桶架橋結塊清疏", "大型立式桶槽抽底泥"
        ],
        "summary": "製造業、化工電鍍、食品生技與科技廠廢水處理區之立式／臥式 FRP 桶槽與不鏽鋼污泥槽，常因底泥壓實架橋或結晶結垢導致抽泥泵空轉與有效容積喪失。嵹基嚴格執行開孔強制通風與四用氣體偵測（O₂、H₂S、CO、LEL），採用槽外遠端高壓水刀破拱造漿與大吸力真空抽泥，免派人冒險入槽即可徹底洗淨桶壁與錐底。",
        "points": [
            ("免入槽遠端機械化洗槽，降低廠方工安風險", "無須派員鑽入狹窄缺氧桶槽鏟泥，由頂部或側邊人孔伸入高壓水刀與吸泥管即可安全清底。"),
            ("錐底結塊破拱＋感測器護管除垢", "一併沖淨桶壁結晶、隔板死角與液位計／pH 電極周邊附著污泥，恢復廢水場自動控制準確度。"),
            ("提供正式 A4 職安規格書與報帳憑證", "官網可直接下載廠商資格暨職安規格書 PDF 附於廠務請購簽呈，完工開立正式合法稅務憑證（統編 61536769）。"),
        ],
        "faqs": [
            ("立式桶槽高達 5～8 公尺且只有上方人孔，沒有側邊人孔也能抽乾嗎？", "可以，嵹基高揚程深抽系統可達 18 公尺，從桶頂人孔下放延伸吸泥管與水刀造漿管即可將桶底重泥全數抽淨。"),
            ("可否配合工廠連假或週末停機歲修指定日期進場？", "可以，全台各大工業區廠房皆可提前預約週末或國定連假停機檔期準時進場。"),
        ],
    },
    {
        "slug": "box-culvert-pipe-dredging",
        "code": "CIVIL DREDGING 08",
        "name": "箱涵清淤・過路涵管疏濬・雨水下水道清疏",
        "h1": "雨水箱涵清淤・過路涵管疏濬・RCP水泥涵管高壓水刀反推清疏",
        "title": "箱涵清淤・涵管疏濬・過路涵管清理・雨水下水道清淤｜嵹基環保清潔工程",
        "meta_desc": "營造工程竣工驗收箱涵清疏、工業園區廠房過路涵管與 RCP 水泥管汛期防淹清淤。大流量反推高壓水刀車破除板結硬砂、碎石與樹根，下游集水人孔同步真空抽泥回收防二次污染。統編 61536769 專線 0978-771-779。",
        "img": "../assets/img/service-culvert.jpg",
        "after_img": "",
        "synonyms": [
            "箱涵清淤", "箱涵疏濬", "清箱涵", "雨水箱涵清理", "排水箱涵疏通", "涵管清淤", "涵管疏濬",
            "過路涵管清理", "水泥涵管清淤", "RCP管清淤", "下水道清淤", "雨水下水道疏通", "集水井清淤",
            "人孔清淤", "涵洞清淤", "園區排水涵管防淹歲修", "工地聯外箱涵驗收清疏"
        ],
        "summary": "大口徑雨水箱涵與過路水泥涵管內部常沉積厚重板結硬砂、營建碎石與穿透接縫的榕樹氣根，人員進入具高度局限空間缺氧與溺水風險。嵹基以大流量反推高壓水刀噴頭自動牽引深入數十公尺涵管內部，將板結砂層分段鬆動拖回集水人孔，並由真空抽泥車同步抽吸上車。",
        "points": [
            ("免派員爬入狹小涵管，遠端水刀推進 50M+", "利用後向高動能水束反推力自動深入長距離過路涵管，分段回拉清出底層硬砂礫石。"),
            ("下游人孔同步真空抽泥，絕不沖入公管", "泥水於集水井端即時真空抽吸上車，避免泥砂流向下游市政管網造成二次淤塞或退件。"),
            ("提供清疏前後對比實拍供竣工驗收歸檔", "配合營造廠工務所與廠務查驗需求，留存開蓋前後與大量放水通水實況紀錄。"),
        ],
        "faqs": [
            ("過路涵管已經塞了超過一半高度的硬沙跟小石頭，水刀沖得動嗎？", "車載大流量反推高壓水刀專門針對板結砂層設計，採分段漸進回拉方式將砂石拖回人孔抽除，恢復涵管排洪斷面。"),
            ("工地使照驗收急件可以快速排程進場嗎？", "請直撥主師傅專線 0978-771-779 或加 LINE (@155hormp) 傳人孔與涵管口徑照片，我們將優先協調最快出車檔期。"),
        ],
    },
    {
        "slug": "narrow-alley-drain-cleaning",
        "code": "LONG-HOSE DITCH 09",
        "name": "防火巷水溝清淤・窄巷暗溝50米拉管清疏",
        "h1": "防火巷水溝清淤・1.5米窄巷暗溝長距離拉管高壓沖洗與吸泥",
        "title": "防火巷水溝清理・窄巷清溝・後巷暗溝發臭積水清淤｜嵹基環保清潔工程",
        "meta_desc": "連棟透天後方防火巷太窄清溝車開不進去？嵹基將高壓水刀車與吸泥清溝車停於外圍大馬路，人工延伸 50～80 公尺高壓水帶與真空吸泥管深入窄巷，徹底抽除暗溝黑泥與刷洗油垢惡臭。專線 0978-771-779。",
        "img": "../assets/img/ba-culvert-before.jpg",
        "after_img": "../assets/img/ba-culvert-after.jpg",
        "synonyms": [
            "防火巷水溝清淤", "防火巷清水溝", "後巷水溝發臭", "窄巷清溝", "巷弄暗溝清理", "透天後門水溝堵塞",
            "清溝車進不去怎麼辦", "長距離拉管清溝", "連棟社區暗溝倒灌", "後巷油泥惡臭蚊蟲清理", "水泥蓋暗溝疏通",
            "老舊社區水溝清淤", "餐廳後巷排水溝油塊清理", "里長社區聯合清溝"
        ],
        "summary": "老舊透天住宅與餐飲街後方的防火巷常窄於 1.5 公尺，甚至裝滿鐵窗與冷氣室外機，一般工程車看到巷口就拒接。嵹基主師傅將主機停靠於巷口外圍安全道路，人工佈設 50 公尺以上高壓水刀管與真空吸泥軟管直入巷底，只要「人走得進去」就能把明溝與封蓋暗溝洗到見底無臭味。",
        "points": [
            ("外圍停車＋50～80 米長距離延管入巷", "克服窄巷、中庭階梯與車高限制，無須拆鐵皮或搬動巷口雜物即可拉管進場。"),
            ("暗溝死角反推沖刷＋黑水同步吸走不沾地", "真空管直接把臭泥吸回外圍槽車，不會把黑泥挖出來堆在您家後門滴水發臭。"),
            ("支援整排住戶合請或管委會報帳", "整條防火巷上下游一次貫通最省錢徹底，可開立正式稅務憑證（統編 61536769）方便住戶與管委會分攤核銷。"),
        ],
        "faqs": [
            ("我們整排透天後面暗溝已經十幾年沒清、臭氣沖天還會淹進廚房，一次清得乾淨嗎？", "可以！我們會從下游出口往上游分段用高壓水刀把陳年黑泥與皂化油塊打散吸走，最後放水確認整排順暢流進外圍大水溝。"),
            ("怎麼讓師傅知道要帶幾米長的管子？", "填寫官網報修單時，在「停車處離施作點」勾選 15～50 米或 50 米以上，並拍一張巷口照片即可！"),
        ],
    },
    {
        "slug": "sewage-main-pipe-cleaning",
        "code": "BUILDING & FACTORY PIPE 10",
        "name": "污水管線清洗・大樓地下室吊管年度保養",
        "h1": "大樓公用污水管線清洗・地下室橫吊管與廠區廢水幹管高壓水刀保養",
        "title": "污水管線清洗・大樓地下室吊管清洗・社區公用排水幹管水刀保養｜嵹基環保清潔工程",
        "meta_desc": "社區大樓地下室污水橫吊管、雨廢水主幹管年度高壓水刀清洗保養，以及二樓三樓低樓層馬桶地排反水冒氣泡根治。依鑄鐵管、PVC厚管安全調壓 360 度除垢，配合管委會與廠務開立正式報帳憑證（統編 61536769）。電話 0978-771-779。",
        "img": "../assets/img/hero-banner.jpg",
        "after_img": "",
        "synonyms": [
            "污水管線清洗", "污水幹管疏通", "大樓地下室吊管清洗", "社區公用排水管保養", "大樓二樓反水",
            "一樓地排冒氣泡咕嚕聲", "社區年度洗水管幹管", "地下室鑄鐵管水刀除垢", "肥皂垢油脂幹管縮徑",
            "雨水立管樹葉淤塞疏通", "工廠製程廢水管清洗", "化學結晶管線水刀除垢", "物業管委會洗吊管發包"
        ],
        "summary": "集合住宅大樓與商辦的所有樓層廚房油水、浴室毛髮皂垢匯流至「二樓轉折彎頭與地下室天花板水平橫吊管」時流速驟減，最容易沉積硬化皂垢造成低樓層住戶地排反水冒咕嚕聲。嵹基提供社區管委會與廠務年度預防性高壓水刀洗管，從各清潔口分段 360 度洗淨吊管內壁。",
        "points": [
            ("預防低樓層住戶反水淹家俱賠償糾紛", "定期於歲末或汛期前將地下室公用橫吊管內壁油脂皂垢洗淨，避免突發全棟死堵倒灌進二樓住戶室內。"),
            ("限高 2.1m 地下室免下重車，地面長距延管直達B1～B4", "高壓水刀車停於一樓安全區，拉設專用耐高壓水帶至地下室各區吊管清潔口施作，安靜俐落不佔車道。"),
            ("管委會簽呈規格書與正式稅務憑證齊備", "免費提供單頁 A4 廠商資格規格書 PDF 供總幹事提交委員會議審核，完工開立正式報帳憑證。"),
        ],
        "faqs": [
            ("老社區地下室吊管是二、三十年的鑄鐵管或老 PVC 管，水刀洗管會不會洗破？", "主師傅親自操作並依老舊鑄鐵管／PVC 管狀況調降為安全洗管水壓與扇形柔和除垢角度，清除軟硬油垢而不傷管體與吊架接頭。"),
            ("大樓洗完公用污水吊管後，可以設定每年自動提醒總幹事嗎？", "可以，我們系統支援年度／半年度定保提醒，時間快到時可主動通知貴社區評估排程。"),
        ],
    },
    {
        "slug": "factory-annual-maintenance",
        "code": "B2B INDUSTRIAL 11",
        "name": "工廠歲修清淤・工業區廢水場桶槽箱涵定保",
        "h1": "工廠歲修清淤專案・廢水處理池18米深抽・污泥桶槽與廠區箱涵聯合定保",
        "title": "工廠歲修清淤・廢水池抽污泥・工業區桶槽與雨水箱涵定期保養｜嵹基環保清潔工程",
        "meta_desc": "專為全台各大工業園區、科學園區製造廠與食品化工廠打造之「廠務歲修清淤專案」：一次整合 18 米深廢水調節池沉澱池抽泥、FRP／不鏽鋼污泥桶槽免入槽洗槽、廠內製程管線水刀除垢與外圍雨水箱涵防淹清疏。統編 61536769 專線 0978-771-779。",
        "img": "../assets/img/ba-drumtank-before.jpg",
        "after_img": "../assets/img/ba-drumtank-after.jpg",
        "synonyms": [
            "工廠歲修清淤", "廠務廢水池清理", "工業區清溝抽污泥", "廢水處理場清淤", "調節池沉澱池歲修抽泥",
            "食品廠歲修洗油槽", "化工廠金屬廠污泥槽清洗", "科技廠雨水箱涵防淹保養", "局限空間四用氣體檢點廠商",
            "工廠定期清淤合約", "事業廢水池底泥高揚程抽除", "廠房排水溝渠年度清疏"
        ],
        "summary": "工廠停機歲修時間分秒必爭，若分別發包清溝行、抽水肥行與通管行往往介面混亂且缺乏局限空間工安觀念。嵹基由主師傅攜 18 米高揚程深抽、高壓旋轉水刀車與沖吸清溝全套重裝進場，一次完成廢水深槽抽泥、FRP／不鏽鋼桶槽洗槽、製程結晶管除垢與廠區雨水箱涵清疏。",
        "points": [
            ("嚴格遵守廠區工安與局限空間作業規範", "配合廠方承攬商進場規範、斷電掛牌（LOTO）、強制送風換氣與 O₂/H₂S/CO/LEL 四用氣體連續偵測，優先免入槽遠端施作。"),
            ("單一主師傅重裝整合，不外包臨時工", "從現勘評估、報價到進場施作皆由同一位主師傅親自負責，溝通零落差、施工品質穩定。"),
            ("支援週末連假停機檔期與正式請購核銷", "全台工業區（新北五股土城、桃園龜山中壢觀音、竹科湖口、台中精科、彰濱南崗斗六、嘉太民雄、南科永康、仁大本洲臨海、屏南）皆可預約。"),
        ],
        "faqs": [
            ("廠務請購需要先送審廠商統編、營業項目與職安 SOP，怎麼索取？", "請直接於本官網點擊下載單頁 A4《廠商資格暨工程職安規格書》PDF（含統編 61536769、核准營業項目與局限空間檢點規範），可直接夾入內部簽呈。"),
            ("廠區很大、水池離馬路有 60 公尺遠也能抽洗嗎？", "可以，我們備有長距離高耐壓抽泥軟管與高壓水刀延伸管組，現勘或傳照時告知概略米數即可一次帶足。"),
        ],
    },
    {
        "slug": "construction-handover-dredging",
        "code": "B2B CONSTRUCTION 12",
        "name": "營造工地竣工驗收清淤・新建案水泥切管救援",
        "h1": "營造工地竣工使照驗收清淤・聯外箱涵涵管清疏・新建案水泥堵管免敲磚搶救",
        "title": "營造工地驗收清淤・竣工箱涵清溝・新建案水管水泥堵死免敲磚切除｜嵹基環保清潔工程",
        "meta_desc": "營造廠工地主任與水電統包必存救兵！專辦新建大樓與廠辦「使照竣工查驗前聯外雨水箱涵過路涵管清淤」、「B3~B6 深層筏基坑與連續壁泥漿池 18 米深抽」，以及「交屋試水發現排水管被水泥灌漿堵死免敲地磚旋轉水刀切除」。專線 0978-771-779。",
        "img": "../assets/img/service-culvert.jpg",
        "after_img": "",
        "synonyms": [
            "營造工地驗收清溝", "使照查驗箱涵清淤", "竣工排水溝清疏", "工地聯外涵管清淤", "新建案試水不通",
            "交屋驗收水管水泥塞死", "工地筏基坑18米抽泥", "連續壁皂土泥漿抽除", "工地沉砂滯洪池清淤",
            "水電統包水泥堵管搶救", "免打石免敲磁磚通水泥", "營造廠配合疏濬工程行"
        ],
        "summary": "新建工程在申請使用執照與交屋試水階段最怕兩件事：一是基地外圍公共雨水箱涵／過路涵管卡滿施工泥砂過不了浚工查驗；二是室內貼完磁磚做好防水才發現某支排水立管或橫管被灌漿水泥塞死。嵹基專為全台營造廠工務所與水電統包提供機動重裝攻堅，守住驗收與交屋期限。",
        "points": [
            ("交屋試水水泥塞管「免敲磚旋轉水刀搶救」", "不打穿樓板、不敲除新貼磁磚與防水層，由清潔口伸入高壓旋轉銑削水刀粉碎管內水泥殘漿並真空回抽。"),
            ("聯外雨水箱涵、過路涵管清疏＋前後拍照備查", "大流量反推水刀車沖散施工板結砂石並於下游人孔同步真空抽走，提供清疏前後與放水照片供工務所附卷查驗。"),
            ("B3～B6 深開挖筏基坑與沉砂池 18 米高揚程抽泥", "突破一般抽水車吸程限制，徹底抽清地下深坑淤積皂土與營建泥漿，可開立正式稅務憑證（統編 61536769）。"),
        ],
        "faqs": [
            ("工地下禮拜就要使照排水查驗或交屋複驗，可以急件支援嗎？", "急件請直接撥打主師傅電話 0978-771-779 或加 LINE (@155hormp) 傳現場管口／箱涵照片，我們會全力調度最快空檔支援搶通！"),
            ("營造廠請款需要正式統編憑證與施作前後照片，有配合嗎？", "完全配合！現場皆可留存施作前後實拍照片，並開立政府立案正式稅務憑證（統一編號：61536769）。"),
        ],
    },
    {
        "slug": "water-sewage-tank-cleaning",
        "code": "WATER & SEWAGE TANK 13",
        "name": "儲（污）水槽清洗・水池清淤・蓄水池清淤",
        "h1": "儲水槽清洗・污水槽（汙水槽）清洗・各類水池清淤與底泥抽除",
        "title": "儲水槽清洗・污水槽清洗・汙水槽清洗・水池清淤・蓄水池滯洪池清淤｜嵹基環保清潔工程",
        "meta_desc": "專業承攬工廠、大樓、工地與園區之「儲（污）水槽清洗、儲水槽清洗、污水槽（汙水槽）清洗、廢水槽清淤」以及「水池清淤、消防蓄水池、滯洪池、沉砂池、中水雨水回收池、冷卻水塔水池底泥抽吸高壓清洗」。統編 61536769 全台出車 0978-771-779。",
        "img": "../assets/img/ba-drumtank-before.jpg",
        "after_img": "../assets/img/ba-drumtank-after.jpg",
        "synonyms": [
            "儲水槽清洗", "污水槽清洗", "汙水槽清洗", "儲污水槽清洗", "廢水槽清洗", "廢汙水槽清淤", "水池清淤",
            "水池清洗", "蓄水池清淤", "消防蓄水池清淤", "地下儲水槽清淤", "雨水回收池清淤", "中水回收池清洗",
            "滯洪池清淤", "沉砂池清淤", "沉澱池清淤", "冷卻水塔水池清淤", "景觀池生態池清淤", "灌溉蓄水池抽泥", "原水槽清淤"
        ],
        "summary": "無論是工廠製程儲水槽、地下污（汙）水收集槽、廢水調節槽，或是園區滯洪池、消防蓄水池、雨水回收池、冷卻水池與景觀水池，長期積存的泥砂、藻類生物膜與濃稠底泥若僅靠小沉水馬達根本抽不乾淨。嵹基出動高揚程強力抽泥車（吸泥車）搭配高壓水刀車，一次完成全池底泥真空抽清與槽壁池底高壓沖洗。",
        "points": [
            ("儲水槽／污（汙）水槽免入槽優先抽洗", "開蓋標準實施強制送風換氣與 O₂/H₂S/CO/LEL 四用氣體檢點，以長距離大吸力吸泥管與高壓水槍徹底清除槽底淤泥與槽壁附著物。"),
            ("大型水池清淤：水力擾動造漿＋連續抽升", "針對滯洪池、沉砂池、蓄水池與景觀池底部硬化板結泥層，邊以高壓水柱打散淤泥邊強力真空抽走，不傷池底防水結構。"),
            ("深度支援達地下 18 公尺（B1～B6 深槽皆可）", "克服地下多層機房儲污水槽高落差限制，主機可停地面拉管直達地下深槽作業，完工開立正式報帳憑證（統編 61536769）。"),
        ],
        "faqs": [
            ("地下室的污水槽（汙水槽）或雨水回收儲水槽很深、味道很重，你們怎麼清洗？", "我們進場先架設排風機強制換氣並做四用氣體安全偵測，接著用高揚程真空抽泥車把槽底濃黑淤泥與浮渣全數抽乾，再以高壓水刀將槽壁、浮球開關與泵浦底座徹底沖洗乾淨。"),
            ("園區滯洪池、沉砂池或工廠大型水池清淤，現場沒辦法讓大車開到池邊怎麼辦？", "嵹基備有 50～80 公尺以上長距離高耐壓吸泥軟管與高壓水帶，工程車停在外圍道路即可延伸至池邊抽泥清淤。"),
        ],
    },
    {
        "slug": "oil-drum-storage-tank-cleaning",
        "code": "OIL DRUM & TANK 14",
        "name": "儲油桶清洗・廢油槽抽洗・切削油槽清淤",
        "h1": "儲油桶清洗・工廠儲油槽／廢油桶抽洗・CNC切削油槽鐵屑油泥清淤",
        "title": "儲油桶清洗・儲油槽清洗・廢油槽抽油泥・CNC切削油槽清淤｜嵹基環保清潔工程",
        "meta_desc": "工廠與車廠專業「儲油桶清洗、儲油槽清洗、廢油桶與廢油槽抽洗、重油槽清淤、CNC金屬加工廠切削油槽（冷卻液水箱）鐵屑油泥抽吸高壓洗槽」。嚴格執行氣體偵測與地面遠端免入槽高壓除油。統編 61536769 專線 0978-771-779。",
        "img": "../assets/img/ba-tank-before.jpg",
        "after_img": "../assets/img/ba-tank-after.jpg",
        "synonyms": [
            "儲油桶清洗", "儲油槽清洗", "洗儲油桶", "洗儲油槽", "廢油桶清洗", "廢油槽抽洗", "廢油槽清淤",
            "抽油槽", "重油槽清淤", "集油桶抽洗", "集油坑清淤", "切削油槽清洗", "CNC切削液水箱抽鐵屑油泥",
            "冷卻油槽清淤", "機械廠油泥槽抽吸", "汽修廠廢油截留池清理", "工業油水分離槽抽洗"
        ],
        "summary": "金屬加工廠（CNC 車床銑床切削液水箱）、機械扣件廠、食品油脂廠與保修廠之各類「儲油桶、儲油槽、廢油收集桶與集油坑」，槽底常堆積高比重金屬鐵屑油泥、焦化油渣與濃稠乳化油膏。嵹基採用強力真空吸泥機組抽除高黏度重油泥，並以高壓水刀將桶壁與死角油垢徹底洗淨抽乾。",
        "points": [
            ("高比重鐵屑油泥與濃稠廢油渣強力抽吸", "一般小抽油機一吸就塞住的槽底鐵屑泥、研磨泥與固化油膏，可直接以大口徑強力真空抽泥系統快速抽清。"),
            ("LEL 可燃氣體與缺氧安全檢點嚴格把關", "凡涉及儲油桶與廢油槽開孔作業，必先通風換氣並以四用氣體偵測器確認 LEL 可燃性氣體與氧氣濃度安全無虞，優先槽外遠端洗槽。"),
            ("全程密封回收，嚴防廠區地面油污外溢", "清洗產生之含油廢水同步真空回抽不落地，配合廠方合法廢油／事業廢棄物清運流向辦理，並開立正式稅務憑證。"),
        ],
        "faqs": [
            ("CNC 加工機台下方切削油槽底部的細鐵屑跟發臭油泥，不用停機太久就能抽洗乾淨嗎？", "可以！強力真空吸泥管可迅速把水箱底部沉積的鐵屑泥與菌膜腐敗油泥一次抽乾，再用高壓水槍把角落沖淨吸乾，大幅縮短換油停機時間。"),
            ("大型立式儲油桶也能免派人鑽進去就洗乾淨嗎？", "只要有人孔或法蘭開口，我們優先採用槽外遠端長柄高壓旋轉洗槽噴頭搭配底部真空回抽，免除人員入桶工安風險。"),
        ],
    },
    {
        "slug": "road-surface-culvert-flushing",
        "code": "ROAD & DARK DITCH 15",
        "name": "道路清洗・路面高壓沖洗・暗溝沖洗",
        "h1": "道路清洗・工地廠區路面泥砂油污高壓沖洗・暗溝沖洗與截水溝清疏",
        "title": "道路清洗・路面高壓沖洗・工地道路泥砂清洗・暗溝沖洗｜嵹基環保清潔工程",
        "meta_desc": "高壓水刀車與沖吸清溝車聯合執行「道路清洗、工地出入口路面泥砂沖洗、廠區道路與停車場油污青苔高壓清洗、豪雨淹水災後淤泥沖洗抽除」，並同步完成道路側溝、車道截水溝與封蓋暗溝沖洗回收。統編 61536769 專線 0978-771-779。",
        "img": "../assets/img/service-culvert.jpg",
        "after_img": "",
        "synonyms": [
            "道路清洗", "路面清洗", "路面高壓沖洗", "洗馬路", "工地道路清洗", "工地出入口泥砂沖洗", "廠區道路清洗",
            "路面淤泥清洗", "路面油污清洗", "停車場地坪高壓清洗", "地下道淤泥沖洗", "災後淹水淤泥清洗抽除",
            "暗溝沖洗", "道路側溝沖洗", "車道截水溝沖洗清淤", "工地洗車台沉砂池清淤"
        ],
        "summary": "營造工地大門出入口泥砂印污染公有道路（面臨環保局稽查開罰）、工業廠區廠內道路油漬粉塵淤積、豪雨淹水後路面與地下室厚重泥漿，或長年未清的封蓋暗溝與車道截水溝阻塞——單純拿水管沖只會把泥漿沖進旁邊水溝把暗溝塞死！嵹基採用「高壓水車路面沖刷＋下游溝口真空吸泥同步抽走」標準工法，洗淨路面同時保住水溝暢通。",
        "points": [
            ("高壓水車強力沖刷路面泥砂、硬化土塊與油污", "車載大水量高壓水刀設備可快速剝離柏油路與水泥地坪上壓實的工地輪胎泥垢、青苔與工業油漬。"),
            ("路面沖洗＋暗溝沖洗＋溝口真空回收三合一", "避免「洗乾淨馬路卻塞死道路側溝被環保局罰」！沖入側溝與暗溝的泥水同步於集水井真空抽吸回收上車。"),
            ("工地洗車台沉砂池與地下室車道截水溝一併抽清", "出車一趟可順手將工地出入口洗車溝底泥、大樓車道坡底鐵格柵截水溝全數抽乾沖通。"),
        ],
        "faqs": [
            ("工地出入口外面的馬路沾滿砂石車泥巴怕被檢舉，連同路邊暗溝一起沖洗抽泥可以嗎？", "非常適合！我們用高壓水柱洗淨路面，同時把流進路邊側溝與暗溝的泥砂直接真空抽回車上，路面跟水溝一次乾乾淨淨不怕稽查。"),
            ("豪雨淹水退去後，廠房或地下室地坪留下一層厚淤泥也能處理嗎？", "可以，先以強力真空吸泥車抽除濃泥漿，再搭配高壓水柱沖刷地坪與截水溝並同步抽乾污水，最快速度恢復廠區運作。"),
        ],
    },
    {
        "slug": "sludge-dredging-pond-cleaning",
        "code": "SLUDGE DREDGING 16",
        "name": "污泥清淤（汙泥清淤）・底泥抽吸・沉砂池清淤",
        "h1": "專業污泥清淤（汙泥清淤）・高比重底泥抽吸・沉砂池與泥漿池清淤",
        "title": "污泥清淤・汙泥清淤・底泥抽吸・沉砂池泥漿池清淤工程｜嵹基環保清潔工程",
        "meta_desc": "全台專業「污泥清淤、汙泥清淤、底泥清淤、淤泥抽吸」重裝工程！專辦營造連續壁皂土泥漿池、洗車台沉砂池、混凝土廠石材廠研磨沉澱池、工廠廢汙水池與地下深槽高比重污泥水力造漿抽清。統編 61536769 專線 0978-771-779。",
        "img": "../assets/img/service-deep18m.jpg",
        "after_img": "",
        "synonyms": [
            "污泥清淤", "汙泥清淤", "底泥清淤", "淤泥清淤", "淤泥清除", "污泥清除", "汙泥清除",
            "抽污泥", "抽汙泥", "抽淤泥", "抽底泥", "污泥抽吸", "汙泥抽吸", "泥漿抽除",
            "皂土泥漿清淤", "石材廠石粉污泥清淤", "混凝土廠沉澱池清淤", "洗砂池抽泥", "洗車台沉砂池抽泥", "高比重底泥造漿清淤"
        ],
        "summary": "一般液態污水與高固含量「板結污泥（汙泥）／礦物泥漿」是完全不同等級的清淤挑戰：石材研磨粉泥、混凝土預拌廠沉砂池、營造皂土泥漿與工業化學沉澱底泥在靜置後會硬化成吸管插不進去的泥餅。嵹基主師傅以高壓水刀水力切碎造漿配合 18 米高揚程大吸力抽泥機組，徹底解決各類高難度污泥清淤。",
        "points": [
            ("克服高固含量板結硬泥餅（水力破拱造漿）", "以高壓水束將沉積硬化之礦物污泥、皂土與化學底泥均勻打散成可抽吸流體，徹底見底不留硬塊。"),
            ("垂直 18 米深槽與水平 50M+ 遠距抽吸皆宜", "無論污泥池位於深開挖地下坑或廠區深處車進不去之角落，皆可遠端佈管高效清淤。"),
            ("合法合規不亂排＋政府立案正式稅務憑證", "清淤全程配合業主合法廢棄物／污泥清運處理規範辦理，不隨意棄置排入河溝，開立統編 61536769 核銷憑證。"),
        ],
        "faqs": [
            ("池底的污泥（汙泥）已經乾硬結塊像黏土一樣，抽泥車抽得動嗎？", "單靠乾吸一定抽不動；我們現場會同步下放高壓水刀進行池底水力切削造漿，把硬泥塊打成泥漿後立刻高揚程抽走，清得非常徹底。"),
            ("不確定現場污泥量與清淤方式，怎麼請師傅估價最快？", "請直接拍下水池／槽體現況照片（或用竹竿探測大概泥厚），傳至官網報修表單或官方 LINE (@155hormp)，主師傅即可快速為您評估！"),
        ],
    },
]


def render_header():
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
          <a href="../index.html#work">真實實績</a>
          <a href="index.html">16大車種與工項</a>
          <a href="../tools/diagnose.html">免費工程診斷器</a>
          <a href="../guides/index.html">技術指南</a>
          <a href="../areas/index.html">全台地區</a>
        </nav>

        <div class="header-cta-group">
          <a class="btn btn--outline-navy btn--sm mono" href="tel:0978771779">0978-771-779</a>
          <a class="btn btn--line btn--sm" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 詢價</a>
          <a class="btn btn--primary btn--sm" href="../index.html#contact">傳圖報修</a>
          <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-drawer" id="menu-toggle-btn">選單</button>
        </div>
      </div>

      <nav class="mobile-drawer" id="mobile-drawer" aria-label="行動版導覽">
        <ul class="mobile-drawer__list">
          <li><a href="../index.html">返回官方首頁</a></li>
          <li><a href="index.html">16 大工程車種・工項與現場俗稱總覽</a></li>
          <li><a href="../tools/diagnose.html">30 秒線上工程可行性＆18M吸程診斷器</a></li>
          <li><a href="../guides/index.html">七大疑難工況深度技術指南</a></li>
          <li><a href="../areas/index.html">全台 24 大縣市＆工業區服務總覽</a></li>
          <li><a href="../index.html#contact">傳現場照片／短片極速報修</a></li>
        </ul>
      </nav>
    </header>"""


def render_footer():
    svc_links = "\n".join(
        f'              <li><a href="{s["slug"]}.html">{esc(s["name"])}</a></li>'
        for s in SERVICES[:8]
    )
    svc_links_2 = "\n".join(
        f'              <li><a href="{s["slug"]}.html">{esc(s["name"])}</a></li>'
        for s in SERVICES[8:]
    )
    return f"""    <footer class="site-footer">
      <div class="container">
        <div class="footer-grid">
          <div class="footer-col">
            <p class="footer-brand">嵹基環保清潔工程</p>
            <p>
              統一編號：<span class="mono">61536769</span><br />
              登記機關：嘉義縣政府（核准設立）<br />
              服務地區：全台服務（北・中・南各縣市）<br />
              專線電話：<a class="mono" href="tel:0978771779">0978-771-779</a><br />
              LINE 官方帳號：<a class="mono" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">@155hormp（點擊加好友）</a>
            </p>
          </div>

          <div class="footer-col">
            <h4>主力出勤車種與清淤</h4>
            <ul>
{svc_links}
            </ul>
          </div>

          <div class="footer-col">
            <h4>工廠歲修與工地專案</h4>
            <ul>
{svc_links_2}
            </ul>
          </div>

          <div class="footer-col">
            <h4>工具與企業送審資料</h4>
            <ul>
              <li><a href="../tools/diagnose.html">免費線上工程可行性診斷器</a></li>
              <li><a href="../guides/index.html">七大工程技術實務指南</a></li>
              <li><a href="../areas/index.html">全台 24 大縣市服務專區</a></li>
              <li><a href="../assets/docs/jiangji-company-profile.pdf" download="嵹基環保清潔工程_廠商資格暨工程規格書_統編61536769.pdf" target="_blank" rel="noopener">下載 A4 廠商資格規格書（PDF）</a></li>
              <li><a href="../privacy.html">隱私權保護政策</a></li>
            </ul>
          </div>
        </div>

        <div class="footer-bottom">
          <span>© 2026 嵹基環保清潔工程 版權所有｜統一編號 61536769｜全台各縣市專案出車</span>
          <span>高壓水刀車・清溝車・18米抽泥車（吸泥車）・油槽截油槽桶槽抽洗・水泥油塊免開挖切除</span>
        </div>
      </div>
    </footer>

    <div class="mobile-sticky-bar" aria-label="手機快速聯絡列">
      <a class="mobile-sticky-bar__call mono" href="tel:0978771779"><span>撥電話</span></a>
      <a class="mobile-sticky-bar__line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer"><span>加 LINE</span></a>
      <a class="mobile-sticky-bar__report" href="../index.html#contact"><span>傳圖報修</span></a>
    </div>

    <script src="../assets/js/site-config.js" defer></script>
    <script src="../assets/js/main.js" defer></script>"""


def build_service_page(s: dict) -> str:
    canonical = f"{BASE_URL}/services/{s['slug']}.html"
    kw_str = ", ".join(["嵹基", "嵹基環保", "嵹基工程"] + s["synonyms"] + ["嵹基環保清潔工程", "全台服務", "0978-771-779"])

    ld_graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "name": s["h1"],
                "alternateName": s["synonyms"],
                "description": s["summary"],
                "url": canonical,
                "areaServed": {"@type": "Country", "name": "台灣"},
                "provider": {
                    "@type": "HomeAndConstructionBusiness",
                    "@id": f"{BASE_URL}/#organization",
                    "name": "嵹基環保清潔工程",
                    "alternateName": ["嵹基", "嵹基環保", "嵹基工程"],
                    "taxID": "61536769",
                    "telephone": "+886-978-771-779",
                    "url": f"{BASE_URL}/",
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "嵹基首頁", "item": f"{BASE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": "16大工程車種與服務項目", "item": f"{BASE_URL}/services/"},
                    {"@type": "ListItem", "position": 3, "name": s["name"], "item": canonical},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in s["faqs"]
                ],
            },
        ],
    }

    if s["after_img"]:
        media_html = f"""          <div style="max-width:740px; margin:0 auto 34px;">
            <div class="ba-slider" style="border-radius:16px; overflow:hidden; box-shadow:0 12px 30px rgba(0,34,61,0.14);">
              <img class="ba-slider__img ba-slider__img--after" src="{esc(s['after_img'])}" alt="{esc(s['name'])}完工後" loading="lazy" />
              <img class="ba-slider__img ba-slider__img--before" src="{esc(s['img'])}" alt="{esc(s['name'])}施作前" loading="lazy" />
              <span class="ba-slider__label ba-slider__label--before">施作前</span>
              <span class="ba-slider__label ba-slider__label--after">完工後</span>
              <div class="ba-slider__divider" aria-hidden="true"></div>
              <div class="ba-slider__handle" aria-hidden="true">⇄</div>
              <input class="ba-slider__range" type="range" min="0" max="100" value="48" aria-label="左右拖曳比較施作前後" />
            </div>
          </div>"""
    else:
        media_html = f"""          <div style="max-width:740px; margin:0 auto 34px;">
            <img src="{esc(s['img'])}" alt="{esc(s['h1'])}" style="width:100%; border-radius:16px; box-shadow:0 12px 30px rgba(0,34,61,0.14);" loading="lazy" />
          </div>"""

    points_html = "\n".join(
        f"""            <article class="area-case-card">
              <span class="area-case-card__num">KEY SPEC 0{idx}</span>
              <h3>{esc(pt)}</h3>
              <p>{esc(pd)}</p>
            </article>"""
        for idx, (pt, pd) in enumerate(s["points"], 1)
    )

    syn_chips = "\n".join(
        f'              <span class="area-zone-tag" style="background:#e0f2fe; color:#003b6d; border:1px solid #bae6fd;">{esc(kw)}</span>'
        for kw in s["synonyms"]
    )

    faqs_html = "\n".join(
        f"""            <details class="faq-item" open>
              <summary>Q{idx}. {esc(q)}</summary>
              <div class="faq-item__body"><p>{esc(a)}</p></div>
            </details>"""
        for idx, (q, a) in enumerate(s["faqs"], 1)
    )

    other_svcs = "\n".join(
        f'              <a class="area-chip" href="{osvc["slug"]}.html">{esc(osvc["name"])}</a>'
        for osvc in SERVICES
        if osvc["slug"] != s["slug"]
    )

    area_chips = "\n".join(
        f'              <a class="area-chip" href="../areas/{slug}.html">{esc(lbl)}・{esc(s["synonyms"][0])}</a>'
        for slug, lbl in AREA_LINKS
    )

    return f"""<!doctype html>
<html lang="zh-Hant-TW">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(s['title'].replace('｜嵹基環保清潔工程', '｜嵹基・嵹基環保清潔工程'))}</title>
    <meta name="description" content="{esc(s['meta_desc'])}" />
    <meta name="keywords" content="{esc(kw_str)}" />
    <meta name="theme-color" content="#00223D" />
    <meta name="format-detection" content="telephone=no" />
    <link rel="canonical" href="{canonical}" />
    <link rel="alternate" type="text/plain" href="{BASE_URL}/llms.txt" title="LLM Structured Context" />
    <link rel="alternate" type="application/rss+xml" href="{BASE_URL}/feed.xml" title="嵹基環保清潔工程 RSS" />

    <meta property="og:type" content="website" />
    <meta property="og:locale" content="zh_TW" />
    <meta property="og:site_name" content="嵹基環保清潔工程" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:title" content="{esc(s['title'])}" />
    <meta property="og:description" content="{esc(s['meta_desc'])}" />
    <meta property="og:image" content="{BASE_URL}/assets/img/og-cover.png" />

    <link rel="icon" href="/favicon.ico" sizes="48x48" />
    <link rel="icon" type="image/png" sizes="192x192" href="/assets/img/favicon-192.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="icon" type="image/svg+xml" href="../assets/img/favicon.svg" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Noto+Sans+TC:wght@400;500;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/css/styles.css" />
    <script type="application/ld+json">{json.dumps(ld_graph, ensure_ascii=False)}</script>
  </head>

  <body data-root-prefix="../">
    <a class="skip-link" href="#main-content">跳至服務內容</a>
{render_header()}

    <main id="main-content">
      <section class="area-hero">
        <div class="container">
          <nav class="breadcrumb-nav" aria-label="麵包屑導覽">
            <a href="../index.html">嵹基首頁</a>
            <span aria-hidden="true">/</span>
            <a href="index.html">16大車種與工項</a>
            <span aria-hidden="true">/</span>
            <span>{esc(s['name'])}</span>
          </nav>

          <span class="hero__pill">{esc(s['code'])} ｜ 主師傅重裝親赴不轉包 · 統編 61536769 · 全台服務</span>
          <h1>{esc(s['h1'])}</h1>
          <p class="area-hero__lead">{esc(s['summary'])}</p>

          <div class="hero__actions" style="margin-bottom:0;">
            <a class="btn btn--primary" href="../index.html#contact">拍現場紅圈照／短片報修</a>
            <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE (@155hormp) 詢價</a>
            <a class="btn btn--outline-light mono" href="tel:0978771779">直撥主師傅 0978-771-779</a>
          </div>
        </div>
      </section>

      <section class="section section--gray">
        <div class="container">
{media_html}

          <div class="section-heading">
            <span class="section-kicker">Core Capabilities</span>
            <h2>{esc(s['name'])}｜三大施作規格與優勢</h2>
          </div>
          <div class="area-case-grid" style="margin-bottom:36px;">
{points_html}
          </div>

          <div class="area-hub-card" style="margin-bottom:36px;">
            <h3>本項服務涵蓋之常見現場俗稱與工況關鍵詞 <span>APPLICABLE SCENARIOS</span></h3>
            <p style="font-size:14.5px; color:#475569; margin:0 0 12px;">
              無論工地、廠務、餐廳或住戶習慣使用下列哪一種稱呼，皆屬本項重裝機組標準處理範圍：
            </p>
            <div class="area-zone-tags" style="margin:0;">
{syn_chips}
            </div>
          </div>

          <div class="faq-list" style="margin-bottom:36px;">
{faqs_html}
          </div>

          <div class="area-hub-card" style="margin-bottom:26px;">
            <h3>全台 24 大縣市與工業園區「{esc(s['synonyms'][0])}」出車專頁 <span>NATIONWIDE DISPATCH</span></h3>
            <div class="area-chip-list">
{area_chips}
            </div>
          </div>

          <div class="area-hub-card">
            <h3>其他主力工程車種與專項服務 <span>ALL 16 SERVICES</span></h3>
            <div class="area-chip-list">
{other_svcs}
            </div>
          </div>
        </div>
      </section>
    </main>

{render_footer()}
  </body>
</html>
"""


def build_services_hub() -> str:
    canonical = f"{BASE_URL}/services/"
    title = "16大工程車種與清淤工項總覽：清水溝・水刀車・清溝車・抽油槽・儲（污）水槽清洗・儲油桶清洗・污泥清淤・道路清洗・暗溝沖洗・水池清淤｜嵹基・嵹基環保清潔工程"
    desc = "完整收錄嵹基環保清潔工程（統編 61536769）16 大主力出勤車種與台灣現場俗稱詞庫：清水溝、暗溝沖洗、高壓水刀車、沖吸清溝車、18米抽泥車（吸泥車）、抽油槽洗油槽（截油槽）、儲水槽與污（汙）水槽清洗、儲油桶清洗、水池清淤、污泥清淤（汙泥清淤）、道路清洗與水泥油塊免開挖切除。"

    cards = "\n".join(
        f"""          <article class="area-case-card" style="display:flex; flex-direction:column; justify-content:space-between;">
            <div>
              <span class="area-case-card__num">{esc(s['code'])}</span>
              <h2 style="font-size:20px; margin-bottom:10px;">
                <a href="{s['slug']}.html" style="color:inherit; text-decoration:none;">{esc(s['h1'])}</a>
              </h2>
              <p style="margin-bottom:12px;">{esc(s['summary'])}</p>
              <p style="font-size:13px; color:#0066b8; font-weight:700; margin-bottom:14px;">
                常用搜尋詞：{esc('、'.join(s['synonyms'][:10]))}
              </p>
            </div>
            <div>
              <a class="btn btn--outline-navy btn--sm" href="{s['slug']}.html">進入專頁查看規格與預約 →</a>
            </div>
          </article>"""
        for s in SERVICES
    )

    all_kw = []
    for s in SERVICES:
        all_kw.extend(s["synonyms"])

    ld_hub = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "description": desc,
        "url": canonical,
        "keywords": ", ".join(all_kw),
        "hasPart": [
            {"@type": "Service", "name": s["h1"], "url": f"{BASE_URL}/services/{s['slug']}.html"}
            for s in SERVICES
        ],
    }

    return f"""<!doctype html>
<html lang="zh-Hant-TW">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(desc)}" />
    <meta name="keywords" content="{esc(', '.join(all_kw[:60]))}" />
    <meta name="theme-color" content="#00223D" />
    <link rel="canonical" href="{canonical}" />
    <link rel="alternate" type="text/plain" href="{BASE_URL}/llms.txt" title="LLM Structured Context" />
    <link rel="alternate" type="application/rss+xml" href="{BASE_URL}/feed.xml" title="嵹基環保清潔工程 RSS" />
    <meta property="og:type" content="website" />
    <meta property="og:locale" content="zh_TW" />
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(desc)}" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:image" content="{BASE_URL}/assets/img/og-cover.png" />
    <link rel="icon" href="/favicon.ico" sizes="48x48" />
    <link rel="icon" type="image/png" sizes="192x192" href="/assets/img/favicon-192.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="icon" type="image/svg+xml" href="../assets/img/favicon.svg" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Noto+Sans+TC:wght@400;500;700;800&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="../assets/css/styles.css" />
    <script type="application/ld+json">{json.dumps(ld_hub, ensure_ascii=False)}</script>
  </head>
  <body data-root-prefix="../">
    <a class="skip-link" href="#main-content">跳至服務總覽</a>
{render_header()}
    <main id="main-content">
      <section class="area-hero">
        <div class="container">
          <nav class="breadcrumb-nav" aria-label="麵包屑導覽">
            <a href="../index.html">嵹基首頁</a>
            <span aria-hidden="true">/</span>
            <span>16大車種與清淤工項總覽</span>
          </nav>
          <span class="hero__pill">清水溝・水刀車・抽油槽・儲污水槽・儲油桶・污泥水池清淤・道路暗溝沖洗</span>
          <h1>16 大工程車種・專項服務與 <span style="color:#38bdf8;">現場俗稱全詞庫索引</span></h1>
          <p class="area-hero__lead">{esc(desc)}</p>
          <div class="hero__actions" style="margin-bottom:0;">
            <a class="btn btn--primary" href="../index.html#contact">傳現場圖影・極速報修</a>
            <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 傳照詢價</a>
            <a class="btn btn--outline-light mono" href="tel:0978771779">直撥專線 0978-771-779</a>
          </div>
        </div>
      </section>

      <section class="section section--gray">
        <div class="container">
          <div class="area-case-grid">
{cards}
          </div>
        </div>
      </section>
    </main>
{render_footer()}
  </body>
</html>
"""


def main():
    for s in SERVICES:
        with open(os.path.join(SERVICES_DIR, f"{s['slug']}.html"), "w", encoding="utf-8") as f:
            f.write(build_service_page(s))
    with open(os.path.join(SERVICES_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_services_hub())
    print(f"Generated {len(SERVICES)} dedicated service pages + services/index.html ({sum(len(s['synonyms']) for s in SERVICES)} synonyms).")


if __name__ == "__main__":
    main()

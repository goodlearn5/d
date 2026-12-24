#!/usr/bin/env python3
"""生成嵹基環保清潔工程：6 篇高含金量 SEO + GEO/AEO 工程技術指南專頁 (guides/*.html) 與總覽頁 guides/index.html"""

import html
import json
import os

ROOT = "/Users/lijingyan/Desktop/阿姨"
BASE_URL = "https://www.xn--ruqq1ruueomay97dpzbl8pr7k.com"
GUIDES_DIR = os.path.join(ROOT, "guides")
os.makedirs(GUIDES_DIR, exist_ok=True)
TODAY = "2026-12-20"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


GUIDES = [
    {
        "slug": "cement-pipe-cutting",
        "kicker": "TECH GUIDE 01 · CEMENT & HARD DEPOSIT MILLING",
        "short_title": "工地排水管水泥灌漿堵死免敲地板切除指南",
        "title": "工地排水管被水泥灌漿堵死怎麼辦？免敲地板「高壓旋轉銑削水刀切除」可行性判斷表",
        "meta_desc": "新建案灌漿或裝潢泥作水泥流入排水管凝固死堵，不必急著打石敲磁磚或切開 RC 樓板！解析高壓旋轉銑削水刀免開挖切除可行性判斷表、管材安全調壓與碎渣回抽流程。嵹基環保清潔工程（統編 61536769）全台專案出車 0978-771-779。",
        "tldr": "新建案或裝潢工地排水管遭水泥漿流入凝固死堵時，切勿使用傳統電動彈簧通管條硬鑽（極易打滑或扭斷卡死在彎頭內）。只要管體結構未壓扁破裂、且非數公尺整段 100% 實心封死，大多可由清潔口或下游人孔伸入「高壓水刀搭配專用旋轉銑削切刀噴頭」，依 PVC／鑄鐵管材耐壓定向粉碎水泥硬塊，並同步將碎礫回抽排出，免除敲毀磁磚或破壞 RC 結構樓板。嵹基環保清潔工程（政府立案統編 61536769）由主師傅攜重裝全台出車，支援傳現場紅圈標註照片與短片快速初判（專線 0978-771-779）。",
        "before_img": "../assets/img/ba-pipe-before.jpg",
        "after_img": "../assets/img/ba-pipe-after.jpg",
        "img_caption": "實拍對比：4 吋排水幹管內凝固水泥漿塊，經高壓旋轉銑削水刀免敲地坪粉碎清除後恢復完整通水斷面",
        "preset_service": "水泥塊／油塊切除",
        "table_caption": "管內水泥結塊處理工法比較與免開挖可行性判斷表",
        "table_headers": ["評估維度", "高壓旋轉銑削水刀（嵹基免開挖工法）", "傳統電動彈簧通管機", "打石開挖／切樓板換管"],
        "table_rows": [
            ["對凝固水泥塊效果", "旋轉切刀噴頭高速水力銑削粉碎硬塊，可逐步推進還原管徑", "鋼索前端僅能刮擦表面，遇硬水泥極易打滑或扭斷卡死管內", "直接鋸除整段舊管重配，但破壞面積大"],
            ["對磁磚／防水層／RC樓板影響", "由既有清潔口、存水彎拆卸口或人孔進管，零敲磚、不傷防水層", "無需敲磚，但若鋼索斷在管內反而被迫開挖取出", "需敲除地磚、重做防水層甚至樓下天花板吊管拆裝"],
            ["工期與交屋驗收衝擊", "多數單點或分段半堵案件當日即可搶通並放水驗收", "無法排除硬水泥，常耗費半天仍宣告失敗", "動輒 3～7 天泥作防水復原，嚴重延誤使照或交屋驗收"],
            ["適用前提（老實評估）", "管體未壓毀變形、仍有些微縫隙或分段沉積、具進管作業口", "僅適用毛髮、衛生紙或軟質輕微油泥", "管體已被重車壓扁錯位，或數公尺長距離 100% 實心灌滿純水泥"],
        ],
        "sections": [
            (
                "為什麼傳統通管條遇到工地水泥塊一定失敗，甚至讓災情惡化？",
                [
                    "營造灌漿、樓板粉光或浴室泥作貼磚時，水泥砂漿與磁磚黏著劑常順著地排或未封好的管口流入橫支管與存水彎。水泥水化凝固後抗壓強度極高，且與 PVC 或鑄鐵管底緊密咬合。",
                    "傳統水電使用的電動彈簧通管條（鋼索）設計目的是勾取毛髮或刺穿軟質油泥；當鋼索前端撞擊堅硬水泥斜面時，扭力無法切入硬塊，會在管內劇烈甩動摩擦管壁，一旦鋼索卡進水泥縫隙扭斷，殘留鋼索與水泥塊絞死，後續搶救難度立刻倍增。",
                ],
            ),
            (
                "高壓旋轉銑削水刀如何「只碎水泥、不傷 PVC 或鑄鐵管材」？",
                [
                    "免開挖切除的關鍵不在蠻力硬沖，而在「依管材與管徑精準調壓」與「專用旋轉銑削噴頭配置」。主師傅進場後會先確認管徑（常見 2 吋支管、3～4 吋排水管或 6 吋以上主幹管）、管材（厚管 PVC、鑄鐵管或水泥管）以及彎頭位置。",
                    "透過前向微角度高速旋轉切削水束擊碎水泥結晶結構，同時利用後向反推水束將剝落的砂礫退回清潔口或下游集水人孔，並以強力真空吸泥設備同步抽除碎渣，避免碎水泥流向下游彎頭二次卡死。",
                ],
            ),
            (
                "預約前工地主任可先拍哪 3 張照片讓師傅 3 分鐘判斷？",
                [
                    "1. 堵塞管口／清潔口或人孔蓋外觀照（用官網報修單的「手指畫紅圈」功能圈出實際死堵的管口）。",
                    "2. 倒水測試 5～10 秒短片（確認是「完全滴水不進」還是「倒半桶水後才慢慢滿上來」——後者代表管頂仍有縫隙，免開挖銑削成功率極高）。",
                    "3. 工程車可停靠位置至作業口的概略距離與地下室車道限高（方便主師傅一次帶足延長高壓水帶）。",
                ],
            ),
        ],
        "faqs": [
            ("PVC 塑膠排水管裡面塞水泥，用水刀切會不會把 PVC 管打破？", "由主師傅親自依管徑、管壁厚度與彎頭距離調校工作壓力與噴頭轉速，採用漸進式水力銑削剝離水泥塊而非定點盲目硬刺；若現勘發現管材本身已老舊脆化破損，師傅會事先據實告知風險，絕不硬做。"),
            ("整支管子完全灌滿實心水泥好幾公尺，也能免開挖切通嗎？", "若經現場勘查確認整段數公尺連彎頭都 100% 實心封死且無任何進水導引空間，任何免開挖設備皆有物理極限；主師傅現場試探定位出精確死堵區段後會老實說明，協助工地將局部換管開挖範圍縮到最小。"),
            ("全台工地（台北、桃園、新竹、台中、台南、高雄）都能派車支援嗎？", "可以。嵹基環保清潔工程（統編 61536769）全台各縣市營造建案與廠辦工地皆可專案調度出車，完工可開立正式稅務憑證供工地核銷。"),
        ],
    },
    {
        "slug": "deep-18m-sludge-pumping",
        "kicker": "TECH GUIDE 02 · GL -18.0M HIGH-HEAD SLUDGE EXTRACTION",
        "short_title": "地下 18 米深筏基坑與沉澱池污泥深抽原理與實務",
        "title": "地下 10～18 米深筏基坑、沉澱池污泥為什麼一般抽肥車抽不上來？大氣壓吸程極限與高揚程深抽解析",
        "meta_desc": "物理原理解析：為何一般真空抽水肥車超過 6～8 公尺就吸不上底泥？針對地下 B3~B6 筏基坑、連續壁泥漿池與工廠 12～18 米深廢水沉澱池，詳解池底水力擾動造漿＋高揚程連續深抽工法。嵹基環保清潔工程（統編 61536769）全台出車 0978-771-779。",
        "tldr": "在海平面 1 標準大氣壓下，完美真空理論上最多只能吸起約 10.3 公尺的「純水柱」；一旦換成高比重、高黏稠度的板結污泥加上管路摩擦損失，一般真空抽肥車在垂直落差超過 6～8 公尺後吸力便急遽歸零（往往只吸走上層浮水，池底濃泥原封不動）。面對地下 B3～B6 筏基污水坑、深井或 10～18 米深工業廢水池，必須採用「池底高壓水力擾動造漿＋高揚程深抽機組」同步作業，才能徹底清底。嵹基環保清潔工程（統編 61536769，專線 0978-771-779）專精垂直達 18 米深層污泥抽取，全台皆可調度。",
        "before_img": "../assets/img/service-deep18m.jpg",
        "after_img": "",
        "img_caption": "現場實拍：針對超過一般真空車吸程極限之地下深層沉澱槽，架設高揚程深抽管路與池底水力造漿系統",
        "preset_service": "專抽 18 米深污泥",
        "table_caption": "不同垂直深度與污泥比重之抽吸設備能力對照表",
        "table_headers": ["垂直深度區間", "一般真空抽肥車／自吸泵", "嵹基 18M 高揚程深抽＋水力造漿機組", "典型現場場域"],
        "table_rows": [
            ["0 ～ 6 公尺（淺槽）", "可正常抽吸液態水肥與表層軟泥", "可快速全槽抽乾並配合高壓水刀洗槽底", "透天化糞池、一樓餐飲截油槽、淺層側溝"],
            ["6 ～ 10 公尺（臨界區）", "吸力嚴重衰退，高比重底泥吸不動、僅能抽上層水", "穩定高揚程連續抽吸，板結底泥水力打散不殘留", "B1～B2 地下室污水坑、中型工廠廢水調節池"],
            ["10 ～ 18 公尺（深層極限區）", "超過 1 大氣壓物理真空極限，傳統真空車完全失效", "高揚程深抽系統搭配池底高壓造漿，直達 GL -18.0M 清底", "商辦豪宅 B3～B6 筏基深坑、連續壁泥漿坑、大型工業深井沉砂池／厭氧槽"],
        ],
        "sections": [
            (
                "物理鐵律：不是前一家抽肥車偷懶，而是大氣壓力真的只到 10.3 公尺",
                [
                    "許多廠務工程師與大樓總幹事常遇到一種冤枉狀況：叫了一般抽水肥車來抽 B4 筏基坑或深達 14 米的廢水沉砂池，車子轟隆隆抽了兩小時，結果手電筒一照，池底一公尺厚的黑泥完全沒少，過兩天沉水馬達照樣卡死燒毀。",
                    "原因出在流體力學：傳統真空車靠的是把罐體抽真空，利用外面的「大氣壓力」把泥水壓進管子。1 大氣壓約等於 10.33 公尺純水柱；但工業底泥、營建皂土泥漿比重常達 1.3～1.6 以上且具高黏滯度，折算下來垂直超過 6～8 公尺，真空吸管前端就只吸得動空氣與稀薄表水，底層重泥紋絲不動。",
                ],
            ),
            (
                "突破 18 米深抽的兩大核心：池底水力擾動造漿 ＋ 高揚程正負壓複合抽升",
                [
                    "要將地下 12～18 米深處長年壓實如黏土般的底泥抽到地面槽車，不能單靠乾吸。嵹基主師傅會先以高壓水刀管深入池底進行「定向水力擾動造漿」，將板結硬泥切碎並均勻混成可流動泥漿，同時以高揚程深抽系統連續抽升排出，避免抽完水卻留下一整層乾硬泥餅。",
                    "若遇到大樓地下室車道限高 2.1 公尺以下重車無法下樓，主機亦可停靠於一樓地面道路或車道口，接駁長距離耐壓延伸管路直達地下深坑作業。",
                ],
            ),
            (
                "局限空間安全第一：深槽開蓋必做四用氣體檢點與強制通風",
                [
                    "深層廢水池、厭氧池與密閉筏基坑極易蓄積硫化氫（H₂S）、沼氣（CH₄）並伴隨缺氧風險。嵹基嚴格遵循《職業安全衛生法》與《缺氧症預防規則》，開蓋作業前均實施強制通風換氣與四用氣體偵測（O₂、H₂S、CO、LEL），優先採取地面遠端機械化延管免入槽工法，保障廠區與社區工安零事故。",
                ],
            ),
        ],
        "faqs": [
            ("地下室車道限高只有 1.9～2.1 公尺，你們能抽 B4 或 B5 的筏基坑污泥嗎？", "可以。我們常處理都會商辦與豪宅地下室案件，可依現場動線採用地面或車道口停放主機、長距離延伸高耐壓抽吸管與水刀管進入地下深層筏基坑作業。"),
            ("預約 18 米深抽前，廠務或工地需要先量哪些數據？", "只要告訴我們 4 件事即可快速報價：1. 預估垂直深度（米）、2. 人孔開口長寬尺寸、3. 停車處到人孔的拉管距離與車道限高、4. 現場有無自來水源（搭配傳 1～2 張現場照片更快）。"),
            ("抽完深槽底泥後可否開立正式報帳憑證與提供職安規格書送審？", "可以。官網提供 A4《廠商資格暨工程職安規格書》PDF 免費下載供貴司請購簽呈附檔，完工可開立正式合法稅務憑證（統編 61536769）。"),
        ],
    },
    {
        "slug": "industrial-tank-cleaning-sop",
        "kicker": "TECH GUIDE 03 · INDUSTRIAL TANK SLUDGE & CONFINED SPACE SOP",
        "short_title": "工廠廢水污泥桶槽（FRP／不鏽鋼）抽泥與局限空間職安 SOP",
        "title": "工廠廢水污泥桶槽（FRP／不鏽鋼槽）抽泥與高壓清洗 SOP：局限空間四用氣體檢點與免入槽清淤規範",
        "meta_desc": "製造業、食品廠、化工電鍍與科技廠廢水處理區之大型 FRP 桶槽、不鏽鋼污泥貯槽、混凝沉澱桶抽泥與高壓水刀洗槽 SOP。詳解局限空間四用氣體檢點、免入槽遠端清淤與廢清法合規流向。嵹基環保清潔工程（統編 61536769）全台服務 0978-771-779。",
        "tldr": "工廠廢水處理區之 FRP 污泥貯槽、不鏽鋼桶槽、中和反應槽與沉澱桶長期運轉後，桶底會沉積高比重壓實重泥與結晶垢，導致有效容積驟減、pH 計與液位計失準甚至出流管阻塞。此類密閉／半密閉桶槽屬高風險局限空間，嚴禁派員貿然鑽入桶內人工挖泥。嵹基環保清潔工程（政府立案統編 61536769）標準執行「開孔強制通風＋四用氣體連續監測（O₂、H₂S、CO、LEL）＋槽外遠端高壓水刀造漿洗壁與強力真空抽泥」，免入槽即可徹底還原桶槽潔淨容積，全台工業園區皆可歲修調度（0978-771-779）。",
        "before_img": "../assets/img/ba-drumtank-before.jpg",
        "after_img": "../assets/img/ba-drumtank-after.jpg",
        "img_caption": "實拍對比：大型工業廢水污泥桶槽開孔抽除壓實底泥，並以高壓水刀徹底洗淨內壁與導流管口",
        "preset_service": "桶槽污泥抽取清洗",
        "table_caption": "工業桶槽清淤「地面遠端機械化工法」與「傳統人工入槽挖泥」職安效率對照表",
        "table_headers": ["檢核項目", "嵹基遠端水刀造漿＋強力真空抽洗（免入槽優先）", "傳統人工鑽入桶槽鏟泥"],
        "table_rows": [
            ["工安缺氧／中毒風險", "人員全程於槽外安全區操作機械延伸管與旋轉洗槽噴頭，大幅消除入槽窒息風險", "極高風險（硫化氫或低氧環境數十秒即可致命，廠方承攬工安責任極重）"],
            ["開蓋氣體與通風管控", "標準實施送風機強制換氣＋四用氣體偵測器（O₂、H₂S、CO、LEL）檢點紀錄", "常缺乏標準氣體偵測與連續通風設備"],
            ["桶壁結晶垢與死角清潔度", "高壓水束可沖刷桶壁、錐底、隔板與感測器護管四周附著硬垢", "人工僅能鏟除大塊底泥，桶壁黏稠油泥與高處結晶難以洗淨"],
            ["停機歲修耗時", "高壓造漿與真空抽吸同步進行，大幅縮短產線或廢水場停機時間", "人工裝桶吊掛緩慢，常拖延廠務歲修時程"],
        ],
        "sections": [
            (
                "哪些徵兆代表工廠廢水桶槽／污泥槽必須立即安排抽泥洗槽？",
                [
                    "1. 廢水處理場沉澱槽或放流槽頻繁出現污泥上浮（翻泥）、SS 懸浮固體超標，代表槽底有效沉降容積已被陳年底泥佔滿。",
                    "2. 污泥脫水機前端之「污泥濃縮槽／貯泥桶」底部錐口結塊架橋，抽泥泵空轉吸不到泥或頻繁過載跳脫。",
                    "3. 桶槽內液位浮球、電極棒或 pH／ORP 感測器被厚重油泥結晶包覆導致加藥失控。",
                ],
            ),
            (
                "廠務環安最重視的 4 步標準進場 SOP（符合承攬商職安管理）",
                [
                    "第一步【斷電掛牌與開孔強制通風】：配合廠務確認攪拌機、進料泵斷電隔離（LOTO），開啟頂部／側邊人孔法蘭並架設強制通風設備置換槽內氣體。",
                    "第二步【四用氣體濃度檢點】：以四用氣體偵測器確認氧氣濃度（18%～23.5%）、硫化氫（< 10 ppm）、一氧化碳（< 35 ppm）與可燃性氣體（LEL < 30%）合格。",
                    "第三步【槽外遠端水力破拱造漿＋真空抽底】：由人孔伸入高壓水刀打散錐底硬化泥餅與結晶塊，同步以大吸力真空管全槽抽清。",
                    "第四步【桶壁 360° 高壓沖洗與管口暢通確認】：將桶壁、隔板與底部排泥閥口高壓沖洗乾淨並抽乾殘水，依廢棄物清理法配合廠方合法清運處理流向。",
                ],
            ),
        ],
        "faqs": [
            ("立式大型 FRP 桶槽只有頂部一個直徑 45～60 公分的人孔，沒有側邊人孔也能抽乾洗淨嗎？", "只要頂部人孔與桶槽總高度在 18 公尺高揚程作業範圍內，主師傅即可由頂部開口下放延伸吸泥管與高壓沖洗水帶進行免入槽抽泥與內壁沖洗。"),
            ("工廠只能在週末或國定連假停機歲修，可以預約指定日期進場嗎？", "可以。全台各大工業園區（五股土城、龜山中壢觀音、竹科湖口、台中工業區、彰濱南崗斗六、嘉太民雄、南科永康、仁大本洲臨海、屏南等）皆可提前預約連假或離峰歲修檔期。"),
            ("採購請購簽呈需要廠商統編與職安合規說明資料，你們有提供嗎？", "有，您可直接於官網下載單頁 A4《廠商資格暨工程職安規格書》PDF（含統一編號 61536769 與局限空間作業承諾），完工並開立正式稅務報帳憑證。"),
        ],
    },
    {
        "slug": "grease-trap-hard-oil-milling",
        "kicker": "TECH GUIDE 04 · GREASE TRAP & OIL TANK CLEANING",
        "short_title": "餐廳工廠油槽（截油槽）抽油槽・洗油槽與硬油塊水刀車切除指南",
        "title": "餐廳與食品廠「油槽／截油槽」反覆塞管全攻略：抽油槽底泥＋高壓水刀車 360° 洗油槽保養週期表",
        "meta_desc": "為什麼餐廳廚房油槽（截油槽）請人通完水管兩禮拜又淹水？詳解抽油槽、洗油槽見底清淤與高壓水刀車 360 度切除皂化硬油塊工法，以及餐飲食品廠油槽清理週期表。嵹基環保清潔工程（統編 61536769）0978-771-779。",
        "tldr": "餐飲廚房、團膳央廚與食品廠的高溫動植物油脂遇上強鹼洗碗精與鈣鎂離子後，會在管壁發生「皂化反應（Saponification）」，結成硬度接近石膏與磚塊的白色／黃褐色皂化硬油塊。傳統電動彈簧通管條僅能在油塊中央鑽出 2～3 公分小孔，通常 1～3 週即再度坍塌反水。根治方式為「截油槽全槽真空抽除浮油與底渣＋後端排水幹管 360° 高壓旋轉水刀剝離洗淨」。嵹基環保清潔工程（統編 61536769，全台服務專線 0978-771-779）支援離峰時段施作與定期保養排程。",
        "before_img": "../assets/img/ba-tank-before.jpg",
        "after_img": "../assets/img/ba-tank-after.jpg",
        "img_caption": "實拍對比：餐飲中央廚房不鏽鋼截油槽全槽抽除硬化浮油與底泥，並高壓洗淨隔板濾籃與進出水彎頭",
        "preset_service": "截油槽抽取清洗",
        "table_caption": "各類餐飲與食品場域「截油槽抽洗 ＋ 後端幹管水刀除垢」建議保養週期參考表",
        "table_headers": ["場域類型", "截油槽全槽抽除浮油底泥週期", "後端排水主幹管高壓水刀洗管週期", "高風險堵塞位置"],
        "table_rows": [
            ["高油量中式快炒／火鍋燒肉／便當團膳央廚", "每 1 個月定期全槽抽洗", "每 3 ～ 6 個月預防性水刀洗管", "截油槽出口第一個 90° 彎頭、地下室水平吊管"],
            ["連鎖餐廳／飯店廚房／百貨商場美食街共用槽", "每 1 ～ 2 個月定期抽洗", "每半年（歲修／旺季前）水刀全管除垢", "跨店面共用匯流橫幹管、地下污水坑進水口"],
            ["食品加工廠／烘焙肉品廠廢水前段油脂截留池", "每季（或依污泥厚度）真空抽清", "每半年 ～ 1 年廠區管網水刀疏通", "油脂槽至廢水調節池間之長距離地下暗管"],
            ["一般輕食咖啡廳／小型社區公用廚房", "每 3 個月巡檢抽洗", "每年 1 次預防性水刀保養", "流理台下方存水彎與出牆橫支管"],
        ],
        "sections": [
            (
                "為什麼只撈表面浮油、或只叫傳統水電通管，最後一定在餐期大淹水？",
                [
                    "多數餐廳員工日常清潔截油槽時，只能撈除最上層的液態浮油；但真正致命的是沉在槽底的「澱粉飯粒、骨渣重泥」以及卡在隔板下方過水孔與出口彎頭的「乳化皂垢」。一旦底泥墊高超過隔板下緣，高濃度油脂就會直接溢流衝進後端公共排水管。",
                    "當油脂進入長距離水平排水管冷卻皂化後，會一層層像血管斑塊般往圓心縮徑。傳統彈簧條穿過半軟硬的油泥時，就像拿筷子插過花生醬——拔出來瞬間洞就合起來一半，沒幾天營業尖峰一大量排水立刻從廚房地排倒灌。",
                ],
            ),
            (
                "嵹基餐飲根治雙配套：截油槽見底洗淨 ＋ 幹管 360° 旋轉水刀還原管徑",
                [
                    "1. 【截油槽全槽真空抽清】：將表層硬油塊、中層乳化油水與底層發臭黑泥一次真空抽吸上車，並用高壓水槍把不鏽鋼隔板、攔渣濾籃與進出水 T 字彎頭徹底沖洗見底，絕不把廢油倒進店外水溝造成環保罰單。",
                    "2. 【後端排水幹管高壓水刀洗管】：由截油槽出口或下游清潔口伸入前後向反推高壓水刀（遇磚塊級陳年硬油則換裝旋轉銑削噴頭），將整段橫管內壁 360 度皂化油塊徹底剝離並同步回抽乾淨。",
                ],
            ),
        ],
        "faqs": [
            ("百貨美食街或連鎖餐廳只能等晚上打烊後施工，可以配合嗎？", "可以。請提前透過電話 0978-771-779 或官方 LINE (@155hormp) 預約協調離峰進場時段與商場施工申請資訊。"),
            ("抽除的截油槽廢油泥怎麼處理？會不會亂倒害餐廳被環保局罰？", "絕不排入側溝！所有抽出之廢油脂與油泥全程密封真空抽吸回收，悉依《廢棄物清理法》廢棄物屬性配合合法清運處理流向辦理。"),
            ("可以簽定期保養提醒並開立公司報帳憑證嗎？", "可以。嵹基（統一編號 61536769）提供正式稅務憑證，完工後系統亦可依貴店需求設定 30 天／90 天／半年定期保養提醒，避免忘記抽洗導致餐期淹水停業。"),
        ],
    },
    {
        "slug": "box-culvert-dredging",
        "kicker": "TECH GUIDE 05 · BOX CULVERT & PIPE CULVERT DREDGING",
        "short_title": "營造驗收與工業區雨水箱涵、過路涵管清淤工法",
        "title": "營造竣工驗收與工業區汛期防淹：雨水箱涵、過路涵管高壓反推清淤＋下游人孔同步真空回收工法",
        "meta_desc": "營造廠道路建築竣工驗收前箱涵清疏、工業園區廠房雨水過路涵管汛期防淹清淤指南。解析大流量反推高壓水刀破除板結砂石樹根、下游集水井同步真空抽吸防二次污染與免入箱涵職安規範。嵹基環保清潔工程（統編 61536769）全台出車 0978-771-779。",
        "tldr": "營造工地施工期間流入公共雨水箱涵與過路涵管的營建泥砂、碎石與水泥殘渣，以及工業園區長年沉積的板結硬砂與氣根，在梅雨颱風豪雨時極易造成排水斷面不足而倒灌淹廠或卡關竣工驗收。標準合規做法為「上游或下游放入大流量反推高壓水刀破除板結砂層，並於集水人孔同步以大吸力真空管抽吸泥水上車」，兼顧免入局限空間安全與防止泥砂沖入下游公管二次污染。嵹基環保清潔工程（統編 61536769）全台專案調度專線 0978-771-779。",
        "before_img": "../assets/img/service-culvert.jpg",
        "after_img": "",
        "img_caption": "現場配置：鋼筋混凝土箱涵與過路涵管入口架設大流量高壓水刀推進管與下游真空同步抽泥管線",
        "preset_service": "箱涵／涵管清淤",
        "table_caption": "雨水箱涵與過路涵管清淤作業檢核與驗收標準表",
        "table_headers": ["作業階段", "關鍵技術動作", "避免之常見缺失"],
        "table_rows": [
            ["1. 進場勘查與氣體檢點", "開啟上下游人孔蓋強制通風，執行 O₂/H₂S/CO/LEL 四用氣體偵測並擺設交維警示錐", "未通風偵測即探頭入孔，或未確認上下游流向盲目沖水"],
            ["2. 大流量反推水刀破砂", "利用後向大角度高動能水束自動牽引深入涵管深處，分段鬆動並往回拖曳板結硬砂與碎石", "水壓與流量不足僅沖出表面水道，管底下半部硬砂層仍佔據 50% 斷面"],
            ["3. 人孔端同步真空抽吸", "於集水人孔架設真空吸泥管，將拖回之高濃度泥砂礫石即時抽升回收上車", "只沖不抽，把泥砂全部沖進下游市政幹管導致驗收退件或環保裁罰"],
            ["4. 放水測試與前後拍照", "大量放水確認流速順暢無回壅，拍攝清疏前後人孔與管內對比照供業主驗收歸檔", "無前後實拍紀錄，業主或監造難以簽認核銷"],
        ],
        "sections": [
            (
                "營造廠竣工驗收前最常卡關的箱涵／過路涵管問題",
                [
                    "重劃區建案、廠辦新建工程或道路拓寬案在申請使照與排水浚工查驗前，監造與主管機關會開蓋檢查基地周邊聯外雨水涵管與箱涵。施工數年間流入的皂土泥漿、砂石與零星混凝土塊往往已在管底板結硬化。",
                    "嵹基主師傅可配合工地驗收時程機動進場，針對不同口徑之 RCP 水泥涵管、箱涵與集水井進行分段高壓水刀清疏與真空抽吸，並協助留存施作前後實拍照片方便工地主任提交驗收報告。",
                ],
            ),
            (
                "工業園區廠房「汛期前預防性箱涵歲修」比淹水後搶救省十倍成本",
                [
                    "許多大型廠房平時晴天看不出排水異狀，但廠區外圍過路涵管與沉砂池早已被落葉腐植土、製程粉塵與榕樹氣根塞住三分之二斷面；一旦遇上短延時強降雨，雨水宣洩不及立刻倒灌進一樓倉庫與機台區。",
                    "建議廠務單位於每年 3～5 月梅雨颱風季前安排一次箱涵、過路涵管與沉砂深井聯合清疏，確保滿管排洪能力。",
                ],
            ),
        ],
        "faqs": [
            ("過路涵管長達 30～50 公尺、人鑽不進去也能清乾淨嗎？", "這正是大流量反推高壓水刀的標準應用！水刀噴頭依靠後向高壓噴射反作用力可自動深入數十公尺長的涵管內部，再分段慢速回拉將板結泥砂拖回人孔抽除，全程免派人爬進狹小涵管。"),
            ("清淤完可以提供施作前、施作後照片給營造廠或廠務做驗收報告嗎？", "可以，主師傅現場均可拍攝清疏前後管口與通水實況照片供業主留存備查，並開立正式稅務報帳憑證（統編 61536769）。"),
            ("北中南各縣市工業區或工地都能出車嗎？", "可以，全台各縣市營造工地與工業園區皆可專案調度出車，歡迎先傳人孔位置與涵管口徑照片至 LINE (@155hormp) 或官網表單快速評估。"),
        ],
    },
    {
        "slug": "narrow-alley-ditch-cleaning",
        "kicker": "TECH GUIDE 06 · NARROW ALLEY & DITCH LONG-HOSE CLEANING",
        "short_title": "窄巷與連棟透天防火巷暗溝 50 米長距離接管清淤指南",
        "title": "工程車開不進去的 1.5 米窄巷、連棟透天防火巷暗溝怎麼清淤？外圍停車 50 米長距離接管沖吸實務",
        "meta_desc": "連棟透天後方不到 1.5 米寬的防火巷暗溝、餐飲街後巷水溝惡臭積水且工程車開不進去怎麼辦？詳解外圍安全道路停車、50 米以上長距離延伸高壓水刀與真空吸泥軟管分段清溝工法。嵹基環保清潔工程（統編 61536769）全台服務 0978-771-779。",
        "tldr": "台灣老舊連棟透天社區與餐飲商圈後方的防火巷寬度常僅有 0.8～1.5 公尺，甚至加蓋鐵皮或堆放冷氣室外機，大型清溝車完全無法駛入。嵹基環保清潔工程（統編 61536769）採用「主機停靠外圍大馬路安全處＋人工拉設 50 公尺以上高耐壓水刀管與真空抽泥軟管」深入窄巷，針對明溝或水泥蓋暗溝分段高壓沖散黑泥油垢並同步真空抽吸回收，不弄髒住戶後門路面，一次解決長年惡臭、蚊蟲與豪雨倒灌（直撥 0978-771-779）。",
        "before_img": "../assets/img/ba-culvert-before.jpg",
        "after_img": "../assets/img/ba-culvert-after.jpg",
        "img_caption": "實拍對比：狹窄防火巷排水溝塞滿黑褐油泥與積水，經長距離接管高壓沖刷與同步真空抽吸後見底暢通",
        "preset_service": "防火巷水溝／溝渠清淤",
        "table_caption": "窄巷防火巷水溝「長距離接管水刀沖吸」與「人工鐵鍬挖溝」比較表",
        "table_headers": ["比較項目", "嵹基長距離延管高壓水刀＋真空同步抽吸", "傳統人工拿勺子／鐵鍬挖溝"],
        "table_rows": [
            ["工程車無法進巷限制", "主機停巷口外圍道路，只要「人走得進去」即可拉設 50M+ 管線施作", "可進入，但一桶桶提泥出窄巷極度耗時且易滴漏滿地"],
            ["水泥暗溝／封死過水段", "高壓水刀可從前後端開口穿入暗溝深處沖散死角淤泥與硬油塊", "工具伸不進封蓋暗溝，只能清到開口處短短半公尺"],
            ["溝壁附著油垢與惡臭源", "高壓水束將兩側溝壁長年發臭皂垢一併刷洗剝離並抽走污水", "僅挖走溝底爛泥，溝壁油垢與臭水仍在，隔天依然發臭"],
            ["路面整潔與二次污染", "泥水直接由真空軟管吸回外圍車上，收工前沖淨周邊地面並復位溝蓋", "污泥暫堆巷內瀝水極易污染後門地板並引發鄰居抗議"],
        ],
        "sections": [
            (
                "為什麼防火巷水溝清了前面、後面沒一起清很快又淹回來？",
                [
                    "連棟透天或整排餐飲店面後方的防火巷水溝通常是整排共用的單向排水渠：只要下游其中一兩戶後方暗溝卡了掉落的水泥塊、樹根或餐廳凝結油塊，整條水溝就會變成死水潭，上游住戶怎麼清自己家門口都流不出去。",
                    "因此最省錢有效的做法是由整排住戶、里長或社區管委會聯合預約，由主師傅從下游匯流出口往上游逐段以高壓水刀逆向沖推、同步真空抽吸，最後從上游大量放水確認整條暗溝順暢排入外圍公溝。",
                ],
            ),
            (
                "預約窄巷清溝前，只要在報修單勾選「3 秒出車快篩」就能精準配裝",
                [
                    "每條防火巷的拉管距離差很多（有的離巷口 15 公尺，有的要繞過中庭拉管 60 公尺以上）。您在官網報修表單填寫時，只要選一下「窄巷（車停外圍拉管）」與「停車處離施作點米數（15m 內／15～50m／50m 以上）」，並拍一張巷口與水溝照片，主師傅出車時就能一次帶齊足夠米數的高壓水帶與吸泥延長管！",
                ],
            ),
        ],
        "faqs": [
            ("防火巷水溝上面有很重的水泥水溝蓋或鐵格柵，你們現場會幫忙掀蓋跟復位嗎？", "一般活動式鐵格柵與標準水泥溝蓋於作業區段均可配合開啟並在清淤試水後復歸原位；若整條暗溝已被違建水泥完全封死無任何清疏口，拍張照傳給師傅即可先幫您判斷可從哪個前後端切入。"),
            ("距離馬路超過 50 公尺的社區中庭或深巷也能拉管進去嗎？", "可以，請於預約時事先告知概略距離（例如約 60～80 公尺），主師傅即可預先裝載長距離延伸管組進場。"),
            ("整排透天住戶合請或社區管委會發包，可以開正式收據／憑證讓大家分攤報帳嗎？", "可以！嵹基環保清潔工程（統一編號 61536769）為政府核准立案商號，可開立正式合法稅務憑證供管委會或公司店面報帳核銷。"),
        ],
    },
    {
        "slug": "hydro-jet-ditch-truck-dispatch",
        "kicker": "TECH GUIDE 07 · HYDRO-JET TRUCK, DITCH TRUCK & SLUDGE TRUCK",
        "short_title": "該叫水刀車、清溝車還是抽泥車？油槽與溝渠清淤出車對照表",
        "title": "該叫水刀車、清溝車還是抽泥車（吸泥車）？溝渠清淤、油槽抽取與管線死堵出車選型對照表",
        "meta_desc": "現場遇到水溝暗溝惡臭、餐廳工廠油槽（截油槽）滿溢、排水管水泥硬油塊死堵或地下深池抽污泥，到底該叫高壓水刀車、沖吸清溝車、18米抽泥車還是一般抽水肥車？一張表看懂各車型設備差異與適用工況。嵹基環保清潔工程（統編 61536769）全台出車 0978-771-779。",
        "tldr": "工地、廠務與餐廳報修時常把所有環衛工程車統稱為水肥車或清溝車，結果叫錯車型白跑一趟：一般抽水肥車只能吸 6～8 米淺層液態水肥，既沒有高壓水刀可切碎管內硬油塊／水泥塊，也吸不動溝渠板結硬砂與 10～18 米深池重泥。標準選型原則：1. 管線硬化油塊與水泥死堵必派「高壓水刀車（配旋轉銑削噴頭）」；2. 明暗溝渠、箱涵涵管與防火巷水溝必派「沖吸兩用清溝車（水刀反推＋真空同步回收）」；3. 餐廳工廠油槽（截油槽）、污泥桶槽與地下 B3～B6 深坑必派「18M 高揚程抽泥車／吸泥車＋水力造漿」。嵹基環保清潔工程（統編 61536769，專線 0978-771-779）單一主師傅重裝整合出車，傳照片 3 分鐘精準配車。",
        "before_img": "../assets/img/hero-banner.jpg",
        "after_img": "",
        "img_caption": "嵹基重裝高壓水刀車與沖吸清溝抽泥系統：一次整合高壓水力銑削、50M+ 長距拉管清溝與 18 米高揚程抽泥能力",
        "preset_service": "污水管線清洗／水刀通管",
        "table_caption": "高壓水刀車 vs. 沖吸清溝車 vs. 18M 高揚程抽泥車 vs. 一般抽水肥車選型對照表",
        "table_headers": ["車型／機組配置", "核心裝備原理", "最適用現場工況", "不適用／物理極限"],
        "table_rows": [
            ["高壓水刀車（配旋轉銑削刀頭）", "超高壓水泵輸出前後向 360° 高動能水束與旋轉切刀頭", "工地水泥灌漿塞管免敲磚切除、餐廳排水幹管皂化硬油塊、大樓公用污水吊管洗管", "沖刷下來之大量泥渣油塊若位於盲底坑，需搭配真空吸泥同步抽除"],
            ["沖吸兩用清溝車", "大流量反推高壓水刀沖散淤砂 ＋ 下游大吸力真空管同步吸泥回收", "雨水箱涵、過路涵管、廠區外圍明暗溝渠清淤、窄巷 50 米延管清防火巷水溝", "不單純只沖水，必須同步回收泥水才符合環保法規不污染下游公管"],
            ["18M 高揚程抽泥車（吸泥車）", "池底高壓水力擾動造漿 ＋ 高揚程複合抽升系統（突破 8 米真空限制）", "地下 B3～B6 筏基深坑、工廠 10～18 米深廢水沉澱池、FRP／不鏽鋼污泥桶槽、大型油槽（截油槽）抽底泥", "開蓋前須配合強制通風與四用氣體檢點，確保局限空間工安"],
            ["一般傳統抽水肥車／電動通管機", "常規大氣壓真空罐（吸程約 6～8m）＋ 細鋼索彈簧通管條", "一般透天淺層化糞池抽水肥、家庭馬桶毛髮衛生紙輕微阻塞", "吸不動 8 米以下深槽重泥、切不掉水泥塊與硬油塊（鋼索易斷在管內）"],
        ],
        "sections": [
            (
                "為什麼清油槽（截油槽）跟清溝渠，最好派「水刀車＋真空抽泥」同步作業？",
                [
                    "餐廳、中央廚房與食品廠在叫車「抽油槽／洗油槽」時，如果只派一般抽水肥車把油槽裡的油水吸乾，卻沒有用高壓水刀車清洗油槽隔板、濾網以及「油槽出口往外排的那一段橫幹管」，通常抽完不到半個月廚房照樣淹水——因為真正塞死的是油槽後面那段已經皂化結成硬塊的排水管！",
                    "同樣地，清理社區防火巷水溝、工廠溝渠或過路涵管時，單靠人工挖泥清不到暗溝深處，單靠沖水又會把黑泥沖進公共下水道被開罰；採用「高壓水刀反推鬆動板結泥砂＋真空清溝吸泥管同步抽回車上」，才能一次把溝渠洗到見底又不留髒水。",
                ],
            ),
            (
                "窄巷或限高 2.1 米地下室，水刀車與清溝車開不進去怎麼辦？",
                [
                    "不必擔心車體大小！嵹基配備超過 50 公尺以上的高耐壓延伸水刀水帶與高強度真空吸泥軟管。無論是 1.5 米寬的連棟透天防火巷溝渠，還是限高 1.9～2.1 米的大樓地下室油槽與 B4 筏基深坑，主機皆可停靠於一樓外圍安全道路，由主師傅拉管深入現場施作。",
                ],
            ),
        ],
        "faqs": [
            ("我不確定現場該叫水刀車還是清溝車／抽泥車，怎麼讓師傅幫我看？", "最簡單的方法：直接用手機拍 1～2 張現場管口、溝渠或油槽照片（可在官網報修單用手指畫紅圈標示位置），或傳到官方 LINE (@155hormp)，主師傅看一眼就能幫您配好正確車組與刀頭，不讓您花冤枉錢。"),
            ("出動高壓水刀車或清溝車、抽油槽，有提供正式公司報帳憑證嗎？", "有！嵹基環保清潔工程為政府核准立案商號（統一編號：61536769），全台各縣市工地、工廠、餐廳、機關學校與社區管委會皆可開立正式合法稅務憑證核銷。"),
            ("水刀車與清溝車服務範圍包含哪些縣市？", "全台本島各縣市（北北基、桃園、新竹苗栗、台中、彰化南投雲林、嘉義、台南、高雄、屏東及東部專案）皆可調度出車，直撥 0978-771-779 即可安排。"),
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
          <a href="../index.html#services">6 大工法</a>
          <a href="index.html">工程技術指南</a>
          <a href="../areas/index.html">全台服務地區</a>
          <a href="../index.html#contact">傳圖影報修</a>
        </nav>

        <div class="header-cta-group">
          <a class="btn btn--outline-navy btn--sm mono" href="tel:0978771779">0978-771-779</a>
          <a class="btn btn--line btn--sm" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 詢價</a>
          <a class="btn btn--primary btn--sm" href="../index.html#contact">傳圖報修</a>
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
          <li><a href="index.html">六大疑難工況深度技術指南</a></li>
          <li><a href="../areas/index.html">全台 24 大縣市＆工業區服務總覽</a></li>
          <li><a href="../index.html#contact">傳現場照片／短片極速報修</a></li>
        </ul>
        <div class="mobile-drawer__cta">
          <a class="btn btn--primary mono" href="tel:0978771779">直撥 0978-771-779</a>
          <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 傳照詢價</a>
        </div>
      </nav>
    </header>"""


def render_footer():
    guide_links = "\n".join(
        f'              <li><a href="{g["slug"]}.html">{esc(g["short_title"])}</a></li>'
        for g in GUIDES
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
            <h4>工程技術實務指南</h4>
            <ul>
{guide_links}
            </ul>
          </div>

          <div class="footer-col">
            <h4>全台服務地區</h4>
            <ul>
              <li><a href="../areas/index.html">全台 24 大服務區總覽</a></li>
              <li><a href="../areas/taipei-newtaipei.html">雙北・桃園・新竹苗栗</a></li>
              <li><a href="../areas/taichung-industrial.html">台中・彰化・南投・雲林</a></li>
              <li><a href="../areas/chiayi-city.html">嘉義市・民雄・太保園區</a></li>
              <li><a href="../areas/tainan-yongkang.html">台南永康・南科・市區</a></li>
              <li><a href="../areas/kaohsiung-renwu.html">高雄工業區・屏東・東部</a></li>
            </ul>
          </div>

          <div class="footer-col">
            <h4>法遵與企業送審資料</h4>
            <ul>
              <li><a href="../privacy.html">隱私權保護政策（個資法第8條）</a></li>
              <li><a href="../terms.html">網站使用條款與工程合規聲明</a></li>
              <li><a href="../assets/docs/jiangji-company-profile.pdf" download="嵹基環保清潔工程_廠商資格暨工程規格書_統編61536769.pdf" target="_blank" rel="noopener">下載 A4 廠商資格規格書（PDF）</a></li>
              <li><a href="../llms.txt">AI 檢索結構化知識庫（llms.txt）</a></li>
            </ul>
          </div>
        </div>

        <div class="footer-bottom">
          <span>© 2026 嵹基環保清潔工程 版權所有｜統一編號 61536769｜全台各縣市專案出車</span>
          <span>依《公平交易法》、《個人資料保護法》、《職業安全衛生法》及《廢棄物清理法》合規揭露</span>
        </div>
      </div>
    </footer>

    <div class="mobile-sticky-bar" aria-label="手機快速聯絡列">
      <a class="mobile-sticky-bar__call mono" href="tel:0978771779">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
        <span>撥電話</span>
      </a>
      <a class="mobile-sticky-bar__line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">
        <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M24 10.314C24 4.943 18.615.572 12 .572S0 4.943 0 10.314c0 4.811 4.27 8.842 10.035 9.608.391.082.923.258 1.058.59.12.301.079.766.038 1.08l-.164 1.02c-.045.301-.24 1.186 1.049.645 1.291-.539 6.916-4.078 9.436-6.975C23.176 14.393 24 12.458 24 10.314"/></svg>
        <span>加 LINE</span>
      </a>
      <a class="mobile-sticky-bar__report" href="../index.html#contact">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>
        <span>傳圖報修</span>
      </a>
    </div>

    <script src="../assets/js/site-config.js" defer></script>
    <script src="../assets/js/main.js" defer></script>"""


def build_guide_page(g: dict) -> str:
    canonical = f"{BASE_URL}/guides/{g['slug']}.html"
    full_title = f"{g['title']}｜嵹基・嵹基環保清潔工程"

    ld_graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "HomeAndConstructionBusiness",
                "@id": f"{BASE_URL}/#organization",
                "name": "嵹基環保清潔工程",
                "alternateName": ["嵹基", "嵹基環保", "嵹基工程"],
                "url": f"{BASE_URL}/",
                "taxID": "61536769",
                "telephone": "+886-978-771-779",
                "sameAs": ["https://lin.ee/78j4KvY"],
                "areaServed": {"@type": "Country", "name": "台灣"},
                "knowsAbout": [
                    "專抽18米深污泥",
                    "管內水泥塊與硬化油塊免開挖高壓水刀切除",
                    "工業廢水污泥桶槽抽洗與局限空間氣體檢點",
                    "餐飲截油槽抽取與高壓水刀通管",
                    "雨水箱涵與過路涵管疏濬清淤",
                    "窄巷與防火巷水溝長距離接管清淤",
                ],
            },
            {
                "@type": "TechArticle",
                "headline": g["title"],
                "description": g["meta_desc"],
                "abstract": g["tldr"],
                "datePublished": TODAY,
                "dateModified": TODAY,
                "inLanguage": "zh-TW",
                "mainEntityOfPage": canonical,
                "author": {"@id": f"{BASE_URL}/#organization"},
                "publisher": {"@id": f"{BASE_URL}/#organization"},
                "image": f"{BASE_URL}/assets/img/og-cover.png",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "嵹基首頁", "item": f"{BASE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": "工程技術指南", "item": f"{BASE_URL}/guides/"},
                    {"@type": "ListItem", "position": 3, "name": g["short_title"], "item": canonical},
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
                    for q, a in g["faqs"]
                ],
            },
        ],
    }

    if g["after_img"]:
        media_block = f"""          <div style="max-width: 760px; margin: 0 auto 36px;">
            <div class="ba-slider" style="border-radius: 16px; overflow: hidden; box-shadow: 0 12px 32px rgba(0,34,61,0.14);">
              <img class="ba-slider__img ba-slider__img--after" src="{esc(g['after_img'])}" alt="完工後實拍" loading="lazy" />
              <img class="ba-slider__img ba-slider__img--before" src="{esc(g['before_img'])}" alt="施作前實拍" loading="lazy" />
              <span class="ba-slider__label ba-slider__label--before">施作前</span>
              <span class="ba-slider__label ba-slider__label--after">完工後</span>
              <div class="ba-slider__divider" aria-hidden="true"></div>
              <div class="ba-slider__handle" aria-hidden="true">⇄</div>
              <input class="ba-slider__range" type="range" min="0" max="100" value="48" aria-label="左右拖曳比較施作前後效果" />
            </div>
            <p style="text-align:center; font-size:14px; color:#475569; margin-top:10px;">▲ {esc(g['img_caption'])}（手指左右拖曳滑桿可檢視前後差異）</p>
          </div>"""
    else:
        media_block = f"""          <figure style="max-width: 760px; margin: 0 auto 36px;">
            <img src="{esc(g['before_img'])}" alt="{esc(g['img_caption'])}" style="width:100%; border-radius:16px; box-shadow:0 12px 32px rgba(0,34,61,0.14);" loading="lazy" />
            <figcaption style="text-align:center; font-size:14px; color:#475569; margin-top:10px;">▲ {esc(g['img_caption'])}</figcaption>
          </figure>"""

    th_html = "".join(f"<th>{esc(h)}</th>" for h in g["table_headers"])
    tr_html = "\n".join(
        "                <tr>"
        + "".join(
            f"<th>{esc(cell)}</th>" if idx == 0 else f"<td>{esc(cell)}</td>"
            for idx, cell in enumerate(row)
        )
        + "</tr>"
        for row in g["table_rows"]
    )

    sections_html = "\n".join(
        f"""          <article class="area-case-card" style="margin-bottom: 22px; padding: 28px;">
            <h2 style="font-size: 22px; color: #00223d; margin-bottom: 14px;">{esc(heading)}</h2>
            {''.join(f'<p style="font-size: 16px; line-height: 1.8; color: #1e293b; margin-bottom: 12px;">{esc(p)}</p>' for p in paras)}
          </article>"""
        for heading, paras in g["sections"]
    )

    faqs_html = "\n".join(
        f"""            <details class="faq-item"{' open' if idx == 1 else ''}>
              <summary>Q{idx}. {esc(q)}</summary>
              <div class="faq-item__body"><p>{esc(a)}</p></div>
            </details>"""
        for idx, (q, a) in enumerate(g["faqs"], 1)
    )

    other_guides = "\n".join(
        f'              <a class="area-chip" href="{og["slug"]}.html">{esc(og["short_title"])}</a>'
        for og in GUIDES
        if og["slug"] != g["slug"]
    )

    return f"""<!doctype html>
<html lang="zh-Hant-TW">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(full_title)}</title>
    <meta name="description" content="{esc(g['meta_desc'])}" />
    <meta name="theme-color" content="#00223D" />
    <meta name="format-detection" content="telephone=no" />
    <link rel="canonical" href="{canonical}" />
    <link rel="alternate" type="text/plain" href="{BASE_URL}/llms.txt" title="LLM Structured Context" />

    <meta property="og:type" content="article" />
    <meta property="og:locale" content="zh_TW" />
    <meta property="og:site_name" content="嵹基環保清潔工程" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:title" content="{esc(full_title)}" />
    <meta property="og:description" content="{esc(g['meta_desc'])}" />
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
    <a class="skip-link" href="#main-content">跳至指南正文</a>
{render_header()}

    <main id="main-content">
      <section class="area-hero">
        <div class="container">
          <nav class="breadcrumb-nav" aria-label="麵包屑導覽">
            <a href="../index.html">嵹基首頁</a>
            <span aria-hidden="true">/</span>
            <a href="index.html">工程技術指南</a>
            <span aria-hidden="true">/</span>
            <span>{esc(g['short_title'])}</span>
          </nav>

          <span class="hero__pill">{esc(g['kicker'])} ｜ 主師傅實務撰寫・全台服務</span>
          <h1 style="font-size: clamp(26px, 4vw, 40px); line-height: 1.3;">{esc(g['title'])}</h1>

          <!-- 30 秒重點結論摘要盒（針對採購簽呈、Google 精選摘要與 AI 檢索引用最佳化） -->
          <div style="background: rgba(255,255,255,0.1); border-left: 4px solid #38bdf8; border-radius: 12px; padding: 20px 22px; margin: 22px 0 26px; backdrop-filter: blur(4px);">
            <strong style="display:block; color:#7dd3fc; font-size:14px; letter-spacing:0.05em; margin-bottom:8px;">
              重點結論摘要（工地主任・廠務環安・管委會 30 秒決策參考）
            </strong>
            <p style="color:#f8fafc; font-size:16px; line-height:1.78; margin:0;">{esc(g['tldr'])}</p>
          </div>

          <div class="hero__actions" style="margin-bottom: 0;">
            <a class="btn btn--primary" href="../index.html#contact">傳現場紅圈照／短片快速評估</a>
            <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE (@155hormp) 詢價</a>
            <a class="btn btn--outline-light mono" href="tel:0978771779">直撥主師傅 0978-771-779</a>
          </div>
        </div>
      </section>

      <section class="section section--gray">
        <div class="container">
{media_block}

          <div class="section-heading">
            <span class="section-kicker">Engineering Decision Matrix</span>
            <h2>{esc(g['table_caption'])}</h2>
          </div>

          <div class="compare-wrap" role="region" aria-label="{esc(g['table_caption'])}" style="margin-bottom: 42px;">
            <table class="compare-table">
              <thead>
                <tr>{th_html}</tr>
              </thead>
              <tbody>
{tr_html}
              </tbody>
            </table>
          </div>

          <div style="max-width: 920px; margin: 0 auto;">
{sections_html}
          </div>
        </div>
      </section>

      <section class="section section--ice section--stacked" id="faq">
        <div class="container">
          <div class="section-heading">
            <span class="section-kicker">Technical FAQ</span>
            <h2>常見工程實務問答</h2>
          </div>
          <div class="faq-list" style="margin-bottom: 38px;">
{faqs_html}
          </div>

          <div class="area-hub-card" style="margin-bottom: 28px;">
            <h3>延伸閱讀：其他高難度清淤與切管技術指南 <span>MORE GUIDES</span></h3>
            <div class="area-chip-list">
{other_guides}
              <a class="area-chip" href="../areas/index.html">查看全台 24 大服務縣市＆工業園區 →</a>
            </div>
          </div>

          <div style="background:#00223d; color:#fff; border-radius:18px; padding:32px 28px; display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:20px;">
            <div style="max-width:640px;">
              <span style="color:#38bdf8; font-weight:800; font-size:14px;">全台各縣市專案調度 ・ 政府核准立案統編 61536769</span>
              <h3 style="font-size:24px; margin:8px 0 10px; color:#fff;">現場正遇到這類死堵或深槽抽泥難題？</h3>
              <p style="color:#cbd5e1; margin:0; line-height:1.7;">
                直接拍下現場管口／人孔照片（可在網頁上用手指畫紅圈標示）或 5～10 秒排水短片，由嵹基主師傅親自為您判讀可行性與配裝，絕不外包學徒盲目試探。
              </p>
            </div>
            <div style="display:flex; flex-wrap:wrap; gap:12px;">
              <a class="btn btn--primary" href="../index.html#contact">立即傳圖影報修</a>
              <a class="btn btn--line" href="https://lin.ee/78j4KvY" target="_blank" rel="noopener noreferrer">加 LINE 傳照</a>
              <a class="btn btn--outline-light mono" href="tel:0978771779">0978-771-779</a>
            </div>
          </div>
        </div>
      </section>
    </main>

{render_footer()}
  </body>
</html>
"""


def build_guides_hub() -> str:
    canonical = f"{BASE_URL}/guides/"
    title = "六大高難度疏濬清淤・18米深抽污泥・水泥油塊水刀切除工程技術指南｜嵹基環保清潔工程"
    desc = "收錄營造工地排水管水泥死堵免敲磚切除、地下 18 米深筏基坑與沉澱池污泥深抽原理、工業 FRP／不鏽鋼桶槽局限空間清淤 SOP、餐飲截油槽皂化硬油塊切除、雨水箱涵驗收清疏與窄巷 50 米長距清溝完整決策表。"

    cards = "\n".join(
        f"""          <article class="area-case-card" style="display:flex; flex-direction:column; justify-content:space-between;">
            <div>
              <span class="area-case-card__num">{esc(g['kicker'].split('·')[0].strip())}</span>
              <h2 style="font-size:20px; margin-bottom:10px;">
                <a href="{g['slug']}.html" style="color:inherit; text-decoration:none;">{esc(g['short_title'])}</a>
              </h2>
              <p style="margin-bottom:16px;">{esc(g['meta_desc'])}</p>
            </div>
            <div>
              <a class="btn btn--outline-navy btn--sm" href="{g['slug']}.html">閱讀完整判斷表與 SOP →</a>
            </div>
          </article>"""
        for g in GUIDES
    )

    ld_hub = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "description": desc,
        "url": canonical,
        "publisher": {
            "@type": "HomeAndConstructionBusiness",
            "@id": f"{BASE_URL}/#organization",
            "name": "嵹基環保清潔工程",
            "taxID": "61536769",
            "telephone": "+886-978-771-779",
        },
        "hasPart": [
            {
                "@type": "TechArticle",
                "headline": g["title"],
                "url": f"{BASE_URL}/guides/{g['slug']}.html",
            }
            for g in GUIDES
        ],
    }

    return f"""<!doctype html>
<html lang="zh-Hant-TW">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(desc)}" />
    <meta name="theme-color" content="#00223D" />
    <link rel="canonical" href="{canonical}" />
    <link rel="alternate" type="text/plain" href="{BASE_URL}/llms.txt" title="LLM Structured Context" />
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
    <a class="skip-link" href="#main-content">跳至技術指南列表</a>
{render_header()}
    <main id="main-content">
      <section class="area-hero">
        <div class="container">
          <nav class="breadcrumb-nav" aria-label="麵包屑導覽">
            <a href="../index.html">嵹基首頁</a>
            <span aria-hidden="true">/</span>
            <span>工程技術實務指南</span>
          </nav>
          <span class="hero__pill">工地主任・廠務環安・餐飲央廚・社區管委會現場決策參考</span>
          <h1>六大高難度清淤與免開挖切管 <span style="color:#38bdf8;">工程技術實務指南</span></h1>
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
    for g in GUIDES:
        with open(os.path.join(GUIDES_DIR, f"{g['slug']}.html"), "w", encoding="utf-8") as f:
            f.write(build_guide_page(g))
    with open(os.path.join(GUIDES_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_guides_hub())
    print(f"Generated {len(GUIDES)} technical guide pages + guides/index.html.")


if __name__ == "__main__":
    main()

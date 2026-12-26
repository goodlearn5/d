/**
 * 嵹基環保清潔工程 — 全站共用設定與常數（網域切換／Supabase 雲端端點單一來源）
 * 日後購買正式網域（如 .tw / .com.tw）時，僅需修改下方 baseUrl 並執行 scripts/generate_area_pages.py 即可全站更新。
 */
(function (global) {
  "use strict";

  var defaultBaseUrl = "https://www.xn--ruqq1ruueomay97dpzbl8pr7k.com";
  if (
    typeof window !== "undefined" &&
    window.location &&
    window.location.hostname === "goodlearn5.github.io"
  ) {
    defaultBaseUrl = "https://goodlearn5.github.io/d";
  }

  var SITE_CONFIG = {
    baseUrl: defaultBaseUrl,
    displayDomain: "www.嵹基環保清潔工程.com",
    companyName: "嵹基環保清潔工程",
    taxId: "61536769",
    phoneRaw: "0978771779",
    phoneFormatted: "0978-771-779",
    lineUrl: "https://lin.ee/78j4KvY",
    lineId: "@155hormp",
    specPdfPath: "assets/docs/jiangji-company-profile.pdf",

    // Supabase 雲端資料庫、儲存空間與 Edge Function
    supabaseUrl: "https://hvqtalqitgjpxikavmry.supabase.co",
    supabasePublishableKey: "sb_publishable_3YUhhsvBZ398YpKHGaJccA_1meTtDgH",
    dispatchApiUrl: "https://hvqtalqitgjpxikavmry.supabase.co/functions/v1/dispatch-api",
    vapidPublicKey:
      "BMECN6P5yq3DM0nBAW2f19V1-Izjhu9hxNGR8IawW-3NEhX96K_hdoRFHRO02t6mQYwrW9eXbWENytEPLFhAhrs",
    orderMediaBucket: "order-media",
    portfolioMediaBucket: "portfolio-media",
    adminFallbackEmail: "admin@jiangji-eng.com",

    // 自動背景信件通知備援
    formSubmitAjaxUrl: "https://formsubmit.co/ajax/love1981700305@gmail.com",

    // 媒體上傳限制（已升級至 50 MB 支援 iPhone 原況高畫質短片 + 斷線自動重試）
    maxPhotos: 3,
    maxPhotoEdgePx: 1280,
    photoJpegQuality: 0.82,
    maxVideoBytes: 50 * 1024 * 1024, // 50 MB
    maxVideoDurationSec: 30, // 建議 5~15 秒，寬容上限 30 秒

    noticeStorageKey: "jiangji_notice_dismissed_v2",

    symptomOptions: [
      "地排／馬桶冒氣泡咕嚕聲",
      "樓上用水・一樓或低處反水",
      "灌漿／裝潢後完全死堵",
      "下大雨水溝／涵管倒灌積水",
      "截油槽滿溢・油臭反味",
      "深槽底泥一般抽水車抽不動"
    ],

    accessHeightOptions: [
      "平面道路（無車高限制）",
      "地下室／限高 2.1 米內",
      "窄巷（車停巷口拉管）"
    ],

    hoseDistanceOptions: [
      "15 米內（車可停旁邊）",
      "15～50 米（中距離拉管）",
      "50 米以上（長距離拉管）"
    ],

    waterSourceOptions: [
      "現場有自來水",
      "現場無水源"
    ],

    pipeSizeOptions: [
      "約寶特瓶粗（2–3 吋支管）",
      "約碗公大（4–6 吋幹管）",
      "大型箱涵／過路涵管",
      "地下深槽／人孔（8–18 米）",
      "不確定尺寸（請看照片／短片）"
    ],

    serviceItems: [
      "箱涵／涵管清淤",
      "防火巷水溝／溝渠清淤",
      "污水管線清洗／水刀通管",
      "截油槽抽取清洗",
      "桶槽污泥抽取清洗",
      "專抽 18 米深污泥",
      "水泥塊／油塊切除",
      "儲（污）水槽／水池清淤",
      "儲油桶／廢油槽清洗",
      "道路清洗／暗溝沖洗",
      "洗滌塔（水洗塔）水槽清淤",
      "魚塭／畜牧沼氣池／灌溉溝清淤",
      "水管內視鏡／管道CCTV檢測",
      "水濂櫃抽漆渣／熱交換器洗管",
      "停車場／廠房地坪重油污沖洗",
      "其他專案"
    ],

    areas: [
      { slug: "taipei-newtaipei", region: "北部", label: "雙北（台北・新北五股/土城/樹林）" },
      { slug: "taoyuan-industrial", region: "北部", label: "桃園（龜山・中壢・觀音・華亞園區）" },
      { slug: "hsinchu-miaoli", region: "北部", label: "新竹・苗栗（竹科・湖口・竹南園區）" },
      { slug: "taichung-industrial", region: "中部", label: "台中（台中工業區・中科・精密園區）" },
      { slug: "changhua-nantou-yunlin", region: "中部", label: "彰化・南投・雲林（彰濱・南崗・斗六）" },
      { slug: "chiayi-city", region: "嘉義", label: "嘉義市（東區・西區）" },
      { slug: "chiayi-minxiong", region: "嘉義", label: "嘉義民雄・頭橋工業區" },
      { slug: "chiayi-taibao", region: "嘉義", label: "嘉義太保・嘉太・馬稠後" },
      { slug: "chiayi-shuishang", region: "嘉義", label: "嘉義水上・南靖園區" },
      { slug: "chiayi-puzi", region: "嘉義", label: "嘉義朴子・大埔美周邊" },
      { slug: "tainan-yongkang", region: "台南", label: "台南永康・永康科工區" },
      { slug: "tainan-nanke", region: "台南", label: "台南南科（善化・新市・安定）" },
      { slug: "tainan-annan", region: "台南", label: "台南安南・科工區・九份子" },
      { slug: "tainan-downtown", region: "台南", label: "台南市區（東/中西/北/南/安平）" },
      { slug: "tainan-rende", region: "台南", label: "台南仁德・歸仁・沙崙" },
      { slug: "tainan-xinying", region: "台南", label: "台南新營・柳營工業區" },
      { slug: "tainan-guantian", region: "台南", label: "台南官田・麻豆・佳里" },
      { slug: "kaohsiung-renwu", region: "高雄", label: "高雄仁武・大社（仁大工業區）" },
      { slug: "kaohsiung-nanzi", region: "高雄", label: "高雄楠梓・左營（楠梓科園）" },
      { slug: "kaohsiung-gangshan", region: "高雄", label: "高雄岡山・路竹・本洲園區" },
      { slug: "kaohsiung-daliao", region: "高雄", label: "高雄大寮・鳳山（大發/和發）" },
      { slug: "kaohsiung-xiaogang", region: "高雄", label: "高雄小港・前鎮（臨海工業區）" },
      { slug: "kaohsiung-downtown", region: "高雄", label: "高雄市區（三民/苓雅/鼓山等）" },
      { slug: "pingtung-east", region: "屏東・東部", label: "屏東・宜花東（屏南園區・東部專案）" }
    ]
  };

  global.JIANGJI_CONFIG = SITE_CONFIG;
})(window);

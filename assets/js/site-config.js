/**
 * 嵹基環保清潔工程 — 全站共用設定與常數（網域切換／Supabase 雲端端點單一來源）
 * 日後購買正式網域（如 .tw / .com.tw）時，僅需修改下方 baseUrl 並執行 scripts/generate_area_pages.py 即可全站更新。
 */
(function (global) {
  "use strict";

  var SITE_CONFIG = {
    baseUrl: "https://goodlearn5.github.io/d",
    companyName: "嵹基環保清潔工程",
    taxId: "61536769",
    phoneRaw: "0978771779",
    phoneFormatted: "0978-771-779",
    lineUrl: "https://lin.ee/78j4KvY",
    lineId: "@155hormp",

    // Supabase 雲端資料庫與儲存空間（僅使用公開 Publishable Key，嚴格透過 Postgres RLS 保護資料）
    supabaseUrl: "https://hvqtalqitgjpxikavmry.supabase.co",
    supabasePublishableKey: "sb_publishable_3YUhhsvBZ398YpKHGaJccA_1meTtDgH",
    orderMediaBucket: "order-media",
    portfolioMediaBucket: "portfolio-media",
    adminFallbackEmail: "admin@jiangji-eng.com",

    // 自動背景信件通知備援（工單寫入 Supabase 後同步觸發背景通知信，絕不漏單）
    formSubmitAjaxUrl: "https://formsubmit.co/ajax/love1981700305@gmail.com",

    // 媒體上傳限制
    maxPhotos: 3,
    maxPhotoEdgePx: 1280,
    photoJpegQuality: 0.82,
    maxVideoBytes: 25 * 1024 * 1024, // 25 MB
    maxVideoDurationSec: 20, // 建議 5~10 秒，寬容上限 20 秒

    noticeStorageKey: "jiangji_notice_dismissed_v2",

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
      "專抽 18 米深污泥",
      "水泥塊／油塊切除",
      "其他專案"
    ],

    areas: [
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
      { slug: "kaohsiung-downtown", region: "高雄", label: "高雄市區（三民/苓雅/鼓山等）" }
    ]
  };

  global.JIANGJI_CONFIG = SITE_CONFIG;
})(window);

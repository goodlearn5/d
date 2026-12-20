#!/usr/bin/env python3
"""
生成嵹基環保清潔工程 — 一頁式正式 A4 向量 PDF《廠商資格暨工程設備職安合規規格書》
供營造廠工務所、工業區廠務採購、餐飲央廚及社區管委會請購簽呈建檔附件使用。
"""
import os
import subprocess

ROOT = "/Users/lijingyan/Desktop/阿姨"
DOCS_DIR = os.path.join(ROOT, "assets", "docs")
os.makedirs(DOCS_DIR, exist_ok=True)

SVG_PATH = os.path.join(DOCS_DIR, "jiangji-company-profile.svg")
PDF_PATH = os.path.join(DOCS_DIR, "jiangji-company-profile.pdf")

SWIFT_QR = r"""
import Foundation
import CoreImage

let data = "https://lin.ee/78j4KvY".data(using: .utf8)!
let filter = CIFilter(name: "CIQRCodeGenerator")!
filter.setValue(data, forKey: "inputMessage")
filter.setValue("M", forKey: "inputCorrectionLevel")
let img = filter.outputImage!
let ctx = CIContext()
let extent = img.extent
let w = Int(extent.width)
let h = Int(extent.height)
var bitmap = [UInt8](repeating: 0, count: w * h * 4)
ctx.render(img, toBitmap: &bitmap, rowBytes: w * 4, bounds: extent, format: .RGBA8, colorSpace: CGColorSpaceCreateDeviceRGB())
for y in 0..<h {
    var row = ""
    for x in 0..<w {
        let r = bitmap[(y * w + x) * 4]
        row.append(r < 128 ? "1" : "0")
    }
    print(row)
}
"""


def get_qr_svg_rects(x0: float, y0: float, size: float) -> str:
    out = subprocess.check_output(["swift", "-e", SWIFT_QR], text=True).strip().splitlines()
    # CoreImage rows are bottom-up or top-down (QR finder patterns at top-left, top-right, bottom-left)
    # Check orientation: top-left & top-right must have 7x7 finder patterns; if bottom-right has finder, flip Y
    n = len(out)
    # In QR code, top-left, top-right, bottom-left have 1s at corners (after 1px quiet zone)
    # Find tight bounding box of dark modules
    rows = [r.strip() for r in out if r.strip()]
    # Check bottom-right vs top-right after stripping quiet zone
    r_idx = [i for i, r in enumerate(rows) if "1" in r]
    c_idx = [j for j in range(len(rows[0])) if any(rows[i][j] == "1" for i in r_idx)]
    cropped = [rows[i][min(c_idx):max(c_idx) + 1] for i in range(min(r_idx), max(r_idx) + 1)]
    # Top-right corner of QR always has a 7x7 finder square ('1111111'), bottom-right does NOT
    if cropped[0][-7:] != "1111111" and cropped[-1][-7:] == "1111111":
        cropped = list(reversed(cropped))

    m = len(cropped)
    cell = size / m
    rects = []
    for r, line in enumerate(cropped):
        for c, ch in enumerate(line):
            if ch == "1":
                rx = x0 + c * cell
                ry = y0 + r * cell
                rects.append(
                    f'<rect x="{rx:.2f}" y="{ry:.2f}" width="{cell + 0.12:.2f}" height="{cell + 0.12:.2f}" fill="#00223D"/>'
                )
    return "\n    ".join(rects)


def main():
    # A4 portrait at 72 DPI: 595 x 842 pt (using 1190 x 1684 viewBox for razor-sharp layout)
    qr_rects = get_qr_svg_rects(958, 1426, 152)

    svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="595pt" height="842pt" viewBox="0 0 1190 1684">
  <defs>
    <linearGradient id="headGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00182E"/>
      <stop offset="60%" stop-color="#00294A"/>
      <stop offset="100%" stop-color="#005294"/>
    </linearGradient>
  </defs>

  <!-- 白底 A4 紙面 -->
  <rect width="1190" height="1684" fill="#FFFFFF"/>

  <!-- 頂部深海藏青企業識別橫幅 -->
  <rect x="0" y="0" width="1190" height="206" fill="url(#headGrad)"/>
  <rect x="0" y="200" width="1190" height="6" fill="#38BDF8"/>

  <text x="64" y="68" font-family="PingFang TC, Noto Sans TC, Heiti TC, sans-serif" font-size="15.5" font-weight="700" fill="#38BDF8" letter-spacing="1">
    VENDOR QUALIFICATION &amp; TECHNICAL SPECIFICATION // 廠商資格暨工程規格書
  </text>
  <text x="64" y="126" font-family="PingFang TC, Noto Sans TC, Heiti TC, sans-serif" font-size="40" font-weight="800" fill="#FFFFFF">
    嵹基環保清潔工程
  </text>
  <text x="64" y="166" font-family="PingFang TC, Noto Sans TC, Heiti TC, sans-serif" font-size="17.5" font-weight="600" fill="#E2E8F0">
    專抽 18 米深污泥・管內水泥油塊免開挖切除・箱涵溝渠清淤・高壓水刀通管・截油槽抽取
  </text>

  <!-- 右上統編核銷徽章 -->
  <rect x="880" y="44" width="246" height="118" rx="14" fill="#073459" stroke="#38BDF8" stroke-width="2"/>
  <text x="1003" y="80" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15" font-weight="700" fill="#7DD3FC">
    政府核准立案・可開正式憑證
  </text>
  <text x="1003" y="120" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="26" font-weight="800" fill="#FFFFFF">
    統編 61536769
  </text>
  <text x="1003" y="146" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="13.5" fill="#CBD5E1">
    服務地區：全台各縣市專案出車
  </text>

  <!-- Section 1: 商工登記與承攬資格基本資料 -->
  <text x="64" y="256" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="23" font-weight="800" fill="#00223D">
    壹、商工登記公開資料與承攬作業模式（採購建檔資料）
  </text>
  <line x1="64" y1="270" x2="1126" y2="270" stroke="#0066B8" stroke-width="3"/>

  <rect x="64" y="286" width="1062" height="196" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <line x1="64" y1="335" x2="1126" y2="335" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="64" y1="384" x2="1126" y2="384" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="64" y1="433" x2="1126" y2="433" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="595" y1="286" x2="595" y2="384" stroke="#E2E8F0" stroke-width="1.5"/>

  <text x="86" y="318" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" font-weight="700" fill="#0066B8">商業名稱</text>
  <text x="210" y="318" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="18" font-weight="800" fill="#0F172A">嵹基環保清潔工程</text>
  <text x="618" y="318" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" font-weight="700" fill="#0066B8">統一編號</text>
  <text x="742" y="318" font-family="JetBrains Mono, Menlo, monospace" font-size="19" font-weight="800" fill="#0F172A">61536769（核准設立）</text>

  <text x="86" y="366" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" font-weight="700" fill="#0066B8">登記機關</text>
  <text x="210" y="366" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" fill="#1E293B">嘉義縣政府（民國 115 年 11 月 04 日核准）</text>
  <text x="618" y="366" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" font-weight="700" fill="#0066B8">服務範圍</text>
  <text x="742" y="366" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" font-weight="700" fill="#1E293B">全台各縣市（北・中・南本島全區專案調度）</text>

  <text x="86" y="415" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" font-weight="700" fill="#0066B8">登記範疇</text>
  <text x="210" y="415" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="16.5" fill="#1E293B">疏濬業、廢（污）水處理業、廢棄物清除／清理／處理業、建築物清潔服務業、其他環境衛生及污染防治服務業</text>

  <text x="86" y="464" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="17" font-weight="700" fill="#0066B8">施作承諾</text>
  <text x="210" y="464" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="16.5" font-weight="700" fill="#0F172A">主師傅親自攜重裝備到場勘查施作（絕不層層轉包外包學徒）｜配合企業、營造廠、管委會開立正式稅務報帳憑證</text>

  <!-- Section 2: 六大核心工程與特殊重裝備能力 -->
  <text x="64" y="534" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="23" font-weight="800" fill="#00223D">
    貳、六大核心工程項目與設備技術規格
  </text>
  <line x1="64" y1="548" x2="1126" y2="548" stroke="#0066B8" stroke-width="3"/>

  <!-- 左欄 3 卡 -->
  <rect x="64" y="566" width="516" height="156" rx="12" fill="#F0F7FF" stroke="#BAE6FD" stroke-width="1.5"/>
  <text x="88" y="602" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="20" font-weight="800" fill="#00223D">01｜專抽 18 米深層污泥（GL -18.0M）</text>
  <text x="88" y="636" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 突破一般真空抽肥車約 6～8 公尺大氣壓吸程衰退極限</text>
  <text x="88" y="666" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 池底高壓水力擾動造漿＋高揚程連續抽升，徹底清除板結底泥</text>
  <text x="88" y="696" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" font-weight="700" fill="#0066B8">適用：工地連續壁泥漿池、B3~B5 筏基坑、工業深層沉澱／厭氧池</text>

  <rect x="610" y="566" width="516" height="156" rx="12" fill="#F0F7FF" stroke="#BAE6FD" stroke-width="1.5"/>
  <text x="634" y="602" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="20" font-weight="800" fill="#00223D">02｜管內水泥塊・硬化油塊免開挖切除</text>
  <text x="634" y="636" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 高壓旋轉銑削切刀噴頭伸入管內定向粉碎硬塊，不傷既有管壁</text>
  <text x="634" y="666" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 碎礫隨反沖水流退回人孔真空抽除，免敲地磚與 RC 樓板</text>
  <text x="634" y="696" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" font-weight="700" fill="#0066B8">適用：新建案灌漿水泥誤入排水管死堵、老餐廳皂化磚塊級油塊</text>

  <rect x="64" y="738" width="516" height="146" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="88" y="774" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="20" font-weight="800" fill="#00223D">03｜箱涵・過路涵管專業疏濬清淤</text>
  <text x="88" y="808" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 大流量反推高壓水刀分段沖散板結硬砂、碎石與樹根淤積</text>
  <text x="88" y="838" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 下游集水人孔同步真空抽吸上車，防止泥砂回流下游公管</text>
  <text x="88" y="866" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15" font-weight="700" fill="#475569">適用：營造竣工驗收前清疏、工業園區雨水箱涵汛期防淹歲修</text>

  <rect x="610" y="738" width="516" height="146" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="634" y="774" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="20" font-weight="800" fill="#00223D">04｜防火巷水溝・明暗溝渠長距清疏</text>
  <text x="634" y="808" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 工程車停外圍安全道路，長距離延伸水刀管與吸泥管入窄巷</text>
  <text x="634" y="838" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 溝底黑泥抽除＋溝壁油垢高壓沖洗＋試水驗收與溝蓋復位</text>
  <text x="634" y="866" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15" font-weight="700" fill="#475569">適用：連棟透天窄巷暗溝、餐飲街後巷排水溝、廠區外圍側溝</text>

  <rect x="64" y="900" width="516" height="146" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="88" y="936" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="20" font-weight="800" fill="#00223D">05｜高壓水刀通管・污水幹管 360° 洗淨</text>
  <text x="88" y="970" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 前後向高壓水束 360 度剝離管壁油脂、皂垢、水垢，還原管徑</text>
  <text x="88" y="1000" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 依 PVC／鑄鐵／不鏽鋼／水泥管材精準調壓，告別通完又塞</text>
  <text x="88" y="1028" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15" font-weight="700" fill="#475569">適用：大樓地下室公用吊管年度保養、製程廢水管、反覆冒水幹管</text>

  <rect x="610" y="900" width="516" height="146" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="634" y="936" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="20" font-weight="800" fill="#00223D">06｜截油槽全槽抽取與隔板高壓清洗</text>
  <text x="634" y="970" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 表層硬化浮油、乳化油脂層與槽底澱粉骨渣沉泥全槽抽清</text>
  <text x="634" y="1000" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#334155">• 隔板、濾籃與進出水彎頭高壓洗淨，可搭配定期保養排程</text>
  <text x="634" y="1028" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15" font-weight="700" fill="#475569">適用：連鎖餐廳、團膳中央廚房、食品加工廠、百貨商場美食街</text>

  <!-- Section 3: 職安局限空間與環保合規標準作業程序 -->
  <text x="64" y="1098" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="23" font-weight="800" fill="#00223D">
    參、職業安全衛生（局限空間）與環保法規遵循規範
  </text>
  <line x1="64" y1="1112" x2="1126" y2="1112" stroke="#0066B8" stroke-width="3"/>

  <rect x="64" y="1130" width="1062" height="232" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <rect x="64" y="1130" width="8" height="232" rx="4" fill="#00223D"/>

  <text x="96" y="1168" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="18" font-weight="800" fill="#00223D">
    1. 《職業安全衛生法》暨《缺氧症預防規則》局限空間作業管控
  </text>
  <text x="116" y="1198" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="16" fill="#334155">
    • 凡涉及地下箱涵、人孔、深井及廢水沉澱池開蓋作業，均先實施強制通風換氣與四用氣體濃度檢點（O₂、H₂S、CO、LEL）。
  </text>
  <text x="116" y="1226" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="16" fill="#334155">
    • 優先採取「地面遠端機械化延管抽吸與水刀銑削」免入槽工法，配合廠區工安圍欄警示與進場承攬管理規範。
  </text>

  <text x="96" y="1272" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="18" font-weight="800" fill="#00223D">
    2. 《廢棄物清理法》暨《水污染防治法》防二次污染承諾
  </text>
  <text x="116" y="1302" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="16" fill="#334155">
    • 高壓水刀沖洗期間同步於下游人孔真空抽吸回收混濁泥水，嚴禁將高濃度油泥或廢水直接排入外部公共側溝。
  </text>
  <text x="116" y="1330" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="16" fill="#334155">
    • 清淤抽出物與廢油脂絕不非法棄置，悉依現場一般／事業廢棄物屬性配合合法清運處理流向辦理，並實施大量放水驗收。
  </text>

  <!-- Section 4: 底部現勘詢價與 LINE QR Code 簽呈聯絡卡 -->
  <rect x="64" y="1394" width="1062" height="222" rx="16" fill="#00223D"/>
  <text x="96" y="1442" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="18" font-weight="700" fill="#38BDF8">
    現勘預約・緊急搶通・企業歲修詢價窗口（主師傅直通評估）
  </text>
  <text x="96" y="1496" font-family="JetBrains Mono, Menlo, monospace" font-size="40" font-weight="800" fill="#FFFFFF">
    專線：0978-771-779
  </text>
  <text x="96" y="1540" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="18" font-weight="700" fill="#4ADE80">
    LINE 官方帳號 ID：@155hormp（右方掃碼可直接傳現場照片／短片詢價）
  </text>
  <text x="96" y="1578" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="15.5" fill="#CBD5E1">
    線上報修（支援照片手指畫紅圈標註＋反水短片直傳）：https://www.嵹基環保清潔工程.com
  </text>

  <!-- 白色 QR Code 底座 -->
  <rect x="944" y="1412" width="180" height="186" rx="12" fill="#FFFFFF"/>
  <g>
    {qr_rects}
  </g>
  <text x="1034" y="1592" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="12.5" font-weight="800" fill="#059669">
    掃碼加官方 LINE
  </text>

  <text x="595" y="1652" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="13.5" fill="#64748B">
    嵹基環保清潔工程 ｜ 統一編號：61536769 ｜ 服務地區：全台各縣市（北・中・南專案出車） ｜ 本規格書歡迎附於貴單位內部請購簽呈或管委會提案備查
  </text>
</svg>
"""
    with open(SVG_PATH, "w", encoding="utf-8") as f:
        f.write(svg)

    subprocess.check_call(
        ["/opt/homebrew/bin/rsvg-convert", "-f", "pdf", "-o", PDF_PATH, SVG_PATH]
    )
    if os.path.exists(SVG_PATH):
        os.remove(SVG_PATH)
    print("Generated A4 PDF:", PDF_PATH, "size:", os.path.getsize(PDF_PATH), "bytes")


if __name__ == "__main__":
    main()

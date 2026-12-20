#!/usr/bin/env python3
"""
嵹基環保清潔工程 — 自動化 9:16 直式短影音（YouTube Shorts / FB Reels / IG Reels / TikTok）合成器
用法：
  1. 預設一鍵產出 3 支主力工程短片：python3 scripts/generate_promo_videos.py
  2. 日後有新完工前後照一鍵產新片：
     python3 scripts/generate_promo_videos.py --before before.jpg --after after.jpg \
       --hook1 "台中工廠16米深池抽泥" --hook2 "水力造漿一次清底！" --out assets/videos/custom.mp4
"""

import argparse
import html
import os
import subprocess
import tempfile

ROOT = "/Users/lijingyan/Desktop/阿姨"
VID_DIR = os.path.join(ROOT, "assets", "videos")
IMG_DIR = os.path.join(ROOT, "assets", "img")
os.makedirs(VID_DIR, exist_ok=True)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build_frame_overlay_png(hook1: str, hook2: str, subtag: str, out_png: str) -> None:
    """用 rsvg-convert 渲染 1080x1920 上下高對比繁體中文資訊框（中間 y=370..1450 挖空透明顯示動態前後掃描畫面）"""
    svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">
  <defs>
    <linearGradient id="topG" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#00172B"/>
      <stop offset="100%" stop-color="#002D52"/>
    </linearGradient>
    <linearGradient id="botG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#001E38"/>
      <stop offset="100%" stop-color="#001222"/>
    </linearGradient>
  </defs>

  <!-- 頂部標題區 (0..370) -->
  <rect x="0" y="0" width="1080" height="370" fill="url(#topG)"/>
  <rect x="0" y="0" width="1080" height="12" fill="#38BDF8"/>

  <rect x="64" y="48" width="952" height="54" rx="27" fill="#073B66" stroke="#38BDF8" stroke-width="2"/>
  <text x="540" y="84" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="25" font-weight="800" fill="#7DD3FC">
    {esc(subtag)}
  </text>

  <text x="540" y="188" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="60" font-weight="800" fill="#FFFFFF">
    {esc(hook1)}
  </text>
  <text x="540" y="272" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="54" font-weight="800" fill="#38BDF8">
    {esc(hook2)}
  </text>

  <!-- 左右固定施作前 / 完工後角標 (壓在畫面頂角 y=396) -->
  <rect x="36" y="396" width="176" height="58" rx="14" fill="#0F172A" fill-opacity="0.86" stroke="#94A3B8" stroke-width="2"/>
  <text x="124" y="434" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="28" font-weight="800" fill="#F8FAFC">
    施作前
  </text>

  <rect x="868" y="396" width="176" height="58" rx="14" fill="#0284C7" fill-opacity="0.92" stroke="#BAE6FD" stroke-width="2"/>
  <text x="956" y="434" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="28" font-weight="800" fill="#FFFFFF">
    完工後
  </text>

  <line x1="0" y1="370" x2="1080" y2="370" stroke="#38BDF8" stroke-width="4"/>
  <line x1="0" y1="1450" x2="1080" y2="1450" stroke="#38BDF8" stroke-width="4"/>

  <!-- 底部聯絡行動區 (1450..1920) -->
  <rect x="0" y="1450" width="1080" height="470" fill="url(#botG)"/>

  <rect x="48" y="1484" width="984" height="384" rx="26" fill="#FFFFFF"/>
  <text x="540" y="1548" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="34" font-weight="800" fill="#005294">
    嵹基環保清潔工程 ｜ 全台各縣市出車・統編 61536769
  </text>
  <text x="540" y="1654" text-anchor="middle" font-family="JetBrains Mono, Menlo, monospace" font-size="84" font-weight="800" fill="#00223D">
    0978-771-779
  </text>

  <rect x="94" y="1692" width="892" height="72" rx="16" fill="#059669"/>
  <text x="540" y="1739" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="32" font-weight="800" fill="#FFFFFF">
    LINE 傳照免費評估 ID：@155hormp
  </text>

  <text x="540" y="1826" text-anchor="middle" font-family="PingFang TC, Noto Sans TC, sans-serif" font-size="28" font-weight="800" fill="#334155">
    搜尋官網：www.嵹基環保清潔工程.com
  </text>
</svg>
"""
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False, encoding="utf-8") as f:
        f.write(svg)
        svg_path = f.name
    try:
        subprocess.check_call(["/opt/homebrew/bin/rsvg-convert", "-f", "png", "-o", out_png, svg_path])
    finally:
        if os.path.exists(svg_path):
            os.remove(svg_path)


def render_vertical_wipe_mp4(
    before_path: str,
    after_path: str,
    hook1: str,
    hook2: str,
    subtag: str,
    out_mp4: str,
    duration: int = 10,
) -> None:
    """合成 1080x1920 30fps H.264 + 靜音立體聲 AAC 短影音（動態左右掃描揭示施作前後對比）"""
    with tempfile.TemporaryDirectory() as tmpdir:
        overlay_png = os.path.join(tmpdir, "frame.png")
        build_frame_overlay_png(hook1, hook2, subtag, overlay_png)

        # W(t) 隨時間在 140..940 之間平滑往返掃描 2 次，展示施作前與完工後真實差異
        w_expr = "540+400*sin(2*PI*t/5)"

        filter_complex = (
            "[0:v]scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080,setsar=1[after_v];"
            "[1:v]scale=1080:1080:force_original_aspect_ratio=increase,crop=1080:1080,setsar=1,format=rgba[before_v];"
            f"color=c=black:s=1080x1080:r=30:d={duration}[m_bg];"
            f"color=c=white:s=1080x1080:r=30:d={duration}[m_fg];"
            f"[m_bg][m_fg]overlay=x='({w_expr})-1080':y=0,format=gray[mask];"
            "[before_v][mask]alphamerge[before_masked];"
            f"color=c=#00172B:s=1080x1920:r=30:d={duration}[base];"
            "[base][after_v]overlay=0:370[with_after];"
            "[with_after][before_masked]overlay=0:370[with_wipe];"
            f"color=c=#38BDF8:s=8x1080:r=30:d={duration}[bar];"
            f"[with_wipe][bar]overlay=x='({w_expr})-4':y=370[with_bar];"
            "[with_bar][2:v]overlay=0:0,format=yuv420p[vout]"
        )

        cmd = [
            "/opt/homebrew/bin/ffmpeg",
            "-y",
            "-loop", "1", "-t", str(duration), "-i", after_path,
            "-loop", "1", "-t", str(duration), "-i", before_path,
            "-loop", "1", "-t", str(duration), "-i", overlay_png,
            "-f", "lavfi", "-t", str(duration), "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
            "-filter_complex", filter_complex,
            "-map", "[vout]",
            "-map", "3:a",
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "23",
            "-r", "30",
            "-c:a", "aac",
            "-b:a", "96k",
            "-shortest",
            "-movflags", "+faststart",
            out_mp4,
        ]
        subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)


PRESETS = [
    {
        "out": "shorts-01-cement-cutting.mp4",
        "before": os.path.join(IMG_DIR, "ba-pipe-before.jpg"),
        "after": os.path.join(IMG_DIR, "ba-pipe-after.jpg"),
        "subtag": "營造工地・裝潢驗收救星 ｜ 主師傅重裝親赴不轉包",
        "hook1": "排水管被水泥灌漿堵死？",
        "hook2": "免敲地磚・旋轉水刀直接切通！",
    },
    {
        "out": "shorts-02-tank-18m-sludge.mp4",
        "before": os.path.join(IMG_DIR, "ba-drumtank-before.jpg"),
        "after": os.path.join(IMG_DIR, "ba-drumtank-after.jpg"),
        "subtag": "工業廠房歲修・地下深槽 ｜ 突破傳統車 8 米吸程極限",
        "hook1": "污泥桶槽＆18米深池抽不動？",
        "hook2": "免入槽水力造漿・一次抽乾洗淨！",
    },
    {
        "out": "shorts-03-grease-culvert.mp4",
        "before": os.path.join(IMG_DIR, "ba-tank-before.jpg"),
        "after": os.path.join(IMG_DIR, "ba-tank-after.jpg"),
        "subtag": "餐廳中央廚房・食品廠・窄巷水溝 ｜ 可開正式報帳憑證",
        "hook1": "截油槽硬油塊通完又淹水？",
        "hook2": "全槽抽底泥＋360°水刀洗管根治！",
    },
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--before", help="施作前照片路徑")
    parser.add_argument("--after", help="完工後照片路徑")
    parser.add_argument("--hook1", help="主標題第一行")
    parser.add_argument("--hook2", help="主標題第二行")
    parser.add_argument("--subtag", default="嵹基環保清潔工程 ｜ 全台專案出車・主師傅親作")
    parser.add_argument("--out", help="輸出 MP4 路徑")
    args = parser.parse_args()

    if args.before and args.after and args.out:
        render_vertical_wipe_mp4(
            args.before,
            args.after,
            args.hook1 or "高難度管線死堵與深層清淤",
            args.hook2 or "高壓水刀＆18米深抽一次搞定！",
            args.subtag,
            args.out,
        )
        print("Generated custom video:", args.out, os.path.getsize(args.out))
        return

    for p in PRESETS:
        out_path = os.path.join(VID_DIR, p["out"])
        render_vertical_wipe_mp4(
            p["before"],
            p["after"],
            p["hook1"],
            p["hook2"],
            p["subtag"],
            out_path,
        )
        print(f"Generated {p['out']} ({os.path.getsize(out_path) // 1024} KB)")


if __name__ == "__main__":
    main()

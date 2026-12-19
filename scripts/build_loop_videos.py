#!/usr/bin/env python3
"""將固定機位連續關鍵影格壓製為超輕量無聲無縫循環 MP4（支援全平台 autoplay loop muted playsinline）"""

import os
import subprocess
import sys

ROOT = "/Users/lijingyan/Desktop/阿姨"
OUT_DIR = os.path.join(ROOT, "assets", "video")
os.makedirs(OUT_DIR, exist_ok=True)


def build_loop_video(frames, out_path, hold_sec=1.35, fade_sec=0.38):
    """使用 xfade 平順淡轉 4 個工序影格，並由第 4 格無縫淡回第 1 格"""
    for f in frames:
        if not os.path.exists(f):
            raise FileNotFoundError(f"Missing frame: {f}")

    # N 格加上結尾重複第 1 格，形成完美循環（結尾切在剛淡入完成第 1 格之時間點）
    seq = list(frames) + [frames[0]]
    n = len(seq)
    clip_len = hold_sec + fade_sec  # 每段長度

    inputs = []
    filter_parts = []
    for i, path in enumerate(seq):
        inputs.extend(["-loop", "1", "-t", f"{clip_len:.3f}", "-i", path])
        # 統一 960x720 (4:3)、yuv420p、微幅緩慢推進呼吸感（維持固定機位不扭曲）
        filter_parts.append(
            f"[{i}:v]scale=1008:756:force_original_aspect_ratio=increase,"
            f"crop=960:720,setsar=1,fps=24,format=yuv420p[v{i}]"
        )

    prev = "v0"
    offset = hold_sec
    for i in range(1, n):
        nxt = f"v{i}"
        out_lbl = f"x{i}"
        filter_parts.append(
            f"[{prev}][{nxt}]xfade=transition=fade:duration={fade_sec:.3f}:offset={offset:.3f}[{out_lbl}]"
        )
        prev = out_lbl
        offset += hold_sec

    # 裁切掉重複尾段，讓第 1 幀與最後 1 幀精準銜接
    total_dur = len(frames) * hold_sec
    filter_parts.append(f"[{prev}]trim=duration={total_dur:.3f},setpts=PTS-STARTPTS[vout]")

    cmd = [
        "ffmpeg", "-y",
        *inputs,
        "-filter_complex", ";".join(filter_parts),
        "-map", "[vout]",
        "-c:v", "libx264",
        "-profile:v", "main",
        "-pix_fmt", "yuv420p",
        "-crf", "24",
        "-preset", "slow",
        "-movflags", "+faststart",
        "-an",
        out_path,
    ]
    print(f"Building {os.path.basename(out_path)} ({total_dur:.1f}s)...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr[-2000:], file=sys.stderr)
        sys.exit(res.returncode)

    size_kb = os.path.getsize(out_path) / 1024
    print(f"  -> {out_path} ({size_kb:.1f} KB)")


def main():
    img = os.path.join(ROOT, "assets", "img")
    frames_dir = os.path.join(ROOT, "assets", "video", "_frames")

    jobs = [
        (
            [
                os.path.join(img, "ba-pipe-before.jpg"),
                os.path.join(frames_dir, "cement_step2.jpg"),
                os.path.join(frames_dir, "cement_step3.jpg"),
                os.path.join(img, "ba-pipe-after.jpg"),
            ],
            os.path.join(OUT_DIR, "demo-cement-cut.mp4"),
        ),
        (
            [
                os.path.join(img, "service-deep18m.jpg"),
                os.path.join(frames_dir, "deep_step2.jpg"),
                os.path.join(frames_dir, "deep_step3.jpg"),
                os.path.join(frames_dir, "deep_step4.jpg"),
            ],
            os.path.join(OUT_DIR, "demo-deep18m-sludge.mp4"),
        ),
        (
            [
                os.path.join(img, "ba-tank-before.jpg"),
                os.path.join(frames_dir, "tank_step2.jpg"),
                os.path.join(frames_dir, "tank_step3.jpg"),
                os.path.join(img, "ba-tank-after.jpg"),
            ],
            os.path.join(OUT_DIR, "demo-grease-jet.mp4"),
        ),
    ]

    for frames, out_path in jobs:
        build_loop_video(frames, out_path, hold_sec=1.45, fade_sec=0.40)


if __name__ == "__main__":
    main()

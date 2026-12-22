#!/usr/bin/env bash
# Delivery encode for YouTube Shorts + Instagram Reels (+ TikTok): exactly 1080x1920, 9:16, 30fps.
# Any input aspect is FITTED (never cropped): non-9:16 sources sit on a blurred copy of themselves.
# Usage: scripts/finalize_vertical.sh input.mp4 [output.mp4]   (default output: <input>_final.mp4)
set -euo pipefail
in="$1"; out="${2:-${1%.*}_final.mp4}"
tmp="$(mktemp -d)/o.mp4"
ffmpeg -v error -y -i "$in" -filter_complex \
"[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:8,eq=brightness=-0.08[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,fps=30,format=yuv420p[v]" \
-map "[v]" -map 0:a? -c:v libx264 -profile:v high -level 4.1 -crf 20 -maxrate 10M -bufsize 20M -preset slow \
-c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart "$tmp"
mv "$tmp" "$out"
ffprobe -v error -select_streams v -show_entries stream=width,height,sample_aspect_ratio,pix_fmt,r_frame_rate -of csv=p=0 "$out"
echo "wrote $out"

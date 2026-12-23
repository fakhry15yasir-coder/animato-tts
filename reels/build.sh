#!/bin/bash
# ./build.sh episodes/NNN-name.js workdir  -> workdir/reel.mp4 + workdir/sheet.jpg
set -e; cd "$(dirname "$0")"; EP=$1; W=$2; mkdir -p "$W"; rm -rf "$W/frames"
URL=$(node -p "require('./$EP').url"); [ -f "$W/site.har" ] || node fetch.js "$URL" "$W/site.har"
P=(); for k in 1 2 3; do node render.js "$EP" "$W/site.har" "$W/frames" $k/3 & P+=($!); done; for p in "${P[@]}"; do wait $p; done
# Sound = the owner's real recording only ($W/vo.wav, already cut to the episode timing). No synthetic sound.
A=(-an); IN=(); [ -f "$W/vo.wav" ] && { IN=(-i "$W/vo.wav"); A=(-af loudnorm=I=-15:TP=-1.5 -c:a aac -b:a 192k -ar 48000 -shortest); }
ffmpeg -loglevel error -y -framerate 30 -i "$W/frames/%04d.jpg" "${IN[@]}" -vf "scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 "${A[@]}" -movflags +faststart "$W/reel.mp4"
ffmpeg -loglevel error -y -i "$W/reel.mp4" -vf "fps=1.25,scale=200:-1,tile=8x3" -frames:v 1 "$W/sheet.jpg"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$W/reel.mp4"

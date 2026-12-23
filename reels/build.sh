#!/bin/bash
# ./build.sh episodes/NNN-name.js workdir  -> workdir/reel.mp4 + workdir/sheet.jpg
set -e; cd "$(dirname "$0")"; EP=$1; W=$2; mkdir -p "$W"; rm -rf "$W/frames"
URL=$(node -p "require('./$EP').url"); [ -f "$W/site.har" ] || node fetch.js "$URL" "$W/site.har"
node -e "console.log(JSON.stringify(require('./$EP')))" > "$W/ep.json"
python3 mix.py "$W/ep.json" "$W/a.wav" & node render.js "$EP" "$W/site.har" "$W/frames"; wait
ffmpeg -loglevel error -y -framerate 30 -i "$W/frames/%04d.jpg" -i "$W/a.wav" -vf "scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuv420p" -af loudnorm=I=-15:TP=-1.5 -c:v libx264 -preset fast -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$W/reel.mp4"
ffmpeg -loglevel error -y -i "$W/reel.mp4" -vf "fps=1.5,scale=200:-1,tile=8x3" -frames:v 1 "$W/sheet.jpg"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$W/reel.mp4"

#!/bin/bash
# reels/desk/build.sh <workdir>: demo site inside the curved-monitor desk shot -> <workdir>/reel.mp4 (silent, 1080x1920, 30 fps)
# Needs: python3 with opencv-python-headless + numpy, ffmpeg, playwright.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd); root=$(git -C "$here" rev-parse --show-toplevel); mkdir -p "$1"; W=$(cd "$1" && pwd)
SRC=${SRC:-origin/claude/dakin-ad-handoff}   # branch that holds the user's demo sites
[ -d "$W/demos/dar-al-oud" ] || git -C "$root" archive "$SRC" demos/dar-al-oud | tar x -C "$W"
D=$W/demos/_desk; mkdir -p "$D"; cp "$here"/* "$D/"; cd "$D"
for i in 0 1 2; do mkdir -p sp$i; ffmpeg -loglevel error -y -i ../dar-al-oud/assets/spin$i.mp4 -q:v 2 sp$i/%03d.jpg & done; wait
REELS=$here/.. node caps.js
python3 -m http.server 8123 --directory "$W/demos" >/dev/null 2>&1 & srv=$!; trap 'kill $srv' EXIT; sleep 1
if [ $# -gt 1 ]; then rm -rf "$W/test"; node rec.js "$W/test" "$2"; exit; fi   # build.sh <workdir> 0,1.5,6 = test frames only
rm -rf "$W/fr" "$W/out"
p=(); for k in 1 2 3; do node rec.js "$W/fr" $k/3 & p+=($!); done; for x in "${p[@]}"; do wait $x; done
n=$(nproc); p=(); for k in $(seq 1 $n); do python3 comp.py "$W/fr" "$W/out" $k/$n & p+=($!); done; for x in "${p[@]}"; do wait $x; done
ffmpeg -loglevel error -y -framerate 30 -i "$W/out/%04d.jpg" -c:v libx264 -crf 16 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$W/reel.mp4"
ffmpeg -loglevel error -y -i "$W/reel.mp4" -vf "fps=2,scale=300:-1,tile=8x4" -frames:v 1 "$W/sheet.png"

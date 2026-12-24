set -e; PY=python3; $PY -c 'import numpy,PIL' 2>/dev/null || PY=../ex/v/bin/python
rm -rf sub out; $PY blur.py list1 > l1; node full.js l1 sub; $PY blur.py list2 > l2; wc -l l2; node full.js l2 sub; $PY blur.py mk
ffmpeg -y -v error -framerate 30 -i out/%04d.png -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 15 -maxrate 18M -bufsize 24M -profile:v high -level 4.0 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -tag:v avc1 reel.mp4; ls -la reel.mp4; echo FIN

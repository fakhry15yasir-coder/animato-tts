S=$1; cd $S/demo/demos/_d; (cd $S/demo; exec python3 -m http.server 8131 --bind 127.0.0.1 >/dev/null 2>&1) & P=$!; sleep 1; W=
for k in 1 2; do node rec.js $S/dk/fr2 $k/2 & W="$W $!"; PHONE=1 node rec.js $S/dk/pfr2 $k/2 & W="$W $!"; done; wait $W; kill $P
export PHONE=$S/ip PHFR=$S/dk/pfr2; W=; for k in 1 2 3 4; do python3 comp.py $S/dk/fr2 $S/dk/out2 $k/4 & W="$W $!"; done; wait $W
cd $S/dk; ffmpeg -v error -y -framerate 30 -i out2/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 16 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart d2.mp4; echo DONE

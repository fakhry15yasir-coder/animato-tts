# build.sh take comp seq out
for i in $(seq 0 513); do n=$(printf %03d $i); if [ -f $2/c$n.jpg ]; then ln -sf ../$2/c$n.jpg $3/$n.jpg; else ln -sf ../$1/f$(printf %03d $((10#$n-84))).jpg $3/$n.jpg; fi; done
ffmpeg -v error -y -framerate 30 -i $3/%03d.jpg -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset fast -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $4

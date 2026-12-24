# sheet.sh dir step end
rm -rf $1; F=$(seq 0 $2 $3); a=($F); for w in 0 1 2 3; do L=""; for ((i=w;i<${#a[@]};i+=4)); do L="$L ${a[i]}"; done; timeout 100 node shot.js $1 3 .4 $L & done; wait
montage -label '%t' $1/*.jpg -tile ${4:-13}x -geometry 150x267+2+2 $1.jpg 2>/dev/null

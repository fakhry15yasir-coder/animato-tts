# go.sh outdir : full render, 4 workers, more samples where it moves fast
O=$1; fast() { for r in 14:28 122:136 173:191 233:250 294:311 361:386 392:402 408:417 423:433 445:459 505:520; do seq ${r%:*} $((${r#*:}-1)); done; }
F=($(fast)); A=($(seq 0 614))
for w in 0 1 2 3; do ( L=""; for ((i=w;i<${#F[@]};i+=4)); do L="$L ${F[i]}"; done; node shot.js $O 28 1 $L; L=""; for ((i=w;i<615;i+=4)); do L="$L $i"; done; node shot.js $O 10 1 $L ) & done; wait; echo done

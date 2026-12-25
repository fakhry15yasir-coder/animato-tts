# run.sh OUT SPP PCT MB THREADS WORKERS : renders every missing frame of the film
O=$1; mkdir -p $O; q(){ v/bin/python film.py shot=$1 spp=$SP pct=$PC mb=$M th=$T out=$O f=$2 w=$3 2>&1 | grep -E 'Error:|, line [0-9]'; }
SP=$2 PC=$3 M=$4 T=$5 N=$6
w(){ for s in "A 0:54" "B 54:94" "C 94:148" "D 148:336" "F 336:471" "E 471:585"; do q $s $1/$N; done; }
for i in $(seq 0 $((N-1))); do w $i & done; wait; echo DONE $(ls $O | grep -vc t.jpg)

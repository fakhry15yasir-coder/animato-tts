cd /tmp/claude-0/s/032620650438/scratchpad/sc/template; B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
[ "$1" = b ] && npx --no-install remotion bundle src/sn/index.tsx --out-dir ../../bundle --log=error
npx --no-install remotion compositions ../../bundle --browser-executable=$B > ../../comps.txt 2>&1
N=$(python3 -c "import re,json;print(len(json.loads(re.search(r'COUNTS (\[.*?\])',open('../../comps.txt').read()).group(1))))"); q=$((N/4)); rm -f ../../seg*.mp4
for i in 0 1 2 3; do a=$((i*q)); e=$(( i==3 ? N-1 : a+q-1 )); npx --no-install remotion render ../../bundle S ../../seg$i.mp4 --frames=$a-$e --concurrency=4 --crf=12 --image-format=jpeg --jpeg-quality=95 --log=info --browser-executable=$B; done
cd ../..; printf "file seg0.mp4\nfile seg1.mp4\nfile seg2.mp4\nfile seg3.mp4\n" > segs.txt; python3 avg.py && cp worlds.mp4 film/assets/ && python3 gen.py && bash fin.sh

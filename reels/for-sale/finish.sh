# frames -> EffectCraft -> mp4 ; usage: fin.sh <frames dir> <out.mp4>
set -e
S=${S:?work folder}; E=$S/ec/target/release/effectcraft-cli; cd $S/ec_t; O=$2
ffmpeg -v error -y -framerate 30 -start_number 0 -i $1/%04d.jpg -frames:v 480 -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -colorspace smpte170m -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt601" base.mov  # EffectCraft reads footage as bt601 and writes bt709
python3 - <<P
import json
s=open('film.jsx').read().replace('\$DIR\$',json.dumps('$S/ec_t')).replace('\$N\$','480').replace('\$HITS\$',open('$S/b/hits.json').read())
open('run.jsx','w').write(s)
P
rm -f main.ecproj; $E script run.jsx --empty --save-as main.ecproj | tail -1
$E render main.ecproj --comp Main --out main.mov --format prores 2>&1 | grep done
ffmpeg -v error -y -i main.mov -an -c:v libx264 -preset slow -crf 15 -maxrate 24M -bufsize 40M -profile:v high -pix_fmt yuv420p -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,r_frame_rate,color_space:format=duration,size -of csv $O

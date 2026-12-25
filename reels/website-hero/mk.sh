# mk.sh FRAMES_DIR : frames + sound -> finals
python3 snd.py >/dev/null
V="[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.35:5:5:0,noise=alls=3:allf=t,format=yuv420p[a];[a][1:v]overlay=0:'if(between(n,334,472),62,0)':enable='between(n,110,470)'[v]"
enc(){ ffmpeg -v error -y -framerate 24 -start_number 0 -i $1/%04d.jpg -i lab.png -i $2 -filter_complex "$V" -map '[v]' -map 2:a -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest $3; }
enc $1 mix.wav ${2:-bikam}.mp4 & enc $1 sfx.wav ${2:-bikam}-no-music.mp4 & wait

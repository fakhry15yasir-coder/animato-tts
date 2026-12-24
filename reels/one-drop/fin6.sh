until [ -f N2/DONE ]; do sleep 2; done
python3 png2.py N1 g1f 1080 1920; python3 png2.py N2 g2f 1080 1920
node comp6.js $1 24 351
for k in 0 1 2; do ffmpeg -v error -y -start_number $((k*117*24)) -framerate 720 -i $1/%05d.jpg -frames:v 117 -vf "tmix=frames=24,select='eq(mod(n,24),23)',setpts=N/30/TB,noise=alls=3:allf=t,format=yuv420p" -r 30 -c:v libx264 -threads 1 -preset fast -crf 8 $1_$k.mp4 & done; wait
for k in 0 1 2; do echo "file $1_$k.mp4"; done > $1.txt
ffmpeg -v error -y -f concat -i $1.txt -i ../sfx/sfx.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709 $2
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv $2; echo FIN

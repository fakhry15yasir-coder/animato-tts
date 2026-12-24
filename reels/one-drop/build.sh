until [ -f v3/DONE ]; do sleep 2; done
python3 png.py v3; node comp3.js $1 24
ffmpeg -v error -y -framerate 720 -i $1/%05d.jpg -vf "tmix=frames=24,select='eq(mod(n,24),23)',setpts=N/30/TB,noise=alls=3:allf=t,format=yuv420p" -r 30 -c:v libx264 -preset medium -crf 14 -movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709 $2
ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv $2; echo FIN

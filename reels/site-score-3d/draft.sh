# low draft film: 15 fps frames -> videos -> hyperframes render
for s in A B D E F G H J;do ffmpeg -y -v error -framerate 15 -pattern_type glob -i "dr/$s/*.jpg" -vf "scale=540:960:flags=lanczos,fps=30" -c:v libx264 -crf 14 -g 15 -pix_fmt yuv420p hf/v/$s.mp4;done

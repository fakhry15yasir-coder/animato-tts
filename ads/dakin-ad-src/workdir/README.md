# Dakin before/after ad: working folder

Same layout as the original scratch folder, so the scripts run unchanged.

- `ph/comp2.py` renders the frames. Run it from inside `ph/`:
  `OUTDIR=c2 SLOW=1 python3 comp2.py 1 324` (normal, 13.5 s, 324 frames)
  `OUTDIR=c3 SLOW=0.8 python3 comp2.py 1 364` (slowed version, 364 frames)
  `CAPHOLD=1 OUTDIR=c4 SLOW=1 python3 comp2.py 1 324` (caption kept until the end card)
- `ph/g1.png` is the desk/PC plate, `ph/mmask.png` the mouse mask.
- `ang/` holds the angle plates and `angles.py` (relit to match the front shot).
- `dk/site2` is the hero capture, `dk/s4`..`s9` are the section captures, `dk/simple.jpg` is the "before" site, `dk/t_*.png` are the Arabic captions. `rec2.js`, `rec3.js`, `txt.js`, `simple.html` produce them.
- `aud/v1.wav` is the audio for the normal and caption-hold versions, `aud/v2.wav` for the slowed one. `ref/reference-reel.mp4` is the source reel.
- Encode: `ffmpeg -framerate 24 -i c2/%04d.jpg -i aud/v1.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out.mp4`
- Finished videos are next to this file: `dakin-before-after.mp4`, `dakin-before-after-slowed.mp4`, `dakin-before-after-caption-hold.mp4`.

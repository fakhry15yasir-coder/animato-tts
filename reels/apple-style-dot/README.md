# Apple-style ad: "one dot is your shop"

1080x1920, 30 fps, 615 frames. Everything is drawn by `film.html` (three.js r170) with real demo-site footage on the phone screens.

- `rec.js`, `acts.js`, `vt.js`: record the demo sites (served on port 8141) into `rec/<site>/NNN.jpg`.
- `cut.py`: cuts the floating wood and petals into `fl/`.
- `shot.js OUT N SCALE frames...`: renders frames (N = motion-blur samples). `go.sh full` renders all, `sheet.sh` makes a contact sheet.
- `mus.py`: edits the 118 BPM track so a bass hit lands every 4 beats from beat 8. `enc.sh out.mp4` encodes.
- `warp()` in `film.html` maps audio beats to scene beats; `pose(b)` is the timeline.

Not in the repo: `three.js`, the fonts (Alexandria, Inter Display), the site footage and the music track (Mixkit 736). Serve the folder on port 8142.

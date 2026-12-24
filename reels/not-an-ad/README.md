# Reel: "هذا مب إعلان عسل، هذا موقع"
22 s, 1080x1920, 30 fps, silent (song is added in Instagram).

- `film/` HyperFrames project. The whole film is `film.js` (three.js, a pure function of time; cue sheet in `C`).
- `rec.js` + `scenes.js` record the demo sites (served locally on port 8123 from `demos/` on branch `claude/funny-goodall-xl2b5w`) into `rec/`.
- Before rendering, rebuild what is not committed: copy the recordings to `film/assets/seq/` and 520 px stills to `film/assets/w/`, and bundle `lib/three.js` (`esbuild entry.js --bundle --format=iife --global-name=THREE`) and `lib/gsap.min.js`.
- Serve `film/` on port 8124, then `node still.js 0,2.4,21 out` for test frames and `node tail.js 0 660 6 out` for all frames; join with ffmpeg. `hyperframes render` also works but is slower without a GPU: use one worker.

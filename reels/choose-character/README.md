# "Choose your character"
20 s reel, 1080x1920, 30 fps, silent (the song is added in Instagram). A game-style select screen where the characters are shops; each pick opens the real demo site. Cuts sit on a 0.5 s beat (120 BPM).

- `film/film.js` is the whole film, a pure function of time: `renderAt(seconds)`.
- Not committed: `rec/` (site recordings), `k_ember.webp` and `latte.webp` (from the khatwa and qahwa-house demo assets).
- Rebuild `rec/`: put `demos/` from branch `claude/funny-goodall-xl2b5w` in `src/demos`, run `node srv.js src/demos 8123`, then `rec.js` (live sites) and `rec_l.js` / `dk.js` (local copies). If the live site shows a browser check, stop and use the local copies.
- After recording, replace khatwa frames 14-16 with 13 and 34-36 with 33: the tap makes the captured page jump.
- `node srv.js . 8124`, then `node r.js 0,3,6.5 out` for test frames or `bash go.sh reel.mp4` for the full render.

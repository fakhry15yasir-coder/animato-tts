# Sample: "بكم هالموقع؟"
7 s motion test, 1080x1920, 30 fps, silent. A real store demo (`demos/tiers/plus.html?k=perfumes`, the 500 package) builds itself piece by piece while a 3D price climbs to 5,000 and drops to 500.

- `film/ex.js` is the whole film, a pure function of time. `film/a` holds the store's own elements, cut out by `cap.js`.
- `glyph.py` turns the Alexandria letters into outlines for the 3D text.
- `film/lib/three.js` is not committed: bundle it as in `reels/not-an-ad`.
- `node still.js 0,3,6.5 6 out` renders test frames, `node still.js 0-207 8 out` renders all. Scripts expect to run from a folder that has `sites/demos` and `ex/`.

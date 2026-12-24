# "موقعك كم من 10؟"
23 s motion-graphics reel, 1080x1920, 30 fps, silent (the song is added in Instagram). A plain product card scores 2/10 and climbs to 10/10 through a clear photo, a clear price, a cart and online payment, then the 500 dirham offer and the comment call to action. The store pieces repeat the gift store demo (`demos/tiers/plus.html?k=general`): same wording, prices, colours and photos.

- `film/index.html` holds the elements, `film/film.js` the GSAP timeline and the Three.js gifts. Every frame is a pure function of time: `renderAt(seconds)`.
- `film/three/three.module.js` and `three.core.js` are not committed: copy them from `three/build`.
- `node r.js 0,3,6.5 out` renders test frames. `bash go.sh` renders everything: a first pass measures movement, a second adds in-between shots for motion blur where things move, then `reel.mp4` is encoded.
- The cart and payment close-ups are shot at double size, and the card is laid out larger when the camera is close, so text stays sharp.

# كيف بيكون موقعك التفاعلي لو احنا صممناه؟
`reel.mp4`: 1080x1920, 30fps, 17s, silent (song is added inside Instagram).
Source: the `qahwa-house` demo from branch `claude/funny-goodall-xl2b5w`.
1. `rec.js FROM TO` records site frames (site served on :8131) into `take5/`
2. `comp.js all comp5` renders intro/end card from `film.html` (served on :8132 as `/reel/`)
3. `build.sh take5 comp5 seq5 reel.mp4`

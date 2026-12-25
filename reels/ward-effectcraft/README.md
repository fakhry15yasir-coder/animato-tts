# Ward: EffectCraft motion graphics reel (17.4 s, 1080x1920, 30 fps)

`film.jsx` builds the whole project in EffectCraft (storytold/effectcraft, `cargo build --release -p effectcraft-cli`).

1. Replace `$DIR$` with a quoted folder path. The folder needs `in/seq3/s_0000.jpg…` (batla site frames, from `apple-style-dot/rec.js batla 0 112`, D=2.5) and `in/ui/card0…11.png` (`ui2.js`, site served on port 8141).
2. `EFFECTCRAFT_FONT_DIRS=<fonts> effectcraft-cli script film.jsx --empty --save-as main.ecproj`
3. `effectcraft-cli render main.ecproj --comp Main --out p.mov --format prores` (about 13 minutes on 4 cores), then ffmpeg to H.264 with the music.

Music: Mixkit 737 from 2.78 s, 87 bpm; scenes land on every fourth beat. Not in the repo: fonts (Alexandria Arabic, Inter Display), music, site frames.

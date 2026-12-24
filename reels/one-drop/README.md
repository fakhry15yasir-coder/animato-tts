# "One drop", first 5 seconds
A drop holding the real demo sites falls, splashes, becomes the Dar Al Oud bottle, and the ripple turns into the real site. 1080x1920, 30 fps, silent.

- `r3.cpp`: ray-marched drop, splash and bottle. `g++ -O3 -march=native -ffast-math -std=c++20 -pthread r3.cpp -o r3`, then `./r3 0 67 1 12 v3 1 4` (frames, scale, samples, folder, step, threads).
- `c3.html` + `comp3.js`: site reveal and ending. `build.sh OUTDIR OUT.mp4`: waits for `v3/DONE`, then assembles.
- Inputs not committed: `wall2.raw` (1500x1560 RGB grid of site recordings), `label.raw` (630x722 RGB label crop), `k0-3.jpg` (site stills), `lay_bg.png` (Dar Al Oud first screen without bottle and ingredients), ingredient images, `oud_cut.webp` and fonts from `reels/choose-character`.

## Full film (11.7 s, with sound effects)
- `r6.cpp`: r3 plus the two later morphs. `./r6 f0 f1 scale samples outdir step threads mode` (mode 1 perfume to coffee, frames 0-53; mode 2 coffee to shoe, frames 0-45). `PLATE=1` renders the empty floor used behind the coffee photo.
- `png2.py`: raw frames to PNG. `c6.html` and `comp6.js`: the whole edit, every frame a function of time. `rec2.js khatwa3`: shoe site recording.
- `mix.py` and `cues.py`: sound effects timed to the picture. The numbers are Mixkit sound ids (`m_<id>.mp3`), not stored here.
- `fin6.sh`: waits for the renders, composites, encodes and adds the sound.
- Raw frames, photos and recordings are not stored here.

# Website hero advert (1080x1920, 24 fps, 585 frames, 24.4 s)

- `blend/A..F.blend`: one Blender file per shot, in film order A, B, C, D, F, E. Made with Blender 5.3. Keep `blend` and `seq` side by side.
- `seq/`: what the phone screen shows, one image per film frame (recordings of the demo sites).
- `audio/`: `mix.wav` = music and effects, `sfx.wav` = effects only.
- `source/`: the Python that builds the scenes (`film.py`, `kit.py`), the screen images (`seq.py`), the sound (`snd.py`), rendering (`run.sh`), encoding (`mk.sh`) and the site recorder (`rec25.js`). Fonts, raw music and raw sound effects are not included, and `seq.py` and `snd.py` need their paths set.

Text in the scenes is 3D geometry: change words and prices in `film.py`, not in the Blender text editor.
The sites shown are demos designed by Fakhry Studio.

In this repository only the source is kept; the `blend`, `seq` and `audio` folders are in the delivered project zip.

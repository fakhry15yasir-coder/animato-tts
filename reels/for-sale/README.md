# اطلب موقعك

ريل موشن جرافيك 3D، 16 ثانية، 1080x1920، بدون صوت (الأغنية تنحط داخل إنستغرام).
لافتة «اطلب موقعك» تنط من موقع لموقع، على آيفون وماك بوك، وتخلص على «أصمم موقعك وأبيعه لك جاهز، من 300 درهم» وزر «اطلب موقع مثله» من المواقع نفسها.

- `film.py`: الفيلم كامل في Blender (Cycles). `python3 film.py 0:480 out 100 48 gpu -k`
- `desktop-cut.js` و`desktop-ui.js` و`desktop-compose.py`: صور نسخة اللابتوب من المواقع الحقيقية وإطار سفاري والكيبورد
- `mkfont.py` و`glyphs.json`: حروف اللافتة، و`spin.py`: دوران الغرشة الحقيقي من موقع دار العود
- `effectcraft.jsx`: اللمسات الأخيرة في EffectCraft، و`finish.sh` يجمع اللقطات ويطلع الفيديو
- `film.py` يحتاج مجلد `t` (قطع الصفحات) ومجلد `spin`، وما انحفظوا هني لأن حجمهم كبير؛ يطلعون من السكربتات فوق

## Sound

`sound.py <voice.mp3 or -> <take name> <out.wav>` builds the 16 s soundtrack: a 116 bpm beat written in code, sound effects on the sign's hits, and the voice lines placed on the picture. It reads `fx/*.wav` (vidIQ sound library, not in the repo) from the working folder. Level it with `ffmpeg -af "volume=2.2dB,alimiter=limit=0.84:attack=3:release=60:level=false"` (about -14 LUFS), then add it to the finished video with `-c:v copy`.

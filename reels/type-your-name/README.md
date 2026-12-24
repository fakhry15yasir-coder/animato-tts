# اكتب اسم محلك

ريل عمودي 1080×1920، 30 لقطة/ث، ~21 ثانية. مؤشر يكتب اسم محل فيطلع عالمه وموقعه الحقيقي: ملعقة، ميقات، بتلة، وبعدها مواقع ثانية بسرعة، ثم ينمسح كل شي.
الجملة الأخيرة: «اكتب اسم محلك في التعليقات، ونوريك شكل موقعك — لأول 10 محلات».

## كيف مبني
- `capture/` — تصوير المواقع لقطة بلقطة بـ Playwright (ساعة ثابتة).
- `worlds/` — العوالم الثلاثة بـ Remotion على طريقة video-shotcraft. الغالق متكيّف: عينات أكثر في الحركة السريعة، و`avg.py` يدمجها.
- `gen.py` — يولّد مشروع HyperFrames: السؤال، المواقع السريعة، النهاية، الموسيقى والمؤثرات. HyperFrames يطلّع الفيديو النهائي.
- `ren.sh b` يشغّل كل الخطوات. المسارات داخل السكربتات تشير لمجلد مؤقت، عدّلها قبل التشغيل. `worlds/Film.tsx` يحتاج `fonts.json` (Baloo Bhaijaan 2 و El Messiri بصيغة base64).

## الصوت
- الموسيقى: House Vibez (Mixkit، من مكتبة video-shotcraft)، 122 نبضة.
- المؤثرات: Pixabay (من HyperFrames) و Mixkit. الملفات الأصلية ما انحفظت هني.

## Timing

`warp.py` maps the choreography beats to a 92 BPM song ("Boom Clap", Charli XCX): each shop world opens on a "Boom" (0.87 s, then every 5.22 s). It writes `worlds/warp.json`. `gen.py` mixes the song; `gen.py sfx` builds the effects-only version, for adding the song inside the app. The song file is not in the repo.

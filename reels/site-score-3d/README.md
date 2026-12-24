# موقعك كم من 10؟ (نسخة 3D)

ريل 18.8 ثانية، 1080×1920، 30 فريم. المشاهد Blender (Cycles)، والتركيب والكلام HyperFrames + GSAP، والمؤثرات من SFX Kit by Wyzowl (CC0).

| ملف | شو يسوي |
|---|---|
| `lib.py` | الأدوات المشتركة: علب الهدايا، الشرايط، الأرقام، مكعب التقييم، العبور من الصفر |
| `sA…sJ.py` | المشاهد بالترتيب: A السؤال، B الصور، D السعر، E السلة، F الدفع، G تم الاستلام، H ‏10/10 و500، J التعليقات |
| `sim.py` | فيزياء سقوط الهدايا والتعليقات (MuJoCo) |
| `mkfont.py`, `mktex.py`, `tex.js`, `texf.js`, `phone.js` | تجهز الأرقام والصور وشاشة المتجر |
| `sfx.py` | يحط المؤثرات على الحركات |
| `hf/index.html` | التركيب النهائي والكلام |

الترتيب: `mkfont` ← `mktex` ← `tex.js` ← `texf.js` ← `phone.js` ← `sim.py E H J` ← فريم 0 من B وJ إلى `tx/B0.png` و`tx/J0.png` ← `python sX.py anim` لكل مشهد ← فيديو لكل مشهد في `hf/v` ← `sfx.py` ← `hyperframes render`.

`python sX.py still 10,20 50` يطلع فريمات تجربة، و`draft` مسودة سريعة. صور Blender: `pip install bpy mujoco uharfbuzz fonttools skia-pathops opencv-python-headless`.

`phone.js` و`sfx.py` فيهم مسارات محلية لصفحات المتجر ولملفات الأصوات، غيّرها قبل التشغيل. و`texf.js` ياخذ صفوف الدفع من نسخة قديمة من `hf/index.html`.

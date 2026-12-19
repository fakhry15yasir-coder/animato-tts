import os, sys, math
os.environ['OPENCV_IO_ENABLE_OPENEXR'] = '1'
import cv2, numpy as np

D = os.path.dirname(os.path.abspath(__file__))
O = os.path.join(D, 'out3')
F0 = int(sys.argv[1]) if len(sys.argv) > 1 else 1
F1 = int(sys.argv[2]) if len(sys.argv) > 2 else 480
FPS = 24

plate = cv2.imread(os.path.join(O, 'plate.png'), cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535.0
uv = np.load(os.path.join(O, 'uv.npy'))  # RGB: u, v, coverage
m = np.clip(uv[..., 2], 0, 1)
safe = np.maximum(m, 1e-4)
u = np.clip(uv[..., 0] / safe, 0, 1); v = np.clip(uv[..., 1] / safe, 0, 1)
SW, SH = 1340, 838
mapx = (u * (SW - 1)).astype(np.float32); mapy = ((1 - v) * (SH - 1)).astype(np.float32)
m3 = m[..., None]
Hh, Ww = plate.shape[:2]

# lens shading on screen: brighter centre-left like the phone shot
yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
shade = 1.0 - 0.16 * (((xx - SW * 0.45) / SW) ** 2 * 2.2 + ((yy - SH * 0.5) / SH) ** 2 * 1.4)
shade = shade[..., None]

txt = cv2.imread(os.path.join(O, 'text.png'), cv2.IMREAD_UNCHANGED).astype(np.float32) / 255.0
TY = 1115

rng = np.random.default_rng(1)
def shake(t):
    # slow drift + micro jitter, like a phone held by hand
    x = 9 * math.sin(t * 0.37 + 1.1) + 5 * math.sin(t * 0.91 + 0.3) + 1.6 * math.sin(t * 3.7) + 0.8 * math.sin(t * 7.3 + 2)
    y = 7 * math.sin(t * 0.29 + 2.0) + 4 * math.sin(t * 1.13) + 1.4 * math.sin(t * 4.1 + 1) + 0.7 * math.sin(t * 8.1)
    r = 0.35 * math.sin(t * 0.43 + 0.5) + 0.12 * math.sin(t * 2.3)
    return x, y, r

def tone(img):
    # display referred -> slightly lifted, rolled highlights like a phone filming a monitor
    x = img * 0.92 + 0.035
    return 1 - (1 - np.clip(x, 0, 1)) ** 1.08

os.makedirs(os.path.join(O, 'c'), exist_ok=True)
for f in range(F0, F1 + 1):
    t = (f - 1) / FPS
    src = cv2.imread(os.path.join(D, 'scr2', f'f{f:04d}.jpg')).astype(np.float32) / 255.0
    src = cv2.resize(src, (SW, SH), interpolation=cv2.INTER_AREA)
    src = tone(src) * shade
    scr = cv2.remap(src, mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    out = plate * (1 - m3) + scr * m3
    # screen glow / bloom
    lit = scr * m3
    g1 = cv2.GaussianBlur(lit, (0, 0), 18); g2 = cv2.GaussianBlur(lit, (0, 0), 70)
    out = 1 - (1 - out) * (1 - np.clip(g1 * 0.10 + g2 * 0.16, 0, 1))
    # text overlay (3.3 s - 6.3 s), quick fade
    a = 0.0
    if 3.3 <= t <= 6.3:
        a = min(1, (t - 3.3) / 0.12, (6.3 - t) / 0.12)
    if a > 0:
        ta = txt[..., 3:4] * a
        out[TY:TY + txt.shape[0], :txt.shape[1]] = out[TY:TY + txt.shape[0], :txt.shape[1]] * (1 - ta) + txt[..., :3] * ta
    # handheld camera
    sx, sy, sr = shake(t)
    M = cv2.getRotationMatrix2D((Ww / 2, Hh / 2), sr, 1.035)
    M[0, 2] += sx; M[1, 2] += sy
    out = cv2.warpAffine(out, M, (Ww, Hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # sensor grain (stronger in the dark)
    lum = out.mean(axis=2, keepdims=True)
    n = rng.normal(0, 1, (Hh, Ww, 1)).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), 0.8)[..., None]
    out = out + n * (0.012 + 0.02 * (1 - lum))
    cv2.imwrite(os.path.join(O, 'c', f'{f:04d}.jpg'), np.clip(out * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
    if f % 40 == 0: print('C', f, flush=True)

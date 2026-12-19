import cv2, numpy as np, os, sys
P = cv2.imread('g1.png').astype(np.float32) / 255
P = cv2.resize(P, (1080, 1920), interpolation=cv2.INTER_CUBIC)
PAD = 60; W = 1080 + PAD; SH = 0
P = cv2.copyMakeBorder(P, 0, 0, 0, PAD, cv2.BORDER_REFLECT)
b, g, r = P[..., 0], P[..., 1], P[..., 2]
key = np.clip((g - np.maximum(r, b) - 0.25) / 0.35, 0, 1)
m = (key > 0.5).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
c = max(cs, key=cv2.contourArea); M = np.zeros_like(m); cv2.drawContours(M, [c], -1, 1, -1)
xs = np.where(M.any(0))[0]; XL, XR = xs.min(), 1079
cols = np.arange(XL + 3, 1076)
top = np.array([np.argmax(M[:, x]) for x in cols]); bot = np.array([1919 - np.argmax(M[::-1, x]) for x in cols])
pt = np.polyfit(cols, top, 2); pb = np.polyfit(cols, bot, 2)
U_R = float(sys.argv[3]) if len(sys.argv) > 3 else 0.80
X = np.arange(W, dtype=np.float32)
T = np.polyval(pt, X); B = np.polyval(pb, X)
hh = np.maximum(B - T, 1)
XE = 1010
cs_ = np.concatenate([[0], np.cumsum(1 / hh[XL:XE])]); A_ = cs_[-1]
uu = np.ones(W, np.float32)
uu[:XL] = 0; uu[XL:XE] = cs_[:-1] / A_
uu = np.clip(uu, 0, 1)
# despilled plate: neutral/warm instead of green
gd = np.minimum(g, np.maximum(r, b) * 1.05)
lum = (0.3 * r + 0.59 * g + 0.11 * b)
base = np.stack([b, gd, r], -1)
base = base + (lum - (0.3 * r + 0.59 * gd + 0.11 * b))[..., None] * np.array([0.85, 0.92, 1.0], np.float32) * 0.9
YY = np.arange(1920, dtype=np.float32)[:, None]
dark = ((YY > B[None] + 9) & (YY < B[None] + 140)).astype(np.float32)
dark[:, :XL + 1] = np.maximum(dark[:, :XL + 1], (YY > B[None] + 2)[:, :XL + 1].astype(np.float32))
dark = cv2.GaussianBlur(dark, (0, 0), 3)
base = base * (1 - 0.88 * dark[..., None])
XX = np.arange(W, dtype=np.float32)[None]
MM = cv2.imread('mmask.png', 0)
MM = cv2.copyMakeBorder(MM, 0, 0, 0, PAD, cv2.BORDER_CONSTANT)
mm = np.exp(-(((XX - 915) / 150) ** 2 + ((YY - 1690) / 120) ** 2))
spr = base + (np.clip(base, 0, 1) ** 0.8 - base) * 0.9 * mm[..., None] + base * 0.35 * mm[..., None]
ma = cv2.GaussianBlur(MM.astype(np.float32) / 255, (0, 0), 1.2)[..., None]
hole = cv2.dilate(MM, np.ones((13, 13), np.uint8))
b8 = (np.clip(base, 0, 1) * 255).astype(np.uint8)
base_h = cv2.inpaint(b8, hole, 9, cv2.INPAINT_TELEA).astype(np.float32) / 255
_src = cv2.warpAffine(base, np.float32([[1, 0, 205], [0, 1, 0]]), (W, 1920), borderMode=cv2.BORDER_REFLECT)
_hm = cv2.GaussianBlur(hole.astype(np.float32) / 255, (0, 0), 6)[..., None]
_lo = cv2.GaussianBlur(_src, (0, 0), 25); _lh = cv2.GaussianBlur(base_h, (0, 0), 25)
base_h = base_h * (1 - _hm) + (_src - _lo + _lh) * _hm
sh_m = cv2.GaussianBlur(MM.astype(np.float32) / 255, (0, 0), 14)[..., None]
import json
CUR = json.load(open('../intro/cur.json'))
def mouse_off(j, t):
    # rest position: pushed right so only part of the mouse is in frame
    rx, ry = 215.0, 20.0
    if j <= NI:
        cx, cy = CUR[isrc(j) - 1]
        dx, dy = (cx - 800) * 0.06, (cy - 330) * 0.07
        w = 1.0
    else:
        tr = t - NI / 24
        dx = 14 * np.sin(tr * 0.7 + 0.4) + 6 * np.sin(tr * 1.9)
        dy = 8 * np.sin(tr * 0.55 + 1.3) + 3 * np.sin(tr * 2.3)
        cx, cy = CUR[NIS - 1]
        ex, ey = (cx - 800) * 0.06, (cy - 330) * 0.07
        w = np.clip(1 - tr / 1.2, 0, 1); w = w * w * (3 - 2 * w)
        dx, dy = ex * w + dx * (1 - w), ey * w + dy * (1 - w)
    return rx + dx, ry + dy
alpha = np.clip(cv2.GaussianBlur(key, (0, 0), 0.7), 0, 1)[..., None]
yy = np.arange(1920, dtype=np.float32)[:, None]
vv = (yy - T[None]) / (B - T)[None]
txt = cv2.imread('../bl3d/out3/text.png', cv2.IMREAD_UNCHANGED)
N = 497
NIS = 274
NI = 160
def isrc(j):
    return min(NIS, max(1, round((j - 1) * (NIS - 1) / (NI - 1)) + 1))
pov = cv2.imread('../intro/pov.png', cv2.IMREAD_UNCHANGED)
F0, F1 = int(sys.argv[1]), int(sys.argv[2])
os.makedirs('c', exist_ok=True)
rng = np.random.default_rng(F0)
for j in range(F0, F1 + 1):
    if j <= NI:
        s = cv2.imread(f'../intro/ff/f{isrc(j):04d}.jpg').astype(np.float32) / 255
    else:
        jj = j - NI
        si = min(500, max(1, round((jj - 1) * 500 / N) + 1))
        s = cv2.imread(f'../real/scr5/f{si:04d}.jpg').astype(np.float32) / 255
    sh, sw = s.shape[:2]
    mx = np.broadcast_to(uu[None] * (sw - 1), (1920, W)).astype(np.float32)
    my = (vv * (sh - 1)).astype(np.float32)
    scr = cv2.remap(s, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    scr = cv2.GaussianBlur(scr, (0, 0), 0.5) * 0.95 + 0.015
    # vignette across curved panel
    scr *= (1 - 0.12 * np.clip(vv, 0, 1) ** 2)[..., None]
    t = (j - 1) / 24
    ox, oy = mouse_off(j, t)
    Tm = np.float32([[1, 0, ox], [0, 1, oy]])
    sp = cv2.warpAffine(spr, Tm, (W, 1920))
    a_ = cv2.warpAffine(ma, Tm, (W, 1920))[..., None]
    sd = cv2.warpAffine(sh_m, Tm + np.float32([[0, 0, 6], [0, 0, 12]]), (W, 1920))[..., None]
    bf = base_h * (1 - 0.55 * sd)
    bf = bf * (1 - a_) + sp * a_
    out = bf * (1 - alpha) + scr * alpha
    # light from screen onto the room (warm-ish, uses screen colour)
    mean = (scr * alpha).sum((0, 1)) / max(alpha.sum(), 1)
    lit = lum[..., None] * mean[None, None] * 0.0
    bl1 = cv2.GaussianBlur(scr * alpha, (0, 0), 12) * 0.12
    bl2 = cv2.GaussianBlur(scr * alpha, (0, 0), 60) * 0.10
    out = 1 - (1 - out) * (1 - bl1) * (1 - bl2)
    t = (j - 1) / 24
    tr = t - NI / 24
    for tt, (a0, a1) in ((txt, (3.3, 6.3)), (pov, (0.25 - NI / 24, -0.15))):
        pass
    tp = np.clip(min((t - 0.25) / 0.2, (NI / 24 - 0.15 - t) / 0.2), 0, 1)
    if tp > 0:
        y0 = int(B[540 + SH] + 40)
        al = pov[..., 3:4].astype(np.float32) / 255 * tp
        out[y0:y0 + pov.shape[0], SH:SH + 1080] = out[y0:y0 + pov.shape[0], SH:SH + 1080] * (1 - al) + pov[..., :3].astype(np.float32) / 255 * al
    ta = np.clip(min((tr - 3.3) / 0.15, (6.3 - tr) / 0.15), 0, 1)
    if ta > 0:
        y0 = int(B[540 + SH] + 40)
        al = txt[..., 3:4].astype(np.float32) / 255 * ta
        out[y0:y0 + txt.shape[0], SH:SH + 1080] = out[y0:y0 + txt.shape[0], SH:SH + 1080] * (1 - al) + txt[..., :3].astype(np.float32) / 255 * al
    # handheld motion + slow push
    sx = 9 * np.sin(t * 0.83 + 1) + 5 * np.sin(t * 1.9 + 2) + 2 * np.sin(t * 4.1)
    sy = 8 * np.sin(t * 0.71 + 3) + 4 * np.sin(t * 2.3 + 1) + 2 * np.sin(t * 3.7 + 4)
    rot = 0.35 * np.sin(t * 0.6 + 0.5) + 0.12 * np.sin(t * 1.7)
    scl = 1.045 + 0.02 * (t / 27.4)
    A = cv2.getRotationMatrix2D((540, 960), rot, scl); A[0, 2] += sx - SH; A[1, 2] += sy
    out = cv2.warpAffine(out, A, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    n = cv2.GaussianBlur(rng.normal(0, 0.014, (1920, 1080)).astype(np.float32), (0, 0), 0.8)
    out = np.clip(out + n[..., None], 0, 1)
    cv2.imwrite(f'c/{j:04d}.jpg', (out * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])

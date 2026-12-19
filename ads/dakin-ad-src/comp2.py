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
alpha = np.clip(cv2.GaussianBlur(key, (0, 0), 0.7), 0, 1)[..., None]
yy = np.arange(1920, dtype=np.float32)[:, None]
vv = (yy - T[None]) / (B - T)[None]
# ---------- choc ad: beat-cut angles ----------
S = 1.5
WS, HS = int(W * S), int(1920 * S)
alphaS = cv2.resize(alpha[..., 0], (WS, HS), interpolation=cv2.INTER_LINEAR)[..., None]
xsS = (np.arange(WS, dtype=np.float32) + 0.5) / S - 0.5
uuS = np.interp(xsS, np.arange(W), uu).astype(np.float32)
vvS = cv2.resize(vv.astype(np.float32), (WS, HS), interpolation=cv2.INTER_LINEAR)
vig = (1 - 0.12 * np.clip(vvS, 0, 1) ** 2)[..., None]
DK = '../dk/'
bad = cv2.imread(DK + 'simple.jpg').astype(np.float32) / 255
TW = cv2.imread(DK + 't_without.png', cv2.IMREAD_UNCHANGED)
TH = cv2.imread(DK + 't_with.png', cv2.IMREAD_UNCHANGED)
TE = cv2.imread(DK + 't_end.png', cv2.IMREAD_UNCHANGED)
DROP = 6.80
SLOW = float(os.environ.get('SLOW', '1'))
OUT = os.environ.get('OUTDIR', 'c2')
BEATS = [DROP + (b - DROP) / SLOW for b in [6.80, 7.34, 7.87, 8.41, 8.93, 9.48, 10.01, 10.54, 11.44]]
END = BEATS[-1] + 2.06 / SLOW
# shots: (cx, cy, zoom, rot, zoom drift) in 1080-plate coords
FRONT = (560, 920, 1.08)
# per beat-segment: 'front' or angle plate + slow pan (px over the shot)
PLAN = ['front', 'front', ('left2', (-30, 0)), ('top2', (0, 20)), ('right2', (30, 0)), ('low2', (-25, 0)),
        'front', ('right2', (-30, 0)), ('left2', (30, 0)), 'front']
def seg(t):
    k = 0
    for i, b_ in enumerate(BEATS):
        if t >= b_: k = i + 1
    t0 = 0 if k == 0 else BEATS[k - 1]
    t1 = BEATS[k] if k < len(BEATS) else END
    return k, (t - t0) / (t1 - t0)
sys.path.insert(0, '../ang')
import angles
def mouse2(t):
    return 215 + 16 * np.sin(t * 0.9 + 0.4) + 7 * np.sin(t * 2.1), 20 + 8 * np.sin(t * 0.6 + 1.3) + 3 * np.sin(t * 2.5)
def over(out, im, y0, a):
    if a <= 0: return
    h = im.shape[0]; al = im[..., 3:4].astype(np.float32) / 255 * a
    out[y0:y0 + h] = out[y0:y0 + h] * (1 - al) + im[..., :3].astype(np.float32) / 255 * al
TOT = int(round(END * 24))
CAPEND = BEATS[-1] - 0.02 if os.environ.get('CAPHOLD') else BEATS[2]
def cap_with(out, t):  # «موقعك مع فخري ستوديو», held across the first two drop shots
    ah = float(np.clip(min((t - DROP) / 0.06, (CAPEND - t) / 0.12), 0, 1))
    if ah > 0:
        prof = np.exp(-((np.arange(1920) - 1440) / 170.0) ** 2).astype(np.float32)[:, None, None]
        out = out * (1 - 0.5 * ah * prof)
        over(out, TH, 1270, ah)
    return out
SEGSRC = {4:'s4',5:'s5',6:'s6',7:'s7',8:'s8',9:'s9'}
SEGN = {d: len(os.listdir(DK + d)) for d in SEGSRC.values()}
F0, F1 = int(sys.argv[1]), int(sys.argv[2])
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(F0)
for j in range(F0, F1 + 1):
    t = (j - 1) / 24
    if t < DROP:
        s = bad
    else:
        kb, _ = seg(t)
        if kb >= 4:
            sd = SEGSRC[kb]; nmax = SEGN[sd]
            k = min(nmax, int((t - BEATS[kb - 1]) * 24 * SLOW) + 1)
            s = cv2.imread(DK + f'{sd}/f{k:04d}.jpg').astype(np.float32) / 255
        else:
            k = min(175, int(round((t - DROP) * 24 * SLOW)) + 1)
            s = cv2.imread(DK + f'site2/f{k:04d}.jpg').astype(np.float32) / 255
    kk, uk = seg(t)
    if PLAN[kk] != 'front':
        out = angles.render(PLAN[kk][0], s, t, uk, PLAN[kk][1])
        out = cap_with(out, t)
        n = cv2.GaussianBlur(rng.normal(0, 0.014, (1920, 1080)).astype(np.float32), (0, 0), 0.8)
        out = np.clip(out + n[..., None], 0, 1)
        cv2.imwrite(f'{OUT}/{j:04d}.jpg', (out * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
        continue
    sh, sw = s.shape[:2]
    mx = np.broadcast_to(uuS[None] * (sw - 1), (HS, WS)).astype(np.float32)
    scr = cv2.remap(s, mx, vvS * (sh - 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    scr = cv2.GaussianBlur(scr, (0, 0), 0.6) * 0.95 + 0.015
    scr *= vig
    ox, oy = mouse2(t)
    Tm = np.float32([[1, 0, ox], [0, 1, oy]])
    sp = cv2.warpAffine(spr, Tm, (W, 1920))
    a_ = cv2.warpAffine(ma, Tm, (W, 1920))[..., None]
    sd = cv2.warpAffine(sh_m, Tm + np.float32([[0, 0, 6], [0, 0, 12]]), (W, 1920))[..., None]
    bf = base_h * (1 - 0.55 * sd)
    bf = bf * (1 - a_) + sp * a_
    bfS = cv2.resize(bf, (WS, HS), interpolation=cv2.INTER_CUBIC)
    out = bfS * (1 - alphaS) + scr * alphaS
    sm = cv2.resize(scr * alphaS, (WS // 4, HS // 4), interpolation=cv2.INTER_AREA)
    bl1 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 4.5), (WS, HS)) * 0.12
    bl2 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 22), (WS, HS)) * 0.10
    out = 1 - (1 - out) * (1 - bl1) * (1 - bl2)
    k, u = seg(t)
    sx = 4 * np.sin(t * 0.83 + 1) + 2 * np.sin(t * 1.9 + 2) + 1 * np.sin(t * 4.1)
    sy = 4 * np.sin(t * 0.71 + 3) + 2 * np.sin(t * 2.3 + 1) + 1 * np.sin(t * 3.7 + 4)
    cx, cy, z = FRONT
    z = z * (1 + 0.02 * u)
    A = cv2.getRotationMatrix2D((cx * S, cy * S), 0.12 * np.sin(t * 0.6 + 0.5), z / S)
    A[0, 2] += 540 - cx * S + sx; A[1, 2] += 960 - cy * S + sy
    out = cv2.warpAffine(out, A, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if k == len(PLAN) - 1:  # end card: dim + flash on the big hit
        uu_ = np.clip((t - BEATS[-1]) / 0.25, 0, 1)
        out = out * (1 - 0.55 * uu_)
        fl = np.exp(-(t - BEATS[-1]) / 0.08)
        out = out + (1 - out) * 0.55 * fl
    # captions
    over(out, TW, 1270, np.clip(min((t - 0.3) / 0.25, (DROP - 0.02 - t) / 0.08), 0, 1))
    out = cap_with(out, t)
    over(out, TE, 1180, np.clip((t - BEATS[-1]) / 0.12, 0, 1))
    n = cv2.GaussianBlur(rng.normal(0, 0.014, (1920, 1080)).astype(np.float32), (0, 0), 0.8)
    out = np.clip(out + n[..., None], 0, 1)
    cv2.imwrite(f'{OUT}/{j:04d}.jpg', (out * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])

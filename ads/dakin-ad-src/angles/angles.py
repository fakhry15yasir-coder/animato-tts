import cv2, numpy as np, os, sys
from scipy.ndimage import median_filter, gaussian_filter1d
DK = '../dk/'
def prep(name):
    P = cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.png')).astype(np.float32) / 255
    P = cv2.resize(P, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    b, g, r = P[..., 0], P[..., 1], P[..., 2]
    key = np.clip((g - np.maximum(r, b) - 0.25) / 0.35, 0, 1)
    m = (key > 0.5).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea); M = np.zeros_like(m); cv2.drawContours(M, [c], -1, 1, -1)
    cols = np.where(M.sum(0) > 3)[0]; x0, x1 = cols.min(), cols.max()
    X = np.arange(x0, x1 + 1)
    top = np.array([np.argmax(M[:, x]) for x in X], np.float32)
    bot = np.array([1919 - np.argmax(M[::-1, x]) for x in X], np.float32)
    top = gaussian_filter1d(median_filter(top, 15), 6); bot = gaussian_filter1d(median_filter(bot, 15), 6)
    T = np.interp(np.arange(1080), X, top); B = np.interp(np.arange(1080), X, bot)
    h = np.maximum(B - T, 1)
    w = 1 / h; w[:x0] = 0; w[x1 + 1:] = 0
    uu = np.cumsum(w); uu = (uu - uu[x0]) / (uu[x1] - uu[x0]); uu = np.clip(uu, 0, 1).astype(np.float32)
    yy = np.arange(1920, dtype=np.float32)[:, None]
    vv = ((yy - T[None]) / h[None]).astype(np.float32)
    gd = np.minimum(g, np.maximum(r, b) * 1.05)
    lum = 0.3 * r + 0.59 * g + 0.11 * b
    base = np.stack([b, gd, r], -1)
    base = base + (lum - (0.3 * r + 0.59 * gd + 0.11 * b))[..., None] * np.array([0.85, 0.92, 1.0], np.float32) * 0.9
    base = np.clip(base, 0, 1)
    alpha = np.clip(cv2.GaussianBlur(key, (0, 0), 0.8), 0, 1)
    alpha = np.maximum(alpha, cv2.erode(M.astype(np.float32), np.ones((3, 3))))[..., None]
    # --- relight to match the front shot: dark room, screen is the only light ---
    lumb = base.mean(2, keepdims=True)
    sat = base - lumb
    hi = np.clip((lumb - 0.35) / 0.4, 0, 1)            # LEDs / bright highlights keep their colour
    alb = np.clip(lumb + sat * 0.55, 0, 1)             # albedo proxy, less teal
    tone = lambda x: np.clip(x, 0, 1) ** 1.9 * 1.25
    g = tone(lumb) * (1 + 0) ; g = g + (sat * (0.35 + 0.65 * hi)) * (tone(lumb) / np.maximum(lumb, 1e-3))
    g = np.clip(g, 0, 1)
    Y, X = np.mgrid[0:1920, 0:1080].astype(np.float32)
    vig = 1 - 0.45 * (((X - 540) / 700) ** 2 + ((Y - 900) / 1150) ** 2)
    g = g * np.clip(vig, 0.35, 1)[..., None]
    ec = np.clip(1 - 0.10 * (2 * uu[None] - 1) ** 2 - 0.06 * (2 * np.clip(vv, 0, 1) - 1) ** 2, 0, 1)[..., None]
    return dict(base=g.astype(np.float32), alb=alb.astype(np.float32), alpha=alpha, uu=uu, vv=vv, ec=ec.astype(np.float32))
PL = {n: prep(n) for n in ['left2', 'right2', 'top2', 'low2']}
def render(name, s, t, u, pan):
    d = PL[name]
    sh, sw = s.shape[:2]
    mx = np.broadcast_to(d['uu'][None] * (sw - 1), (1920, 1080)).astype(np.float32)
    scr = cv2.remap(s, mx, d['vv'] * (sh - 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    scr = cv2.GaussianBlur(scr, (0, 0), 0.6) * 0.95 + 0.015
    scr = scr * d['ec']
    sm = cv2.resize(scr * d['alpha'], (270, 480), interpolation=cv2.INTER_AREA)
    sp1 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 18), (1080, 1920))
    sp2 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 60), (1080, 1920))
    lit = d['base'] + d['alb'] * (sp1 * 0.55 + sp2 * 0.9)   # screen light falling on the room
    out = lit * (1 - d['alpha']) + scr * d['alpha']
    bl1 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 3), (1080, 1920)) * 0.16
    bl2 = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 15), (1080, 1920)) * 0.14
    out = 1 - (1 - out) * (1 - bl1) * (1 - bl2)
    # gentle camera drift (no zoom change), handheld
    ue = u * u * (3 - 2 * u)
    sx = pan[0] * (ue - 0.5) + 4 * np.sin(t * 0.83 + 1) + 2 * np.sin(t * 2.1)
    sy = pan[1] * (ue - 0.5) + 4 * np.sin(t * 0.71 + 3) + 2 * np.sin(t * 2.4)
    A = cv2.getRotationMatrix2D((540, 960), 0.15 * np.sin(t * 0.6), 1.05); A[0, 2] += sx; A[1, 2] += sy
    return cv2.warpAffine(out, A, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
if __name__ == '__main__':
    s = cv2.imread(DK + 'site2/f0060.jpg').astype(np.float32) / 255
    ims = [cv2.resize(render(n, s, 8.0, 0.5, (0, 0)), (288, 512)) for n in PL]
    cv2.imwrite('test.jpg', (np.hstack(ims) * 255).astype(np.uint8))

# ---- close framing on the screen, rendered at 2x for sharpness ----
S2 = 2
_CACHE = {}
def _hi(name):
    if name in _CACHE: return _CACHE[name]
    d = PL[name]
    W2, H2 = 1080 * S2, 1920 * S2
    xs = (np.arange(W2, dtype=np.float32) + 0.5) / S2 - 0.5
    uu2 = np.interp(xs, np.arange(1080), d['uu']).astype(np.float32)
    vv2 = cv2.resize(d['vv'], (W2, H2), interpolation=cv2.INTER_LINEAR)
    a2 = cv2.resize(d['alpha'][..., 0], (W2, H2), interpolation=cv2.INTER_LINEAR)[..., None]
    b2 = cv2.resize(d['base'], (W2, H2), interpolation=cv2.INTER_CUBIC)
    _CACHE[name] = (uu2, vv2, a2, b2)
    return _CACHE[name]
def render_close(name, s, t, u, crop, pan):
    uu2, vv2, a2, b2 = _hi(name)
    cx, cy, cw = crop            # in 1080-plate coords; cw = crop width
    ue = u * u * (3 - 2 * u)
    cx = cx + pan[0] * (ue - 0.5) + 3 * np.sin(t * 0.83 + 1)
    cy = cy + pan[1] * (ue - 0.5) + 3 * np.sin(t * 0.71 + 3)
    ch = cw * 16 / 9
    x0, y0 = int((cx - cw / 2) * S2), int((cy - ch / 2) * S2)
    w, h = int(cw * S2), int(ch * S2)
    x0 = max(0, min(x0, 1080 * S2 - w)); y0 = max(0, min(y0, 1920 * S2 - h))
    sl = (slice(y0, y0 + h), slice(x0, x0 + w))
    sh, sw = s.shape[:2]
    mx = np.broadcast_to(uu2[None, x0:x0 + w] * (sw - 1), (h, w)).astype(np.float32)
    my = (vv2[sl] * (sh - 1)).astype(np.float32)
    scr = cv2.remap(s, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    scr = scr * 0.95 + 0.015
    a = a2[sl]; out = b2[sl] * (1 - a) + scr * a
    sm = cv2.resize(scr * a, (w // 8, h // 8), interpolation=cv2.INTER_AREA)
    bl = cv2.resize(cv2.GaussianBlur(sm, (0, 0), 4), (w, h)) * 0.12
    out = 1 - (1 - out) * (1 - bl)
    out = cv2.resize(out, (1080, 1920), interpolation=cv2.INTER_AREA)
    yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
    vig = 1 - 0.35 * (((xx - 540) / 700) ** 2 + ((yy - 960) / 1150) ** 2)
    return out * np.clip(vig, 0.5, 1)[..., None]

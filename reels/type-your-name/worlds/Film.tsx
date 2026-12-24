// "اكتب اسم محلك" — the three worlds (depth-layer + circle-iris + crash-zoom + typewriter cards)
import React from 'react';
import {AbsoluteFill, Easing, Img, staticFile, useCurrentFrame} from 'remotion';
import TOP from './top.json';
import WARP from './warp.json';
import FONTS from './fonts.json';
const A = (f: string) => staticFile('sn/' + f);
// film time runs on the song: seconds -> choreography beat
const B = (t: number) => {const x = Math.max(0, t) * WARP.hz, i = Math.min(WARP.b.length - 2, Math.floor(x)); return WARP.b[i] + (WARP.b[i + 1] - WARP.b[i]) * (x - i);};
const END = WARP.b.findIndex((b) => b >= 28) / WARP.hz;
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (x: number, a: number, b: number) => cl((x - a) / (b - a));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const io = Easing.bezier(0.7, 0, 0.18, 1), out = Easing.bezier(0.12, 0.8, 0.2, 1), inn = Easing.bezier(0.6, 0, 0.9, 0.4), io2 = Easing.bezier(0.45, 0, 0.2, 1);
const back = Easing.bezier(0.2, 1.35, 0.35, 1);
if (typeof document !== 'undefined') for (const n of ['Baloo', 'Messiri'] as const) {
  // bytes are inlined: a FontFace built from a buffer is ready at once, no network wait per tab
  const f = new FontFace(n, Uint8Array.from(atob(FONTS[n]), (c) => c.charCodeAt(0)), {weight: '400 800', unicodeRange: 'U+0600-06FF'});
  (document.fonts as any).add(f); f.load();
}
type Cam = {x: number; y: number; z: number; rx: number; ry: number; rz: number};
type W = {id: string; name: string; font: string; weight: number; size: number; col: string; right: number; cy: number; w: number; bg: string; a: number; type0: number; dt: number; flood: number; pull: [number, number]; rew: [number, number]; push: [number, number]; del: number; end: number; src: [number, number][]; scroll: [number, number][]; cam: Cam[]; camT: number[]};
const PHONE = {x: 195, y: 422, z: 2.02, rx: 0, ry: 0, rz: 0};
const macro = (w: {right: number; cy: number; w: number}): Cam => ({x: w.right - w.w / 2 - 1.5, y: w.cy + 5, z: Math.min(780 / w.w, 15.5), rx: 0, ry: 0, rz: 0});
const D: W[] = [
  {id: 'milaqa', name: 'ملعقة', font: 'Baloo', weight: 800, size: 28, col: 'rgb(110,15,43)', right: 368, cy: 34.8, w: 72, bg: '#F6C1CB',
    a: 0, type0: 0.0, dt: 0.36, flood: 1.75, pull: [3.4, 4.9], rew: [8.75, 9.6], push: [9.1, 10.35], del: 10.45, end: 11,
    src: [[5.0, 0.2], [5.7, 0.28], [6.35, 0.85], [6.7, 1.12], [7.35, 1.75], [7.7, 2.02], [8.35, 2.65], [8.75, 3]],
    scroll: [[0, 0], [.25, 0], [.75, 591], [1.15, 591], [1.65, 1182], [2.05, 1182], [2.55, 1773], [3, 1773]],
    camT: [4.9, 6.7, 8.7], cam: [{x: 195, y: 445, z: 2.0, rx: 0, ry: 0, rz: 0}, {x: 180, y: 448, z: 1.94, rx: 6, ry: -17, rz: 2.5}, {x: 210, y: 446, z: 2.0, rx: 5, ry: 15, rz: -2}]},
  {id: 'miqat', name: 'ميقات', font: 'Messiri', weight: 600, size: 30, col: 'rgb(32,26,20)', right: 370, cy: 36, w: 77.4, bg: '#C3D1DB',
    a: 11, type0: 11.05, dt: 0.2, flood: 12, pull: [13.3, 14.4], rew: [17.8, 18.4], push: [18.05, 19.05], del: 19.1, end: 19.6,
    src: [[14.4, 0.2], [15.3, 1.0], [15.6, 1.2], [17.5, 2.75], [17.8, 2.9]],
    scroll: [[0, 0], [.2, 0], [1.0, 2450], [1.15, 2560], [2.6, 5000], [3, 5150]],
    camT: [14.4, 15.5, 17.8], cam: [{x: 195, y: 445, z: 2.0, rx: 0, ry: 0, rz: 0}, {x: 198, y: 432, z: 2.0, rx: 8, ry: 14, rz: -2}, {x: 192, y: 458, z: 2.08, rx: 10, ry: -14, rz: 2.5}]},
  {id: 'batla', name: 'بتلة', font: 'Baloo', weight: 700, size: 24, col: 'rgb(34,48,26)', right: 370, cy: 35.8, w: 35.3, bg: '#F6D3CF',
    a: 19.6, type0: 19.75, dt: 0.2, flood: 20.5, pull: [21.9, 23], rew: [99, 99], push: [99, 99], del: 99, end: 29,
    src: [[22.8, 0.1], [25.1, 2.5], [25.85, 3]],
    scroll: [[0, 0], [.2, 0], [2.4, 2250], [3, 2500]],
    camT: [23, 25.4, 28.6], cam: [{x: 195, y: 445, z: 2.0, rx: 0, ry: 0, rz: 0}, {x: 205, y: 430, z: 1.98, rx: 5, ry: 16, rz: -2.5}, {x: 192, y: 436, z: 2.0, rx: 3, ry: -9, rz: 1.5}]},
];
const pl = (k: [number, number][], x: number, e: (t: number) => number = (t) => t) => {if (x <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (x <= k[i][0]) return mix(k[i - 1][1], k[i][1], e((x - k[i - 1][0]) / (k[i][0] - k[i - 1][0]))); return k[k.length - 1][1];};
const q = (t: number) => (t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
const mc = (a: Cam, b: Cam, t: number): Cam => {const z = a.z * Math.pow(b.z / a.z, t), u = Math.abs(b.z / a.z - 1) < .3 ? t : (1 / z - 1 / a.z) / (1 / b.z - 1 / a.z); return {x: mix(a.x, b.x, u), y: mix(a.y, b.y, u), z, rx: mix(a.rx, b.rx, t), ry: mix(a.ry, b.ry, t), rz: mix(a.rz, b.rz, t)};};
const camAt = (w: W, b: number): Cam => {
  const m = macro(w);
  if (w.id === 'batla') m.x -= 6.4 * (1 - io2(seg(b, 19.75, 20.5))); // the caret starts where the last name left it
  if (b < w.pull[0]) return m;
  if (b < w.pull[1]) return mc(m, w.cam[0], io(seg(b, ...w.pull)));
  // smooth path through the phone views (blend of overlapping eases = no stop on the way)
  let c = w.cam[0]; for (let i = 1; i < w.cam.length; i++) c = mc(c, w.cam[i], io2(seg(b, w.camT[i - 1] - (i > 1 ? .5 : 0), w.camT[i] + .3)));
  return mc(c, m, io(seg(b, ...w.push)));
};
// going home: the page is flung back to its top in one swipe
const homeAt = (w: W, b: number) => seg(b, w.rew[0], w.rew[0] + .7);
const srcAt = (w: W, b: number) => (homeAt(w, b) >= 1 ? 0 : pl(w.src, b));
const MID = 0.47; // camera centre on the frame's height
const P3 = 2600;
// a prop flying from the depth past the lens. t 0..1
const Fly: React.FC<{src: string; t: number; x0: number; y0: number; x1: number; y1: number; s: number; r: number; near?: number; front?: boolean}> = ({src, t, x0, y0, x1, y1, s, r, near = 3.2, front = true}) => {
  if (t <= 0 || t >= 1) return null;
  const e = t * t * .55 + t * .45, k = mix(.26, near, Math.pow(e, 2.1));
  if (front !== k > .95) return null;
  const bl = Math.max(0, (k - 1.5) * 9) + Math.max(0, (.4 - k) * 8);
  return <Img src={A(src)} style={{position: 'absolute', left: 540 + mix(x0, x1, e) - s / 2, top: 900 + mix(y0, y1, e) - s / 2, width: s, transform: `scale(${k}) rotate(${r * t}deg)`, filter: `blur(${bl / Math.max(.5, k)}px) drop-shadow(0 14px 18px rgba(60,10,30,.18))`, opacity: seg(t, 0, .08)}} />;
};
const Props: React.FC<{w: W; b: number; front: boolean}> = ({w, b, front}) => <>{w.id === 'milaqa' && <>
        {[['b1', -160, 300, -900, -760, 300, 200], ['b7', 200, 260, 760, -900, 250, -260], ['b9', 60, 420, 560, 900, 260, 300], ['b1', -80, 460, -760, 1000, 280, -220], ['b2', 320, 190, 1000, -260, 240, 180], ['b9', 260, 340, 1150, 160, 240, -340]].map((f, i) => <Fly front={front} key={i} src={f[0] + '.webp'} t={seg(b, 1.9 + i * .14, 3.3 + i * .16)} x0={+f[1]} y0={+f[2]} x1={+f[3]} y1={+f[4]} s={+f[5]} r={+f[6]} />)}
        {[[5.75, 'b3', 'b2'], [6.75, 'b4', 'b2'], [7.75, 'b5', 'b8']].map(([t0, x, y], k) => [0, 1, 2, 3].map((i) => <Fly front={front} key={k + '' + i} src={(i % 2 ? y : x) + '.webp'} t={seg(b, +t0 + i * .06, +t0 + 1.15 + i * .1)} x0={[-120, 140, 160, -160][i]} y0={[-160, -200, 120, 100][i]} x1={[-820, 700, 860, -700][(i + k) % 4]} y1={[-820, -960, 640, 860][(i + k) % 4]} s={230} r={i % 2 ? 240 : -200} near={2.4} />))}
      </>}
      {w.id === 'miqat' && b > 12 && b < 14 && [['x_bezel', -300, 100, -1300, -500, 460, -70], ['x_move', 200, 420, 1000, 1200, 420, 90], ['x_dial', 100, -40, 900, -1200, 420, 50]].map((f, i) => <Fly front={front} key={i} src={f[0] + '.webp'} t={seg(b, 12.0 + i * .16, 13.3 + i * .16)} x0={+f[1]} y0={+f[2]} x1={+f[3]} y1={+f[4]} s={+f[5]} r={+f[6]} near={2.3} />)}
      {w.id === 'batla' && b > 20 && [['v_c1', -220, 300, -900, -800, 330, 160], ['v_y1', 200, 260, 820, -760, 280, -200], ['v_c3', 60, 380, 640, 980, 320, 220], ['v_w2', -60, 330, -720, 900, 260, -240], ['v_k1', 0, 250, -100, -1250, 260, 200], ['v_y3', 280, 330, 1200, 240, 280, -260], ['v_c2', -300, 340, -1250, 300, 320, 260], ['v_k3', 40, 420, 120, 1300, 240, 200]].map((f, i) => <Fly front={front} key={i} src={f[0] + '.webp'} t={seg(b, 20.6 + i * .13, 22.2 + i * .15)} x0={+f[1]} y0={+f[2]} x1={+f[3]} y1={+f[4]} s={+f[5]} r={+f[6]} near={2.8} />)}</>;
const World: React.FC<{w: W; b: number; bq: number; prev: string}> = ({w, b, bq, prev}) => {
  const c = camAt(w, b), m = macro(w);
  const st = srcAt(w, bq), fi = Math.round(cl(st, 0, 3) * 30), hm = homeAt(w, bq), sw = io2(homeAt(w, b)), scr = hm > 0 ? 844 * (1 - sw) : pl(w.scroll, st, q);
  const tc = ((TOP as any)[w.id][fi] as number[]).map((v, i) => mix(v, (TOP as any)[w.id][0][i], hm < 1 ? sw : 0));
  const fl = seg(b, w.flood, w.flood + .8), R = 2300 * io2(fl);
  const n = b < w.flood ? Math.floor((b - w.type0) / w.dt) + (w.a === 0 ? 2 : 1) : 99;
  const del = b > w.del ? Math.floor((b - w.del) / .1) + 1 : 0;
  const txt = w.name.slice(0, cl(Math.min(n, w.name.length) - del, 0, 9));
  const typing = b < w.type0 + w.dt * w.name.length + .1 || b > w.del - .1;
  const cur = c.z > 5 && b < w.push[1] + 9 ? (typing || Math.floor(b * 2) % 2 === 0 ? 1 : 0) : 0;
  const K = 10; // name is laid out 10x and scaled down: stays crisp in the macro
  const p = c.z / PHONE.z; const phoneIn = seg(b, w.pull[0], w.pull[0] + .3) * (1 - seg(b, w.push[1] - .6, w.push[1] - .28));
  // the phone's edge waits outside the frame and closes in: nothing ever fades
  const ext = 130 * (1 - io2(seg(b, w.pull[0] - .05, w.pull[0] + (w.pull[1] - w.pull[0]) * .62)) * (1 - io2(seg(b, mix(w.push[0], w.push[1], .4), w.push[1]))));
  const land = seg(b, w.flood + .05, w.pull[1]);
  const inv = (sx: number, sy: number) => [c.x + (sx - 540) / c.z, c.y + (sy - 1920 * MID) / c.z];
  // hero product: enters in screen space, lands on its true place in the page
  let hero: React.ReactNode = null;
  const e1 = out(seg(b, w.flood + .1, w.flood + 1.15)), e2 = io(seg(b, w.pull[0], w.pull[1]));
  if (w.id === 'milaqa' && b < 5.02 && b > w.flood) {
    const [hx, hy] = inv(540, mix(2600, 1490, e1) + Math.sin(b * 1.6) * 10 * (1 - e2));
    const s = mix(mix(1500, 860, e1) / c.z, 328.1, e2);
    hero = <Img src={A('bowl_a.webp')} style={{position: 'absolute', width: s, left: mix(hx, 195, e2) - s / 2, top: mix(hy, 291.1, e2) - s / 2, transform: `rotate(${mix(-150, -14, e1) + 14 * e2 + (b - 2.9) * 4 * (1 - e2) * seg(b, 2.9, 3)}deg)`, filter: `drop-shadow(0 ${26 / c.z}px ${30 / c.z}px rgba(120,20,50,.28))`}} />;
  }
  if (w.id === 'miqat' && b < w.pull[1] + .02 && b > w.flood) {
    const [hx, hy] = inv(mix(1700, 545, e1), mix(2100, 1500, e1) + Math.sin(b * 1.6) * 8 * (1 - e2));
    const k = mix(mix(1500, 940, e1) / c.z / 502.5, 1, e2), ox = 202.7, oy = 356.8;
    hero = <Img src={A('watch.webp')} style={{position: 'absolute', width: 390, height: 844, left: mix(hx, ox, e2) - ox, top: mix(hy, oy, e2) - oy, transformOrigin: `${ox}px ${oy}px`, transform: `scale(${k}) rotate(${mix(mix(70, 9, e1), 0, e2)}deg)`}} />;
  }
  const plate = w.id !== 'batla' && b < w.pull[1] + .02;
  const pop = w.id === 'batla' ? io2(seg(b, 25.9, 27)) : 0, popF = w.id === 'batla' ? Math.sin((b - 27) * 1.3) * seg(b, 27, 27.6) : 0;
  const parts = w.id === 'miqat' ? seg(b, 16.1, 17.2) * (1 - seg(b, 17.7, 18.0)) : 0;
  const dark = (tc[0] + tc[1] + tc[2]) / 3 < 110;
  const wallCol = `rgb(${tc.map((v) => Math.round(dark ? v * 1.35 + 8 : v)).join(',')})`;
  const pad = 9;
  return (
    <AbsoluteFill style={{clipPath: fl < 1 && w.flood > 0 ? undefined : undefined}}>
      <AbsoluteFill style={{background: prev}} />
      <AbsoluteFill style={{clipPath: `circle(${R}px at 540px ${1920 * MID - 60}px)`}}>
        <AbsoluteFill style={{background: wallCol}} />
        <AbsoluteFill style={{opacity: phoneIn, background: `radial-gradient(90% 60% at 50% 38%, rgba(255,255,255,${dark ? .1 : .34}), rgba(255,255,255,0) 60%), radial-gradient(120% 90% at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,${dark ? .4 : .13}) 100%)`}} />
        {/* flood wave: brighter ring runs ahead of the colour */}
        <div style={{position: 'absolute', left: 540 - R, top: 1920 * MID - 60 - R, width: 2 * R, height: 2 * R, borderRadius: '50%', boxShadow: `inset 0 0 ${120}px ${30}px rgba(255,255,255,${.55 * (1 - fl)})`}} />
        <AbsoluteFill style={{perspective: P3, perspectiveOrigin: `50% ${MID * 100}%`}}>
          <div style={{position: 'absolute', left: 540, top: 1920 * MID, width: 0, height: 0, transformStyle: 'preserve-3d', transform: `rotateX(${c.rx}deg) rotateY(${c.ry}deg) rotateZ(${c.rz}deg) scale(${c.z}) translate(${-c.x}px,${-c.y}px)`}}>
            {/* 15 Pro Max: titanium side keys (action, volume, power) */}
            {ext < 100 && [[0, 168, 30], [0, 226, 56], [0, 294, 56], [1, 250, 92]].map(([side, y, h]) => <div key={y} style={{position: 'absolute', left: side ? 390 + pad + ext - 1 : -pad - ext - 3, top: y, width: 4, height: h, borderRadius: 2, background: 'linear-gradient(90deg,#6d6963,#aaa59c,#6d6963)', transform: 'translateZ(-8px)'}} />)}
            {ext < 100 && [0, 1, 2, 3, 4].map((i) => <div key={i} style={{position: 'absolute', left: -pad - ext, top: -pad - ext, width: 390 + 2 * pad + 2 * ext, height: 844 + 2 * pad + 2 * ext, borderRadius: 62 + ext, background: i === 4 ? '#0b0b0d' : i === 0 ? '#1b1b1f' : '#8f8a81', transform: `translateZ(${-14 + i * 3}px)`, boxShadow: i === 0 ? `0 60px 90px -10px rgba(0,0,0,${dark ? .55 : .3}), 0 14px 26px rgba(0,0,0,.18)` : i === 4 ? 'inset 0 0 0 2.2px #a39e95, inset 0 0 0 3.1px #35332f' : undefined}} />)}
            {<div style={{position: 'absolute', left: -ext, top: -ext, width: 390 + 2 * ext, height: 844 + 2 * ext, borderRadius: 54 + ext, overflow: 'hidden', background: wallCol}}>{ext > .5 && phoneIn > 0 && [['0,-844', '1,-1'], ['390,0', '-1,1'], ['390,-844', '-1,-1']].map(([t, k]) => <Img key={t} src={A(plate ? `${w.id}_plate.jpg` : `${w.id}/${String(fi).padStart(3, '0')}.jpg`)} style={{position: 'absolute', left: ext + +t.split(',')[0], top: ext + +t.split(',')[1], width: 390, height: 844, transform: `scale(${k})`, opacity: phoneIn}} />)}
              <div style={{position: 'absolute', left: ext, top: ext, width: 390, height: 844, opacity: phoneIn}}>
              {!plate || b > w.pull[1] - .35 ? <Img src={A(`${w.id}/${String(fi).padStart(3, '0')}.jpg`)} style={{position: 'absolute', top: hm > 0 && hm < 1 ? 844 * sw : 0, width: 390, height: 844}} /> : null}
              {hm > 0 && hm < 1 && <Img src={A(`${w.id}/000.jpg`)} style={{position: 'absolute', top: -844 * (1 - sw), width: 390, height: 844}} />}
              {pop > 0 && <Img src={A('batla_plate.jpg')} style={{position: 'absolute', width: 390, height: 844}} />}
              {plate && <Img src={A(`${w.id}_plate.jpg`)} style={{position: 'absolute', width: 390, height: 844, opacity: 1 - seg(b, w.pull[1] - .3, w.pull[1])}} />}
            </div></div>}
            {/* Dynamic Island, true to size on a 390-wide screen */}
            {ext < 100 && <div style={{position: 'absolute', left: 138, top: 10 - ext, width: 114, height: 33.5, borderRadius: 17, background: '#000'}}><div style={{position: 'absolute', right: 10.5, top: 10.75, width: 12, height: 12, borderRadius: 6, background: 'radial-gradient(circle at 42% 38%,#2b3a63 0,#0d1226 45%,#05060a 75%)'}} /></div>}
          </div>
        </AbsoluteFill>
      </AbsoluteFill>
      <Props w={w} b={b} front={false} />
      <AbsoluteFill style={{perspective: P3, perspectiveOrigin: `50% ${MID * 100}%`}}>
        <div style={{position: 'absolute', left: 540, top: 1920 * MID, width: 0, height: 0, transformStyle: 'preserve-3d', transform: `rotateX(${c.rx}deg) rotateY(${c.ry}deg) rotateZ(${c.rz}deg) scale(${c.z}) translate(${-c.x}px,${-c.y}px)`}}>
          {scr < 66 && <div style={{position: 'absolute', left: w.right, top: w.cy - scr, width: 0, height: 0, transform: `scale(${1 / K})`}}>
            <div style={{position: 'absolute', right: 0, top: -30 * K, height: 60 * K, clipPath: scr > .5 ? `inset(${Math.max(0, scr + 30 - w.cy) * K}px -40px 0 -40px)` : undefined, display: 'flex', alignItems: 'center', direction: 'rtl', whiteSpace: 'nowrap', fontFamily: w.font, fontWeight: w.weight, fontSize: w.size * K, lineHeight: 1, color: w.col}}>
              {txt ? <span>{txt}</span> : null}<i style={{width: (w.id === 'batla' ? .0485 : .034) * w.w * K, height: w.size * (w.id === 'batla' ? .8 : .98) * K, marginRight: txt ? w.w * .05 * K : 0, background: w.col, opacity: cur, borderRadius: 4, flex: 'none', transform: `translateY(${w.size * -.04 * K}px)`}} />
            </div>
          </div>}
          {hero}
          {pop > 0 && <div style={{position: 'absolute', width: 390, height: 844, transformOrigin: '195px 290px', transform: `translateZ(${pop * 60}px) translate(${pop * 4}px,${-pop * 50 + popF * 2}px) scale(${1 + pop * .42}) rotate(${pop * -2.5 + popF * 1}deg)`, filter: `drop-shadow(0 ${pop * 16}px ${pop * 16}px rgba(40,50,20,${.32 * pop}))`}}><Img src={A('bouquet.webp')} style={{position: 'absolute', width: 390, height: 844}} /><div style={{position: 'absolute', top: 843, left: 0, width: 390, height: 260 * seg(pop, 0, .16), overflow: 'hidden'}}><Img src={A('bouquet.webp')} style={{position: 'absolute', left: 0, bottom: 0, width: 390, height: 84400, maxWidth: 'none'}} /></div></div>}
        </div>
      </AbsoluteFill>
      <Props w={w} b={b} front />
    </AbsoluteFill>
  );
};
const worldAt = (b: number) => (b < D[0].end ? 0 : b < D[1].end ? 1 : 2);
const PTS = [[0, 0], [390, 0], [0, 844], [390, 844], [195, 422], [332, 35]];
const proj = (c: Cam, p: number[]) => [540 + (p[0] - c.x) * c.z, 1920 * MID + (p[1] - c.y) * c.z];
// adaptive shutter: 180 degrees, one sample per ~9 px of travel
export const FRAMES = Math.round(END * 30);
export const SAMPLES: [number, number][] = [];
for (let f = 0; f < FRAMES; f++) {
  const b = B(f / 30), d = (B((f + .25) / 30) - B((f - .25) / 30)) / 2, w = D[worldAt(b)], A0 = camAt(w, b - d), A1 = camAt(w, b + d);
  let m = 0;
  for (const p of PTS) {const u = proj(A0, p), v = proj(A1, p); if (u[0] > -300 && u[0] < 1380 && u[1] > -300 && u[1] < 2220) m = Math.max(m, Math.hypot(u[0] - v[0], u[1] - v[1]));}
  let n = Math.ceil(m / 9);
  if (b > w.flood && b < w.flood + .7) n = Math.max(n, 12);
  if (b > w.flood && b < w.pull[1] + .6) n = Math.max(n, 6);
  if (w.id === 'milaqa' && b > 5.7 && b < 9.2) n = Math.max(n, 5);
  if (b > w.rew[0] && b < w.rew[0] + .7) n = Math.max(n, 16);
  if (w.id === 'batla' && b > 25.9 && b < 27) n = Math.max(n, 6);
  n = worldAt(b - d) !== worldAt(b + d) ? 1 : cl(n, 1, 18);
  for (let k = 0; k < n; k++) SAMPLES.push([f, n === 1 ? 0 : ((k + .5) / n - .5) * .5]);
}
export const Film: React.FC<{sub?: boolean}> = ({sub}) => {
  const fr = useCurrentFrame();
  const [f, o] = sub ? SAMPLES[fr] : [fr, 0];
  const b = B((f + o) / 30), bq = B(f / 30), i = worldAt(bq);
  return <World w={D[i]} b={b} bq={bq} prev={['#F5F0E8', `rgb(${(TOP as any).milaqa[0]})`, `rgb(${(TOP as any).miqat[0]})`][i]} />;
};

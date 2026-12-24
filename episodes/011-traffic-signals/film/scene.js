import { Flow, seg, lin, win, L } from '../../../kit/machine.js'; import { mixCam, lerp, clamp01 } from '../../../kit/stage.js';
const STEPS = [['Sense', '#F0B400', '#0E1E26'], ['Decide', '#7447C9'], ['Link', '#2B9E97'], ['Ride', '#1C7BD4']], C = (x, y, z, d, az, el) => ({ t: [x / 100, z / 100, -y / 100], az, el, d, fov: 30 }), YS = [0, 300, 600, 900], V = 70, GREEN = 6.2; let sig, net;
// green wave: signal i turns green when the platoon leader, driving at V, is about to reach it
const flat = c => m => { m.onBeforeCompile = () => {}; m.customProgramCacheKey = () => 'flat'; m.color.set(c); m.roughness = .85; };
export default {
  tune: { sand: flat('#C9A877'), concrete: flat('#B4B1A8') },
  build(c) { const M = c.M; for (let i = 0; i < 4; i++) for (const k of ['red', 'amber', 'green']) M.own(k + '_' + i); M.own('loop').own('cabinet'); sig = new Flow(c.group, [[52, -66, 1.4], [40, -66, 1.4], [28, -66, 1.4]], { n: 14, size: 1.5, color: '#FFE04A' }); net = new Flow(c.group, [[58, -66, 46], [50, 0, 100], [46, 150, 110], [44, 336, 100], [46, 480, 110], [44, 636, 100], [46, 780, 110], [44, 936, 100]], { n: 46, size: 4.4, color: '#FFE04A' }); },
  direct(t, c) {
    const a = c.s_sense.at, b = c.s_box.at, w = c.s_wave.at, e = c.s_end.at, s = { floor: -26, shadow: 13, fog: [30, 74], a, b, w, e, steps: t < a ? null : STEPS, pos: t < b ? lin(t, a, b) : t < w ? 1 + lin(t, b, w) : t < e ? 2 + lin(t, w, e) : 3 + .999 * lin(t, e, c.total) };
    s.T = c; s.cam = C(-20, lerp(60, 420, t / a), 20, 15, -58, 24);
    if (t >= a) { s.cam = mixCam(C(6, -70, 12, 8, -36, 20), C(4, -66, 2, 5.6, -30, 36), seg(t, a, a + 2.4)); s.cam = mixCam(s.cam, C(24, -40, 34, 7.4, -34, 13), seg(t, b - .4, b + 1.2)); }
    if (t >= w) { const lead = this.lead(t, w); s.cam = mixCam(C(0, 130, 30, 24, -64, 30), C(0, 470, 0, 34, -66, 40), seg(t, w, w + 3)); const f = C(-4, lead + 30, 20, 15.5, -70, 15); s.cam = mixCam(s.cam, f, seg(t, e - .4, e + 1.6)); }
    s.feel = win(t, a + 2.2, b + .4, .3); s.link = win(t, w + .4, e, .5);
    s.labels = [L(t, a + 1.4, b - .3, 'Wire loop', [28, -72, 1], { side: 'l', dy: 3, fill: '#F0B400' }), L(t, b + 1, w - .2, 'Controller', [66, -66, 32], { side: 'l', dy: 2 }), L(t, w + 1.8, w + 5.6, 'Green later', [0, 636, 90], { side: 'r', dy: -3, fill: '#2B9E97', color: '#fff' }), L(t, w + 1, w + 5.6, 'Green first', [0, 36, 90], { side: 'l', dy: -3, fill: '#2B9E97', color: '#fff' }), L(t, e + 3, e + 4.6, 'Too early', [0, 0, 18], { side: 'r', dy: -2, node: 'car_1', fill: '#D63A1E', color: '#fff' })]; return s;
  },
  lead: (t, w) => 40 + V * (t - w),
  pose({ M }, s, t) {
    const { a, b, w, e } = s; let gt; // colour of each signal
    const col = i => { if (t < a) return (t - i * 3 + .8 + 12) % 12 < 6 ? 'green' : 'red'; if (t < w) return i ? 'red' : t > b + 2.6 ? 'green' : 'red'; const at = w + (YS[i] - 40) / V - .7, u = t - at; return u < 0 ? 'red' : u < GREEN - (0) ? 'green' : u < GREEN + 1 ? 'amber' : 'red'; };
    for (let i = 0; i < 4; i++) { const k = col(i); for (const [n, h, off] of [['red', '#FF2A1A', '#3A1512'], ['amber', '#FFB000', '#3A2C10'], ['green', '#19E06A', '#10331F']]) { const m = M.mat(n + '_' + i), on = n === k; m.color.set(on ? h : off); m.emissive.set(h); m.emissiveIntensity = on ? 1.1 : 0; } }
    const L0 = this.lead(t, w); for (let i = 0; i < 12; i++) { const n = 'car_' + i, row = i >> 1, lane = i % 2 ? 17 : -17; let y, vis = true; if (t < a) y = 330 + V * t - 62 * row - (i % 2 ? 22 : 0); else if (t < w) { const go = Math.max(0, t - b - 2.9 - row * .5), stop = -62 - 58 * row, arr = clamp01((t - a - .6 - row * .3) / 1.7); y = i % 2 ? stop - 300 * (1 - arr) ** 2 : stop - 300 * (1 - clamp01((t - a - .1 - row * .3) / 1.7)) ** 2; y += 42 * Math.min(go, 1) ** 2 + 84 * Math.max(0, go - 1); } else { y = L0 - 60 * row - (i % 2 ? 20 : 0);
      if (i === 11) { const stopAt = 0; } }
      // one impatient driver: runs ahead of the wave, then has to stop at the next red
      if (i === 1 && t >= e) y = Math.max(y, Math.min(y + 230 * seg(t, e + 1, e + 3.4), 838));
      M.n[n].visible = vis && y > -320 && y < 1225; M.move(n, lane + (0) - M.n[n].userData.p.x, y + M.n[n].userData.p.z, 0); }
    for (let i = 0; i < 8; i++) { const n = 'cross_' + i, k = i % 4, d = i < 4 ? 1 : -1, red = col(k) === 'red'; let u; if (t < a) u = ((t * V + i * 137) % 700) - 350; else { const at = t < w ? -99 : w + (YS[k] - 40) / V - .7; const ph = t - at; u = t < w ? (k ? ((t * 80 + i * 150) % 700) - 350 : 60 + (t < b + 2.2 ? ((t * 90 + i * 120) % 400) : 400)) : ph < -1.2 ? ((t * 90 + i * 131) % 700) - 350 : ph > GREEN + 1.4 ? ((t * 90 + i * 131) % 700) - 350 : 999; const near = Math.abs(u) < 90; if (t >= w && ph > -2.6 && ph <= -1.2 && near) u = Math.sign(u) * 999; }
      M.n[n].visible = Math.abs(u) < 400 && (t < a ? col(k) === 'red' || Math.abs(u) > 60 : true); M.n[n].position.set(d * u, 0, -(YS[k] + d * -11)); M.n[n].rotation.set(0, d > 0 ? -Math.PI / 2 : Math.PI / 2, 0); }
    const m = M.mat('loop'); m.emissive.set('#FFB020'); m.emissiveIntensity = s.feel * (.6 + .4 * Math.sin(t * 14)); sig.update(-t * .9, s.feel); net.update(t * .35, s.link); const cb = M.mat('cabinet'); cb.emissive.set('#7447C9'); cb.emissiveIntensity = win(t, b + .4, w, .4) * .25;
  }
};

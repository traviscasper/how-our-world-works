import { seg, lin, L } from '../../../kit/machine.js'; import { mixCam, lerp } from '../../../kit/stage.js';
const STEPS = [['Hold', '#D63A1E'], ['Push', '#1C7BD4'], ['Slot in', '#F0B400', '#0E1E26'], ['Repeat', '#2E8B57']], C = (y, z, d, az, el, x = 0) => ({ t: [x / 100, z / 100, -y / 100], az, el, d, fov: 30 }), flat = c => m => { m.onBeforeCompile = () => {}; m.customProgramCacheKey = () => 'flat'; m.color.set(c); m.roughness = .85; }, N0 = 6;
export default {
  tune: { sand: flat('#C9A877'), concrete: flat('#B4B1A8') }, build(c) { c.S.camera.far = 400; },
  direct(t, c) {
    const a = c.s_hold.at, b = c.s_push.at, p = c.s_slot.at, e = c.s_again.at, s = { a, b, p, e, floor: null, shadow: t > e || t < a ? 16 : 8, fog: [60, 190], bg: '#B3C1C6', steps: t < a ? null : STEPS, pos: t < b ? lin(t, a, b) : t < p ? 1 + lin(t, b, p) : t < e ? 2 + lin(t, p, e) : 3 + .999 * lin(t, e, c.total) };
    s.gap = 106 * seg(t, b + .7, b + 3.8) - 6 * seg(t, p + 3.9, p + 4.4); s.inn = seg(t, p + 1.9, p + 3.5); s.up = seg(t, 0, a + 3.2); s.more = 5 * lin(t, e + .3, c.total + .5); s.top = N0 * 100 + s.gap + 100 * s.more;
    s.cam = mixCam(C(110, 470, 33, 24, 3), C(90, 480, 30, 28, 4), seg(t, 0, a)); s.cam = mixCam(s.cam, C(30, 525, 11.5, 34, 7), seg(t, a - .1, a + 1.7)); s.cam = mixCam(s.cam, C(25, 560, 11.5, 40, 6), seg(t, b, b + 3.4)); s.cam = mixCam(s.cam, C(40, 625, 10.5, 48, 9), seg(t, p, p + 1.6)); s.cam = mixCam(s.cam, C(90, 690, 46, 26, 3), seg(t, e - .2, e + 2));
    s.labels = [L(t, a + 1.7, b - .1, 'Steel cage', [29, 29, -150], { side: 'r', dy: 3, node: 'cage', fill: '#D63A1E', color: '#fff' }), L(t, a + 3.6, b - .1, 'Bolts out here', [23, -22, 0], { side: 'l', dy: -2, node: 'cage' }), L(t, b + 1.1, p - .1, 'Hydraulic ram', [0, -44, -100], { side: 'l', dy: 3, node: 'cage', fill: '#1C7BD4', color: '#fff' }), L(t, b + 2.6, p - .1, 'Gap', [20, 20, -50], { side: 'r', dy: 2, node: 'cage' }), L(t, p + .7, p + 4.2, 'Next piece', [22, 0, 60], { side: 'r', dy: 3, node: 'new_piece', fill: '#1C7BD4', color: '#fff' }), L(t, p + 4.5, e - .1, 'Bolted', [23, -20, 100], { side: 'l', dy: 3, node: 'new_piece', fill: '#F0B400' })]; return s;
  },
  pose({ M }, s, t) {
    const T = s.top, repeat = t > s.e + .3; for (let i = 0; i < 14; i++) M.show('mast_' + i, i < N0 || (repeat && i > N0 && 100 * (i + 1) <= T + .1)); for (const k of ['top', 'cage']) M.move(k, 0, 0, T); for (let i = 0; i < 22; i++) M.show('floor_' + i, 60 * (i + 1) <= T - 170);
    const lug = T - 60, base = 100 * Math.floor((T + .1 - (T > 700 ? 0 : s.gap)) / 100) - 195, foot = Math.min(base, lug - 130); M.move('ram_foot', 0, 0, foot); M.n.ram_cyl.scale.y = 1.5; M.move('ram_cyl', 0, -40, lug - 118); M.rod('ram_rod', [0, -40, foot], [0, -40, lug - 12]);
    const y = lerp(100, 0, s.inn), z = lerp(60, 495.5, s.up) + (t < s.p + 3.9 ? s.gap : 104.5); M.move('new_piece', 0, y, z); if (t > s.p + 3.9) M.move('new_piece', 0, 0, lerp(601.5, 600, seg(t, s.p + 3.9, s.p + 4.4)));
    const off = seg(t, s.a + 3.4, s.a + 4.4), hy = lerp(100, 330, seg(t, s.a + 4.2, s.b + 1.5)), hz = lerp(z + 136, T - 60, off); M.move('trolley', 0, hy, T); M.move('hook', 0, hy, hz); M.rod('rope', [0, hy, hz + 14], [0, hy, T + 52]);
  }
};

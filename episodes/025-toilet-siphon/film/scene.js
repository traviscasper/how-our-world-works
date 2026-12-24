import { Flow, Cloud, seg, lin, win, L } from '../../../kit/machine.js'; import { mixCam, lerp, clamp01 } from '../../../kit/stage.js';
const STEPS = [['Drop', '#1C7BD4'], ['Siphon', '#D63A1E'], ['Gurgle', '#C92C86'], ['Refill', '#F0B400', '#0E1E26']], C = (y, z, d, az = 12, el = 6) => ({ t: [0, z / 100, -y / 100], az, el, d, fov: 30 }), flat = c => m => { m.onBeforeCompile = () => {}; m.customProgramCacheKey = () => 'flat' + c; m.color.set(c); m.roughness = .85; }, rad = Math.PI / 180, Z0 = -92, DZ = 4; let rush, pull, fill, gurg, KL, KR;
export default {
  tune: { sand: flat('#C9A877'), concrete: flat('#B9C6C9') },
  build({ group, M }) {
    KL = Object.keys(M.n).filter(k => /^l_\d/.test(k)).map(k => [k, Z0 + DZ * +k.slice(2)]); KR = Object.keys(M.n).filter(k => /^r_\d/.test(k)).map(k => [k, Z0 + DZ * +k.slice(2)]);
    rush = new Flow(group, [[-14, 100, 215], [-14, 100, 172], [-14, 100, 142], [-14, 97, 120], [-14, 80, 112], [-14, 44, 111], [-14, 26, 100], [-14, 14, 60], [-14, -8, 10], [-14, -14, -40]], { n: 130, size: 4, spread: 13, color: '#1C7BD4' });
    pull = new Flow(group, [[-14, -50, 30], [-14, -22, -20], [-14, -8, -52], [-14, 14, -68], [-14, 40, -62], [-14, 51, -28], [-14, 58, 10], [-14, 68, 40], [-14, 85, 47], [-14, 101, 34], [-14, 107, -15], [-14, 110, -80], [-14, 110, -205]], { n: 150, size: 4, spread: 15, color: '#1C7BD4' });
    fill = new Flow(group, [[-20, 184, 262], [-20, 186, 240], [-20, 186, 158]], { n: 34, size: 3, spread: 5, color: '#1C7BD4' }); gurg = new Cloud(group, 60, { seed: 4 });
  },
  direct(t, c) {
    const a = c.s_drop.at, b = c.s_siphon.at, g = c.s_break.at, f = c.s_fill.at, s = { a, b, g, f, floor: null, shadow: 8, steps: t < a ? null : STEPS, pos: t < b ? lin(t, a, b) : t < g ? 1 + lin(t, b, g) : t < f ? 2 + lin(t, g, f) : 3 + .999 * lin(t, f, c.total) };
    s.press = seg(t, a + .5, a + 1) * (1 - seg(t, a + 2.2, a + 2.8)); s.open = seg(t, a + 1.1, a + 1.7) * (1 - seg(t, b + 2.2, b + 2.8)); s.tank = lerp(lerp(1, .04, lin(t, a + 1.5, b + 2.4)), 1, seg(t, g + .4, f + 6)); s.low = g + .7; // the moment air gets in
    s.bowl = lerp(lerp(lerp(30, 66, seg(t, a + 2.2, b + 1.8)), -62, seg(t, b + 3, s.low)), 30, seg(t, f, f + 5)); s.sy = t > b + 1.6 && t < s.low + .2; s.right = s.sy ? 66 : t < a + 2.2 || t > s.low + .2 ? Math.min(s.bowl, 30) : Math.min(s.bowl, 62);
    s.cam = mixCam(C(10, 92, 22, 22, 9), C(10, 90, 20, 14, 7), seg(t, 0, a)); s.cam = mixCam(s.cam, C(70, 200, 12, 14, 9), seg(t, a - .1, a + 1.2)); s.cam = mixCam(s.cam, C(10, 80, 16.5, 12, 7), seg(t, a + 2.6, a + 4)); s.cam = mixCam(s.cam, C(30, 0, 11.4, 12, 5), seg(t, b, b + 1.6)); s.cam = mixCam(s.cam, C(90, 208, 11.6, 16, 7), seg(t, f - .2, f + 1.4)); s.cam = mixCam(s.cam, C(10, 90, 20, 14, 7), seg(t, c.total - 1.6, c.total + .6));
    s.labels = [L(t, a + 1.4, a + 3, 'Rubber flap', [0, 86, 170], { side: 'l', dy: 3, fill: '#D63A1E', color: '#fff' }), L(t, a + 3.6, b - .1, 'Tank empties', [0, 130, 230], { side: 'r', dy: -3 }), L(t, b + 1.4, b + 4.2, 'Hidden bend', [0, 85, 50], { side: 'r', dy: -4, fill: '#F0B400' }), L(t, b + 4, g - .1, 'Falling water pulls', [0, 110, -60], { side: 'r', dy: 3, fill: '#1C7BD4', color: '#fff' }), L(t, g + .9, f - .1, 'Air gets in', [0, -14, -52], { side: 'l', dy: 3, fill: '#C92C86', color: '#fff' }), L(t, f + .8, 99, 'Float', [-10, 0, 8], { side: 'l', dy: -4, node: 'ball', fill: '#F0B400' }), L(t, f + 2, 99, 'Valve', [-10, 174, 266], { side: 'r', dy: -3, fill: '#1C7BD4', color: '#fff' })]; return s;
  },
  pose({ M }, s, t) {
    for (const [k, z] of KL) M.show(k, z < s.bowl - .5); for (const [k, z] of KR) M.show(k, z < s.right - .5); M.show('fall', s.sy); M.n.tank_water.scale.y = Math.max(.004, 1.5 * s.tank);
    const ph = -62 * s.open; M.spin('flap', 'x', ph); M.spin('handle', 'x', -16 * s.press); const f = ph * rad, h = 16 * s.press * rad, loop = [0, 122 - 30 * Math.cos(f) - 10 * Math.sin(f), 157 - 30 * Math.sin(f) + 10 * Math.cos(f)]; M.rod('chain', loop, [0, 146 - 56 * Math.cos(h), 292 + 56 * Math.sin(h)]);
    const lv = 151 + 150 * s.tank, th = Math.max(-58, Math.min(21, Math.asin(Math.max(-1, Math.min(1, (lv - 8 - 262) / 66))) / rad)), q = th * rad; M.spin('float', 'x', -th); M.n.ball.position.set(-20, 262 + 66 * Math.sin(q), -(172 - 66 * Math.cos(q)));
    rush.update(t * .62, clamp01(s.open * 1.6 - .5)); pull.update(t * .55, s.sy ? 1 : 0); fill.update(t * 1.2, th < 17 && t > s.g - 2 ? 1 : 0); const w = win(t, s.low - .2, s.f + .3, .3); gurg.update(w > .02, (i, d) => { const u = (d[0] + t * .9) % 1; return [-8, lerp(-14, 60, u) + 12 * (d[1] - .5), lerp(-50, 20, u * u) + 10 * (d[2] - .5) - 20 * Math.sin(u * 3.14), 3.4 * w * (.6 + d[3]) * Math.min(1, u * 6, (1 - u) * 6), '#FFFFFF']; });
  }
};

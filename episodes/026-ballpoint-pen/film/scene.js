import { Cloud, seg, lin, win, L } from '../../../kit/machine.js'; import { mixCam, lerp, clamp01 } from '../../../kit/stage.js';
const STEPS = [['Held in', '#1C7BD4'], ['Roll', '#F0B400', '#0E1E26'], ['Thick ink', '#D63A1E'], ['Cap', '#2E8B57']], C = (y, z, d, az = 10, el = 7) => ({ t: [0, z / 100, -y / 100], az, el, d, fov: 30 }), flat = c => m => { m.onBeforeCompile = () => {}; m.customProgramCacheKey = () => 'flat' + c; m.color.set(c); m.roughness = .8; }, INK = '#16308F', V = 62; let film, feed, leak;
export default {
  tune: { sand: flat('#C9A877'), graphite: flat(INK) },
  build({ group, M }) { film = new Cloud(group, 1500, { seed: 4 }); feed = new Cloud(group, 90, { seed: 7 }); leak = new Cloud(group, 120, { seed: 2 }); M.own('socket').own('ink').own('trail'); },
  direct(t, c) {
    const a = c.s_held.at, b = c.s_roll.at, p = c.s_thick.at, e = c.s_cap.at, s = { a, b, p, e, floor: null, shadow: 8, steps: t < a ? null : STEPS, pos: t < b ? lin(t, a, b) : t < p ? 1 + lin(t, b, p) : t < e ? 2 + lin(t, p, e) : 3 + .999 * lin(t, e, c.total) };
    const r = (x0, x1) => { const T = Math.max(0, Math.min(t, x1) - x0), k = .8; return V * (T < k ? T * T / (2 * k) : T - k / 2); }; s.dist = r(.6, a - .3) + r(b + .5, e + .5); s.thin = win(t, p + 2.1, e - .1, .4); s.up = seg(t, e + 1, e + 2.2); s.wig = win(t, a + 2.3, b - .3, .3);
    s.cam = mixCam(C(0, 190, 27, 24, 10), C(0, 90, 17, 16, 8), seg(t, 0, a)); s.cam = mixCam(s.cam, C(0, 14, 8, 12, 6), seg(t, a - .1, a + 1.5)); s.cam = mixCam(s.cam, C(-14, 6, 8.6, 14, 8), seg(t, b, b + 1.6)); s.cam = mixCam(s.cam, C(0, 22, 8.4, 10, 6), seg(t, p, p + 1.6)); s.cam = mixCam(s.cam, C(0, 40, 11.5, 14, 6), seg(t, e, e + 2));
    s.labels = [L(t, a + 1.3, b - .1, 'Ball', [58, 0, 0], { side: 'l', dy: 2 }), L(t, a + 1.9, b - .1, 'Socket', [1, 68, -14], { side: 'r', dy: 3, fill: '#1C7BD4', color: '#fff' }), L(t, b + 2.6, p - .1, 'Picks up ink', [30, 30, 50], { side: 'r', dy: -4, fill: '#F0B400' }), L(t, b + 3.6, p - .1, 'Lays it down', [17, -40, -58], { side: 'l', dy: 2, fill: '#16308F', color: '#fff' }), L(t, p + .9, p + 2.4, 'Thick as paste', [0, 0, 110], { side: 'l', dy: -3 }), L(t, p + 2.4, e, 'Thin ink leaks', [20, 66, -40], { side: 'r', dy: 3, fill: '#D63A1E', color: '#fff' }), L(t, e + 1.4, 99, 'Sealed', [1, 63, 8], { side: 'r', dy: 3, fill: '#2E8B57', color: '#fff' })]; return s;
  },
  pose({ M }, s, t) {
    const deg = s.dist / 60 * 57.3, w = 14 * Math.sin(t * 7) * s.wig; M.spin('ball', 'x', -deg - w); for (const k of ['paper', 'desk']) M.move(k, 0, 380 - s.dist, -110 * s.up); M.move('trail', 0, 0, -110 * s.up); M.n.trail.scale.z = Math.max(.001, s.dist / 100);
    // ink riding on the ball: wet from the ink down to the paper, nearly dry on the way back up
    film.update(true, (i, d) => { const p0 = -220 + 360 * d[0], q = p0 + deg + w, cs = 1 - 2 * d[1], sn = Math.sqrt(1 - cs * cs); if (q < -40) return null; const lap = ((q + 40) % 360 + 360) % 360 - 40, wet = lap < 180 ? 1 : (d[2] < .3 ? .7 : 0), A = lap * Math.PI / 180, x = 61 * cs; if (!wet) return null; return [x, 61 * sn * Math.sin(A), 61 * sn * Math.cos(A), 2.5 * wet, INK]; });
    const mv = t > s.b + .5 && t < s.e + .5 ? 1 : 0; feed.update(mv > 0, (i, d) => { const u = (d[0] + t * .35) % 1, z = lerp(330, 62, u), r = (z > 190 ? 48 : z > 150 ? lerp(18, 48, (z - 150) / 40) : 18) * d[1]; return [2, r * (d[2] < .5 ? -1 : 1), z, 2.2 * Math.min(1, u * 6, (1 - u) * 6), '#6F8BE8']; });
    leak.update(s.thin > .02, (i, d) => { const k = i % 2 ? 1 : -1, u = (d[0] + t * .8) % 1, a = lerp(55, 118, Math.min(1, u * 1.6)) * Math.PI / 180, x = -30 + 66 * d[1], R = 66; return u < .62 ? [x, k * R * Math.sin(a), R * Math.cos(a), 4.2 * s.thin, '#5FA8F5'] : [x, k * (58 + 26 * (u - .62) / .38 * d[2]), lerp(-31, -58, (u - .62) / .38), 4.6 * s.thin, '#5FA8F5']; });
    const m = M.mat('socket'); m.emissive.set('#2E8B57'); m.emissiveIntensity = .3 * seg(t, s.e + 1.2, s.e + 2);
  }
};

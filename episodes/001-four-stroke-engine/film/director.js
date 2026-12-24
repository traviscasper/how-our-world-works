// Every camera move and machine state for the film, the Short and the guided episode, as pure functions of time.
import { ease, clamp01, lerp, mixCam } from '../../../kit/stage.js';
const seg = (t, a, b) => ease((t - a) / (b - a)), lin = (t, a, b) => clamp01((t - a) / (b - a)), win = (t, a, b, f = .4) => Math.min(clamp01((t - a) / f), clamp01((b - t) / f));
export const CAMS = {
  carWide: { t: [-1.2, .6, 7], az: 54, el: 9, d: 78, fov: 32 }, carNose: { t: [-.4, .2, 1.5], az: 40, el: 14, d: 40, fov: 30 },
  hero: { t: [0, 1.05, -.2], az: 38, el: 15, d: 16, fov: 28 }, heroB: { t: [0, 1.0, -.2], az: 52, el: 13, d: 15.2, fov: 28 },
  front: { t: [1.44, 1.12, 0], az: 9, el: 5, d: 15.4, fov: 24 }, chamber: { t: [1.44, 1.72, 0], az: 6, el: 5, d: 8.6, fov: 24 }, frontTall: { t: [1.44, 1.28, 0], az: 9, el: 5, d: 16, fov: 30 }, chamberTall: { t: [1.44, 1.62, 0], az: 6, el: 5, d: 12.4, fov: 30 },
  side: { t: [0, 1.0, 0], az: 80, el: 8, d: 16.5, fov: 24 }, sideTall: { t: [-.1, 1.3, 0], az: 78, el: 9, d: 19, fov: 30 }, explode: { t: [0, 3.5, 0], az: 40, el: 8, d: 37, fov: 30 }, explodeTall: { t: [0, 3.5, 0], az: 40, el: 8, d: 36, fov: 34 }
};
const strokes = (t, cues, ids) => { // crank angle locked to the narration: 180 degrees per stroke line
  for (let i = 0; i < 4; i++) { const a = cues[ids[i]].at, b = i < 3 ? cues[ids[i + 1]].at : cues[ids[3]].end; if (t < b || i === 3) return i * 180 + 180 * clamp01((t - a) / (b - a)); } };
export function cueSheet(timing, order, start, gap) { let t = start; const c = {}; for (const k of order) { c[k] = { at: t, end: t + timing[k] }; t += timing[k] + (gap[k] ?? gap.default); } c.total = t; return c; }
export const FILM_GAPS = { default: .62, open: .5, job: .9, exhaust: .75, bank: .75 };
export function film(t, c) {
  const s = { cam: CAMS.carWide, theta: 0, mode: 'full', cut: 0, labels: [], strip: 0, dots: [0], floor: -1.56, car: null, road: 0, big: null, card: 0 };
  const _ = 0;
  if (t < c.cut.at) { // car, then the engine alone
    const g = seg(t, 3.5, 5.0), out = seg(t, c.job.at - .1, c.job.at + 1.5); s.car = { solid: 1 - g, ghost: Math.min(g * 1.4, 1) * (1 - out), roll: t * 14, bob: Math.sin(t * 7) * .02 }; s.road = (1 - out); s.dist = t * 44;
    s.floor = lerp(-3.76, -1.56, out); const a = mixCam(CAMS.carWide, CAMS.carNose, seg(t, 1.2, 6.2)); a.az += 4 * t / 6; s.cam = mixCam(a, CAMS.hero, seg(t, c.job.at - .6, c.job.at + 2.3)); s.theta = -1080 - 330 * (c.cut.at + .2 - t); s.carParts = 1 - out;
    if (t > c.job.at + 1.8) s.cam = mixCam(CAMS.hero, CAMS.heroB, 0);
  } else if (t < c.intake.at) {
    const u = t - c.cut.at; s.mode = 'front'; s.cut = lin(t, c.cut.at + .15, c.cut.at + 1.9); s.cam = mixCam(CAMS.hero, CAMS.front, seg(t, c.cut.at - .1, c.cut.at + 2.4));
    const T1 = c.intake.at, total = 1080; // one and a half slow turns while the parts are named, landing exactly on intake TDC
    s.theta = u < .2 ? -total - 330 * (.2 - u) : -total * (1 - lin(t, c.cut.at + .2, T1)) ** 1.6; s.shift = .35 * seg(t, c.intake.at - 1.2, c.intake.at + .6); s.gas = false;
    const L = (n, at, text, side) => ({ name: n, text, side, alpha: win(t, c.cut.at + at, c.intake.at - .15, .3), grow: seg(t, c.cut.at + at, c.cut.at + at + .5) }); s.labels = [L('piston', 1.95, 'Piston', 'l'), L('rod', 3.7, 'Connecting rod', 'r'), L('crankpin', 4.75, 'Crankshaft', 'l')];
  } else if (t < c.bank.at) {
    s.mode = 'front'; s.cut = 1; s.theta = strokes(t, c, ['intake', 'compression', 'power', 'exhaust']); s.strip = seg(t, c.intake.at - .1, c.intake.at + .6);
    const z = seg(t, c.compression.at + 1.5, c.power.at - .3) * (1 - seg(t, c.power.at + 2.6, c.power.at + 5.2)); s.cam = mixCam(CAMS.front, CAMS.chamber, z * .72); s.shift = .35 * seg(t, c.intake.at - 1.2, c.intake.at + .6);
    const L = (k, a, n, text, side, len = 2.6) => ({ name: n, text, side, alpha: win(t, c[k].at + a, c[k].at + a + len, .25), grow: seg(t, c[k].at + a, c[k].at + a + .45) });
    s.labels = [L('intake', 1.3, 'intake', 'Intake valves open', 'l', 3.3), L('intake', 2.9, 'inport', 'Air and fuel', 'l', 2.2), L('compression', 1.0, 'intake', 'Shut', 'l', 2.4), L('compression', 1.0, 'exhaust', 'Shut', 'r', 2.4), L('compression', 3.6, 'chamber', '10.5 : 1', 'r', 2.8), L('power', .55, 'spark', 'Spark', 'r', 1.5), L('power', 2.2, 'piston', 'Pushed down', 'r', 2.9), L('exhaust', .9, 'exhaust', 'Exhaust valves open', 'r', 3.0)];
  } else if (t < c.close.at) {
    const u = t - c.bank.at, sw = 1.35; s.shift = .35 * (1 - seg(u, 0, 1.6)); s.theta = 720 + 180 * .9 * u; s.strip = 1; s.dots = u > 1.2 ? [0, 1, 2, 3] : [0]; if (u < sw / 2) { s.mode = 'front'; s.cut = 1 - lin(u, 0, sw / 2); } else { s.mode = 'side'; s.cut = lin(u, sw / 2, sw + .5); }
    s.cam = mixCam(CAMS.front, CAMS.side, seg(u, 0, 2.2));
    s.labels = [0, 1, 2, 3].map(i => ({ name: 'piston_' + (i + 1), text: 'Pushing', side: 'r', reach: 1.2, power: i, alpha: 0 })); s.push = clamp01((u - 2.6) / .4);
  } else {
    const u = t - c.close.at; s.theta = 720 + 162 * (c.close.at - c.bank.at) + 300 * u; s.mode = 'side'; s.cut = 1 - lin(u, .1, 1.7); s.strip = 1 - seg(u, 0, .6); s.cam = mixCam(CAMS.side, { ...CAMS.hero, t: [0, 1.05, -.2], d: 17.5, az: 44 }, seg(u, 0, 3)); s.card = seg(u, 1.6, 2.6); s.shift = seg(u, 0, 2.6); if (s.cut <= 0) s.mode = 'full';
  }
  return s;
}
export const SHORT_GAPS = { default: .38, s_hook: .35, s_exhaust: .45 };
export function short(t, c) {
  const s = { cam: CAMS.frontTall, theta: 0, mode: 'front', cut: 1, labels: [], strip: 1, dots: [0], floor: -1.56, card: 0 }, ids = ['s_intake', 's_compression', 's_power', 's_exhaust'];
  if (t < c.s_intake.at) { const u = t, T = c.s_intake.at; s.theta = -1440 + 1440 * Math.min(1, 1 - (1 - u / T) ** 2.2); const wide = { ...CAMS.hero, t: [0, 1.2, 0], d: 24, fov: 30 }; s.cam = mixCam(wide, CAMS.frontTall, seg(u, .9, 3.6)); s.cut = lin(u, .7, 2.6); s.strip = seg(u, 2.4, 3.2); }
  else if (t < c.s_bank.at) {
    s.theta = strokes(t, c, ids); const z = seg(t, c.s_compression.at + 1.2, c.s_power.at - .2) * (1 - seg(t, c.s_power.at + 2.8, c.s_power.at + 5.4)); s.cam = mixCam(CAMS.frontTall, CAMS.chamberTall, z);
    const L = (k, a, n, text, side, len) => ({ name: n, text, side, alpha: win(t, c[k].at + a, c[k].at + a + len, .22), grow: seg(t, c[k].at + a, c[k].at + a + .4) });
    s.labels = [L('s_intake', .7, 'intake', 'Valves open', 'l', 2.4), L('s_compression', .7, 'intake', 'Shut', 'l', 2.4), L('s_compression', .7, 'exhaust', 'Shut', 'r', 2.4), L('s_power', .5, 'spark', 'Spark', 'r', 1.5), L('s_exhaust', .4, 'exhaust', 'Valves open', 'r', 2.4)];
  } else { const u = t - c.s_bank.at; s.theta = 720 + 200 * u; s.dots = u > 1 ? [0, 1, 2, 3] : [0]; if (u < .6) s.cut = 1 - u / .6; else { s.mode = 'side'; s.cut = lin(u, .6, 1.6); } s.cam = mixCam(CAMS.frontTall, CAMS.sideTall, seg(u, 0, 1.9)); s.push = clamp01((u - 2.4) / .4); s.labels = []; }
  return s;
}
// guided episode: one function per chapter. t seconds into the chapter, L = [[start,dur],...] narration lines, T = chapter length
export const CHAPTERS = {
  opening(t, L, T) { const g = seg(t, L[0][1] * .45, L[0][1] * .62), out = seg(t, L[2][0], L[2][0] + 2.2); return { mode: 'full', cut: 0, theta: t * 400, gas: false, car: { solid: 1 - g, ghost: Math.min(1, g * 1.4) * (1 - out), roll: t * 14, bob: Math.sin(t * 7) * .02 }, road: 1 - out, dist: t * 44, floor: lerp(-3.76, -1.56, out), carParts: 1 - out, cam: mixCam(mixCam({ ...CAMS.carWide, az: 54 + t * .5 }, { ...CAMS.carNose, az: 40 + t * .4 }, seg(t, 2, 11)), CAMS.hero, out), labels: [] }; },
  problem(t, L) { const k = seg(t, L[2][0], L[2][0] + 2.5); return { mode: 'side', cut: lin(t, L[2][0], L[2][0] + 2.2), theta: t * 150, cam: mixCam({ ...CAMS.hero, az: 30 + t * .5 }, { ...CAMS.side, az: 74 - (t - L[2][0]) * .25 }, k), labels: [{ name: 'piston_2', text: 'Short, straight push', side: 'l', alpha: win(t, L[2][0] + 5.2, L[3][0] - .2) }, { name: 'crank_2', text: 'Turns into rotation', side: 'r', alpha: win(t, L[2][0] + 8, L[3][0] - .2) }] }; },
  components(t, L) { const e = seg(t, .3, 3.6), back = seg(t, L[3][0] + 1, L[3][0] + 3.6), ex = e * (1 - back), A = (n, text, li, at, side, till = 9) => ({ name: n, text, side, alpha: win(t, L[li][0] + at, Math.min(L[li][0] + at + till, L[3][0] + 1)) });
    return { mode: 'full', cut: 0, explode: ex, theta: 60 + (back > .99 ? (t - L[3][0] - 3.6) * 90 : 0), gas: false, cam: mixCam(mixCam(CAMS.hero, { ...CAMS.explode, az: 40 + t * .5 }, e), { t: [1.2, 1.4, 0], az: 20, el: 10, d: 14, fov: 28 }, back),
      labels: [A('block', 'Cylinder block', 0, 2.5, 'r', 22), A('piston_1', 'Piston', 0, 6, 'l', 20), A('rings_1', 'Piston rings', 0, 8, 'r', 6), A('rod_1', 'Connecting rod', 1, .3, 'r', 14), A('crankshaft', 'Crankshaft', 1, 2, 'l', 16), A('head', 'Cylinder head', 2, .4, 'l', 9), A('plug_2', 'Spark plugs', 2, 2.2, 'r', 8), A('intake_1', 'Valves', 2, 3.2, 'l', 8), A('camex_1', 'Camshafts', 2, 5, 'r', 6), { name: 'belt', text: 'Timing belt', side: 'r', alpha: win(t, L[3][0] + 3.8, 99) }, { name: 'camsprocket', text: '40 teeth: half speed', side: 'r', alpha: win(t, L[3][0] + 4.8, 99) }, { name: 'cranksprocket', text: '20 teeth', side: 'l', alpha: win(t, L[3][0] + 4.8, 99) }] }; },
  mechanism(t, L, T) { let th; if (t < L[1][0]) th = -720 * (1 - lin(t, 0, L[1][0])); else if (t < L[5][0]) { const i = [1, 2, 3, 4].findIndex(k => t < L[k + 1][0]); th = i * 180 + 180 * lin(t, L[i + 1][0], L[i + 2][0]); } else th = 720 + (t - L[5][0]) * 130;
    const z = seg(t, L[2][0] + 2, L[3][0] - .3) * (1 - seg(t, L[3][0] + 5, L[3][0] + 8)), A = (n, text, li, at, side, len = 5) => ({ name: n, text, side, alpha: win(t, L[li][0] + at, Math.min(L[li][0] + at + len, (L[li + 1] || [1e9])[0])) });
    return { mode: 'front', cut: lin(t, 0, 2), theta: th, cam: mixCam(mixCam(CAMS.hero, CAMS.front, seg(t, 0, 2.4)), CAMS.chamber, z * .72), labels: [A('block', 'Red: cut surface', 0, 2.4, 'r', 5), A('intake', 'Intake valves open', 1, 1.2, 'l'), A('inport', 'Air and fuel', 1, 3, 'l'), A('intake', 'Shut', 2, 1, 'l', 4), A('exhaust', 'Shut', 2, 1, 'r', 4), A('spark', 'Spark', 3, 1, 'r', 2.5), A('piston', 'Pushed down', 3, 6, 'r', 5), A('exhaust', 'Exhaust valves open', 4, 1, 'r', 4), A('camin', 'Camshaft: half speed', 5, 5, 'l', 9)] }; },
  science(t, L, T) { const k = (t % 14) / 14, slow = 180 + 360 * k; return { mode: 'front', cut: 1, theta: slow, cam: { ...CAMS.chamber, az: 5 + 6 * Math.sin(t * .15), d: 9.8, t: [1.44, 1.5, 0] }, labels: [{ name: 'coolant', text: 'Cooling water', side: 'r', alpha: win(t, L[3][0] + 2, L[3][0] + 8) }, { name: 'export', text: 'Heat leaves here', side: 'r', alpha: win(t, L[3][0] + 2, L[3][0] + 8) }, { name: 'spark', text: 'Spark comes early', side: 'l', alpha: win(t, L[2][0] + 5, L[2][0] + 11) }] }; },
  application(t, L) { return { mode: 'side', cut: lin(t, 0, 1.8), theta: t * 160, dots: [0, 1, 2, 3], push: clamp01(t - 3), cam: mixCam(CAMS.hero, { ...CAMS.side, az: 80 - t * .5 }, seg(t, 0, 2.4)), labels: [{ name: 'flywheel', text: 'Flywheel', side: 'r', alpha: win(t, L[1][0] + .6, L[2][0]) }] }; },
  future(t, L) { return { mode: 'full', cut: 0, theta: t * 300, gas: false, cam: { ...CAMS.hero, az: 38 + t * 2.2, el: 14 }, labels: [{ name: 'camsprocket', text: 'Variable valve timing: on the road', side: 'l', alpha: win(t, 2.4, L[1][0]) }, { name: 'manifold_in', text: 'Hydrogen fuel: experimental', side: 'l', alpha: win(t, L[1][0] + 1.5, L[2][0]), fill: '#7447C9', color: '#fff' }] }; },
  handson(t, L, T) { return { mode: 'front', cut: lin(t, 0, 1.8), theta: t * 140, cam: mixCam(CAMS.hero, CAMS.front, seg(t, 0, 2.4)), labels: [] }; }
};

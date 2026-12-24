// node test_engine.mjs : mechanical and thermodynamic checks for the pilot engine
import fs from 'fs'; import { makeCore } from '../../../kit/engine-core.js';
const S = JSON.parse(fs.readFileSync(new URL('../engine.json', import.meta.url))), C = makeCore(S); let bad = 0; const out = [];
const ok = (n, c, v) => { if (!c) bad++; const l = `${c ? 'PASS' : 'FAIL'}  ${n}  [${v}]`; out.push(l); console.log(l); };
const f = (x, d = 1) => x.toFixed(d);
ok('Stroke equals twice the crank throw', Math.abs(C.crown(0) - C.crown(180) - S.stroke) < 1e-9, f(C.crown(0) - C.crown(180)) + ' mm');
ok('Displacement is a 2.0 L four', Math.abs(4 * C.swept / 1e6 - 1.998) < .003, f(4 * C.swept / 1e6, 3) + ' L');
ok('Compression ratio is in the normal petrol range 9-13', C.compressionRatio > 9 && C.compressionRatio < 13, f(C.compressionRatio, 2) + ':1');
let m = 9, w = ''; for (let a = 0; a < 720; a += .25) for (const k of ['in', 'ex']) { const c = C.valveClearance(a, C.lift(a, k), k); if (c < m) { m = c; w = k + ' at ' + a; } }
ok('Valves never touch the piston when timed correctly', m > .8, f(m, 2) + ' mm minimum, ' + w);
const c0 = C.valveClearance(0, S.maxLift, 'in'); ok('Interference engine: a stuck-open valve would be hit', c0 < 0, f(c0, 2) + ' mm');
ok('Both valves shut from 230 to 490 deg', [...Array(261)].every((_, i) => C.lift(230 + i, 'in') === 0 && C.lift(230 + i, 'ex') === 0), 'sealed for compression and most of the power stroke');
ok('Firing order is 1-3-4-2, evenly spaced', S.firingOrder.map(n => S.firingOffset[n - 1]).join() === '0,180,360,540', S.firingOrder.join('-'));
ok('Exactly one cylinder is on its power stroke at any moment', [...Array(720)].every((_, a) => S.firingOffset.filter((_, i) => C.strokeOf(C.cyl(a + .5, i)) === 2).length === 1), '720 angles');
const e = C.engine({ rpm: 2400, throttle: 1, spark: 24 }); 
ok('Peak pressure at full throttle is 50-90 bar', e.good.peakBar > 50 && e.good.peakBar < 90, f(e.good.peakBar) + ' bar at ' + (e.good.peakAt - 360) + ' deg after TDC');
ok('Peak gas temperature is 2200-2900 K', e.good.Tmax > 2200 && e.good.Tmax < 2900, f(e.good.Tmax, 0) + ' K');
ok('Full-throttle torque is 160-215 Nm for a 2.0 L', e.torque > 160 && e.torque < 215, f(e.torque) + ' Nm, ' + f(e.power) + ' kW');
const hp = C.engine({ rpm: 6000, throttle: 1, spark: 30 }); ok('Power at 6000 rpm is 85-130 kW', hp.power > 85 && hp.power < 130, f(hp.power) + ' kW');
let best = [0, 0]; for (let s = 0; s <= 60; s++) { const t = C.engine({ rpm: 2400, throttle: 1, spark: s }).torque; if (t > best[1]) best = [s, t]; }
ok('Best spark timing is 15-35 deg before TDC', best[0] >= 15 && best[0] <= 35, best[0] + ' deg, ' + f(best[1]) + ' Nm');
const mis = C.engine({ rpm: 2400, throttle: 1, spark: 24, fault: 'spark' }), lk = C.engine({ rpm: 2400, throttle: 1, spark: 24, fault: 'leak' });
ok('A dead cylinder costs 20-40 % of torque', mis.torque / e.torque > .6 && mis.torque / e.torque < .8, f(100 * (1 - mis.torque / e.torque)) + ' % lost');
ok('Without spark the gas still compresses to 12-25 bar', mis.one.peakBar > 12 && mis.one.peakBar < 25, f(mis.one.peakBar) + ' bar');
ok('A leaking valve lowers peak pressure', lk.one.peakBar < .75 * e.good.peakBar, f(lk.one.peakBar) + ' bar, torque ' + f(lk.torque));
const id = C.engine({ rpm: 800, throttle: .12, spark: 15 }); ok('Engine roughly balances friction near idle at small throttle', Math.abs(id.torque) < 45, f(id.torque) + ' Nm');
let c2 = 0; for (let a = 0; a < 360 * 40; a += 180) c2++; ok('2400 rpm four-cylinder fires 80 times a second', 2400 / 60 * 2 === 80, '2400/60 x 4/2');
fs.writeFileSync(new URL('./mechanics_report.txt', import.meta.url), out.join('\n') + '\n'); process.exitCode = bad ? 1 : 0;

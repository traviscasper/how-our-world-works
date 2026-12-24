// Kinematics and a single-zone thermodynamic model for a four-stroke piston engine.
// Pure functions, no graphics: used by the web page, the film and the Node tests.
// Cycle angle convention: 0 = top dead centre at the start of intake, 180 compression begins, 360 = firing TDC, 540 exhaust begins.
export function makeCore(S) {
  const rad = Math.PI / 180, r = S.stroke / 2, L = S.rod, B = S.bore / 2, tanA = Math.tan(S.valveAngle * rad), cosA = Math.cos(S.valveAngle * rad), sinA = Math.sin(S.valveAngle * rad);
  const deck = r + L + S.compHeight, headZ = deck + S.gasket, apex = headZ + B * tanA, area = Math.PI * B * B;
  const wrap = a => ((a % 720) + 720) % 720;
  const pinHeight = th => { const y = r * Math.sin(th * rad); return r * Math.cos(th * rad) + Math.sqrt(L * L - y * y); };
  const crown = th => pinHeight(th) + S.compHeight;                      // mm above crank axis
  const roof = y => headZ + (B - Math.abs(y)) * tanA;
  let roofVol = 0; for (let i = 0; i < 2000; i++) { const y = -B + (i + .5) * 2 * B / 2000; roofVol += (B - Math.abs(y)) * tanA * 2 * Math.sqrt(B * B - y * y) * 2 * B / 2000; }
  const clearance = roofVol + area * S.gasket + Math.PI * S.dishRadius ** 2 * S.dishDepth;   // mm3
  const volume = th => clearance + area * (deck - crown(th));
  const swept = area * S.stroke, compressionRatio = (swept + clearance) / clearance;
  const lift = (thCyl, which) => { const c = which === 'in' ? S.intakeCentre : S.exhaustCentre; const d = wrap(thCyl - c + 360) - 360, u = d / (S.camDuration / 2); return Math.abs(u) >= 1 ? 0 : S.maxLift * (1 - u * u) ** S.liftExponent; };
  const cyl = (th, i) => wrap(th - S.firingOffset[i]);
  const strokeOf = tc => Math.floor(wrap(tc) / 180);                     // 0 intake 1 compression 2 power 3 exhaust
  // lowest point of a valve head vs. piston crown, mm (negative = they hit)
  const valveClearance = (thPiston, l, which) => { const R = (which === 'in' ? S.intakeDia : S.exhaustDia) / 2; return (apex - S.valveY * tanA) - R * sinA - l * cosA - crown(thPiston); };

  // ---- one full cycle for one cylinder, 1-degree output
  function simulate({ rpm = 2400, throttle = 1, spark = 24, fault = null } = {}) {
    const n = 720, p = new Float64Array(n + 1), T = new Float64Array(n + 1), xb = new Float64Array(n + 1), sub = 4, R = 287;
    const pMan = 25 + 73 * throttle, ivc = 180 + 50, evo = 540 - 50, cylT = 430, Sp = 2 * S.stroke * 1e-3 * rpm / 60;     // kPa, deg, K, m/s
    const V = th => volume(th) * 1e-9;
    const ve = .97 - .10 * ((rpm - 4200) / 4200) ** 2, Ti = 345, Vd = swept * 1e-9;
    const mAir = ve * pMan * 1e3 * Vd / (R * 300), mRes = 101e3 * V(0) / (R * 1000), m = mAir * (1 + 1 / 14.7) + mRes;
    const burns = fault !== 'spark' && fault !== 'fuel', lag = 4 + rpm * .0015, dur = 38 + rpm * .0024, t0 = 360 - spark + lag;
    const Q = burns ? mAir / 14.7 * 44e6 * .94 : 0, wiebe = th => th <= t0 ? 0 : 1 - Math.exp(-5 * ((th - t0) / dur) ** 3);
    let W = 0, P = m * R * Ti / V(ivc), mass = m;
    for (let d = 0; d <= ivc; d++) { p[d] = d < 12 ? 104 + (pMan - 104) * d / 12 : pMan - 4 * throttle * Math.sin(Math.min(1, d / 180) * Math.PI); T[d] = 320 + 25 * d / ivc; }
    { const a = p[180], b = P / 1e3; for (let d = 180; d <= ivc; d++) p[d] = a + (b - a) * ((d - 180) / (ivc - 180)) ** 1.5; }
    for (let d = ivc; d < evo; d++) {
      for (let k = 0; k < sub; k++) {
        const th = d + k / sub, h = 1 / sub, v = V(th), dV = V(th + h) - v, Tk = P * v / (mass * R), g = Math.max(1.24, 1.40 - 7e-5 * Tk);
        const x0 = wiebe(th), x1 = wiebe(th + h), A = 2 * area * 1e-6 + Math.PI * S.bore * 1e-3 * (deck - crown(th) + 5) * 1e-3;
        const hc = 130 * v ** -.06 * (P / 1e5) ** .8 * Tk ** -.4 * (Sp + 1.4) ** .8, dt = h / (6 * rpm);        // Hohenberg heat transfer
        P += -g * P * dV / v + (g - 1) / v * (Q * (x1 - x0) - hc * A * (Tk - cylT) * dt);
        if (fault === 'leak') { const f = Math.min(.03, .00002 * Math.sqrt(Math.max(0, P / 1e5 - 1)) * 2400 / rpm * 60 * h * 2.2); mass *= 1 - f; P *= 1 - g * f; }
      }
      p[d + 1] = P / 1e3; T[d + 1] = P * V(d + 1) / (mass * R); xb[d + 1] = wiebe(d + 1);
    }
    for (let d = evo + 1; d <= n; d++) { const f = Math.exp(-(d - evo) / 26); p[d] = 104 + (p[evo] - 104) * f; T[d] = Math.max(burns ? 900 : 380, T[evo] * (.72 + .28 * f)); xb[d] = burns ? 1 : 0; }
    for (let d = 0; d < n; d++) W += (p[d] + p[d + 1]) / 2 * 1e3 * (V(d + 1) - V(d));
    let peak = 0, peakAt = 0, Tmax = 0; for (let d = 0; d <= n; d++) { if (p[d] > peak) { peak = p[d]; peakAt = d; } Tmax = Math.max(Tmax, T[d]); }
    return { p, T, xb, work: W, peakBar: peak / 100, peakAt, Tmax, sparkAt: 360 - spark, burns, fuel: fault !== 'fuel', fault };
  }
  // whole engine: cylinder 1 may carry a fault
  function engine(o) {
    const good = simulate({ ...o, fault: null }), one = o.fault ? simulate(o) : good, k = o.rpm / 1000, Vd = swept * 1e-9;
    const fmep = (.97 + .15 * k + .05 * k * k) * 1e5, W = one.work + 3 * good.work - 4 * fmep * Vd, torque = W / (4 * Math.PI);
    return { good, one, torque, power: torque * 2 * Math.PI * o.rpm / 60 / 1000 };
  }
  const at = (arr, a) => { a = wrap(a); const i = Math.floor(a), f = a - i; return arr[i] + (arr[i + 1] - arr[i]) * f; };
  const pistonForce = (sim, a) => (at(sim.p, a) - 101) * 1e3 * area * 1e-6 / 1000;   // kN
  return { S, r, L, B, tanA, sinA, cosA, deck, headZ, apex, area, wrap, pinHeight, crown, roof, volume, clearance, swept, compressionRatio, lift, cyl, strokeOf, valveClearance, simulate, engine, at, pistonForce };
}
export const STROKES = ['Intake', 'Compression', 'Power', 'Exhaust'];

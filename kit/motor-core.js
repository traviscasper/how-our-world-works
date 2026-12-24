// Electromagnetic model of a three-phase permanent-magnet synchronous motor. Pure functions, no graphics.
// Mechanical angle thm in degrees, positive = forward (clockwise seen from the front). At thm = 0 a north pole faces coil A at the top.
// Lead = electrical angle by which the stator field runs ahead of the rotor's north pole. 0: aligned, no torque. 90: pulling at right angles.
export function makeMotor(S) {
  const p = S.poles / 2, E = S.elec, rad = Math.PI / 180, Vmax = E.Vdc / Math.sqrt(3), ratio = (S.gears.z2 / S.gears.z1) * (S.gears.z4 / S.gears.z3);
  const torqueDQ = (id, iq, lam) => 1.5 * p * (lam * iq + (E.Ld - E.Lq) * id * iq);
  const volts = (id, iq, rpm, lam) => { const w = rpm / 60 * 2 * Math.PI * p; return Math.hypot(E.R * id - w * E.Lq * iq, E.R * iq + w * (lam + E.Ld * id)); };
  function limits(rpm, lam = E.lambda) { // most torque available at this speed within the current and voltage limits
    let best = { T: 0, id: 0, iq: 0 }; for (let k = 0; k <= 160; k++) { const id = -E.Imax * k / 160; let hi = Math.sqrt(E.Imax ** 2 - id * id), lo = 0; if (volts(id, 0, rpm, lam) > Vmax) continue; if (volts(id, hi, rpm, lam) > Vmax) { for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; volts(id, m, rpm, lam) > Vmax ? hi = m : lo = m; } hi = lo; } const T = torqueDQ(id, hi, lam); if (T > best.T) best = { T, id, iq: hi }; } return best; }
  function solve({ rpm = 3000, pedal = .5, fault = null, lead = null, amps = null } = {}) { // pedal -1..1, negative = regenerative braking
    const lam = E.lambda * (fault === 'magnets' ? .7 : 1), w = rpm / 60 * 2 * Math.PI; let id = 0, iq = 0;
    if (lead !== null) { id = amps * Math.cos(lead * rad); iq = amps * Math.sin(lead * rad); }
    else { const want = Math.abs(pedal) * limits(rpm).T, top = limits(rpm, lam); let best = 1e9; const T = Math.min(want, top.T); for (let k = 0; k <= 400; k++) { const d = -E.Imax * k / 400, q = T / (1.5 * p * (lam + (E.Ld - E.Lq) * d)), I = Math.hypot(d, q); if (I < best && I <= E.Imax * 1.002 && volts(d, q, rpm, lam) <= Vmax * 1.002) { best = I; id = d; iq = q; } } if (best === 1e9) { id = top.id; iq = top.iq; } if (pedal < 0) iq = -iq; }
    let I = Math.hypot(id, iq), T = torqueDQ(id, iq, lam); if (fault === 'phase') T *= .5; if (fault === 'frozen') T = 0;
    const cu = 1.5 * E.R * I * I * (fault === 'phase' ? .5 : 1), fe = E.kFe * (rpm / 60) ** 1.35 * (.35 + .65 * volts(id, iq, rpm, lam) / Vmax) * (rpm > 0 ? 1 : 0), mech = E.kMech * rpm ** 2.1, Pm = T * w, shaft = Pm - Math.sign(rpm) * (fe + mech), Pe = Pm + cu;
    const out = Pm >= 0 ? shaft : Pe, inn = Pm >= 0 ? Pe : shaft, eff = Math.abs(inn) > 1 ? Math.max(0, out / inn) : 0;
    return { id, iq, I, lead: Math.atan2(iq, id) / rad, torque: T, shaftKW: shaft / 1000, elecKW: Pe / 1000, lossW: cu + fe + mech, eff: Pm >= 0 ? (out > 0 ? eff : 0) : (Pe < 0 ? Pe / shaft : 0), fault, rpm };
  }
  const thE = thm => thm * p;
  function currents(thm, s) { // instantaneous amps in coils A, B, C
    if (s.fault === 'frozen') return s.hold || [s.I, -s.I / 2, -s.I / 2]; const a = thE(thm) + s.lead, i = [0, 1, 2].map(k => s.I * Math.cos((a - 120 * k) * rad)); if (s.fault === 'phase') { const d = (i[1] - i[2]) / 2; return [0, d, -d]; } return i; }
  function instantTorque(thm, s) { const i = currents(thm, s); return 1; }
  const ripple = (thm, s) => s.fault === 'phase' ? 2 * Math.cos((thE(thm) + s.lead - 90) * rad) ** 2 : 1;   // 1 = steady torque
  return { S, p, ratio, limits, solve, currents, ripple, volts, thE, torqueDQ, wrap: a => ((a % 360) + 360) % 360, kmh: rpm => rpm / ratio * 2 * Math.PI * .316 * 60 / 1000 };
}

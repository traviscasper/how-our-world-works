// Poses the electric motor GLB from motor-core.js. World units: decimetres.
import * as THREE from 'three';
import { clamp01, ease, lerp } from './stage.js';
import { castTexture } from './engine-view.js';
const rad = Math.PI / 180, K = .01, PC = (x, r, deg, o = new THREE.Vector3()) => o.set(x * K, r * Math.cos(deg * rad) * K, -r * Math.sin(deg * rad) * K);
export class MotorView {
  constructor(gltf, core, tokens) {
    this.M = core; this.S = core.S; this.tok = tokens; this.group = new THREE.Group(); const h = new THREE.Group(); h.scale.setScalar(10); h.add(gltf); this.group.add(h); this.n = {};
    gltf.getObjectByName('root').children.forEach(o => { this.n[o.name] = o; o.userData.p = o.position.clone(); o.userData.r = o.quaternion.clone(); }); this.mats = {}; this.clip = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 99);
    gltf.traverse(m => { if (!m.isMesh) return; m.castShadow = m.receiveShadow = true; const k = m.material.name; this.mats[k] ||= this.tune(k, m.material); m.material = this.mats[k]; m.userData.mat = k; });
    const dup = m => { const c = m.clone(); c.onBeforeCompile = m.onBeforeCompile; c.customProgramCacheKey = m.customProgramCacheKey; return c; };
    this.clipMats = Object.fromEntries(Object.entries(this.mats).map(([k, m]) => { const c = dup(m); c.side = THREE.DoubleSide; c.clippingPlanes = [this.clip]; c.clipShadows = true; return [k, c]; }));
    this.toothM = []; this.toothC = []; this.coilM = []; this.coilC = [];
    const own = (o, a, b, kinds) => { const c = {}, d = {}; o.traverse(m => { if (m.isMesh) { const k = m.userData.mat; c[k] ||= dup(this.mats[k]); d[k] ||= (() => { const q = dup(this.clipMats[k]); q.clippingPlanes = [this.clip]; return q; })(); m.material = c[k]; } }); a.push(c); b.push(d); };
    for (let j = 0; j < 12; j++) { own(this.n['tooth_' + j], this.toothM, this.toothC); own(this.n['coil_' + j], this.coilM, this.coilC); }
    this.cN = new THREE.Color(tokens.pole.north); this.cS = new THREE.Color(tokens.pole.south); this.steel = this.mats.lamination.color.clone(); this.magN = this.mats.magnet_n.color.clone(); this.magS = this.mats.magnet_s.color.clone(); this.buildField(); this.buildArrow(); this.buildFlow();
    this.n.battery.userData.p.set(-125, -88, 223); this.st = ['housing', 'inverter', 'cover', 'gearcase'];
  }
  tune(k, m) {
    m.envMapIntensity = 1; m.side = THREE.FrontSide; if (k === 'cast_aluminium') castTexture(m, .5, 420); if (k === 'forged') { m.color.set('#7D868A'); m.roughness = .34; castTexture(m, .2, 500); } if (k === 'cut_face') { m.color.set(this.tok.studio.cut); m.roughness = .62; castTexture(m, .16, 500); } if (k === 'painted') { m.color.set('#24505F'); m.roughness = .42; }
    if (k === 'magnet_n') { m.color.set(this.tok.pole.north); m.metalness = .1; } if (k === 'magnet_s') { m.color.set(this.tok.pole.south); m.metalness = .1; } if (k === 'lamination') { m.color.set('#8B9398'); m.metalness = .55; m.roughness = .5; } return m;
  }
  buildField() {
    this.levels = [.3, .58, .84]; this.seg = 46; const nl = 8 * this.levels.length, nv = nl * (this.seg * 2) * 2, g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(nv * 3), 3)); const idx = []; let b = 0;
    for (let l = 0; l < nl; l++) { const m = this.seg * 2; for (let i = 0; i < m; i++) { const a = b + i * 2, c = b + ((i + 1) % m) * 2; idx.push(a, a + 1, c, c, a + 1, c + 1); } b += m * 2; } g.setIndex(idx);
    this.field = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: this.tok.pole.field, transparent: true, side: 2, depthWrite: false, toneMapped: false })); this.field.frustumCulled = false; this.field.renderOrder = 6; this.group.add(this.field);
  }
  poseField(th, sol, a) {
    const f = this.field; f.visible = a > .01; if (!f.visible) return; f.material.opacity = a * .92; const P = f.geometry.attributes.position.array, R1 = 70, Ro = 115, F = r => r < R1 ? (r / R1) ** 2.6 : ((Ro / r) ** 4 - (r / Ro) ** 4) / ((Ro / R1) ** 4 - (R1 / Ro) ** 4), k = sol.I / (sol.I + 260), D = (sol.lead / 4) * k * .62, pts = []; let o = 0;
    for (let q = 0; q < 8; q++) for (const c of this.levels) {
      let lo = 5, hi = R1; for (let i = 0; i < 22; i++) { const m = (lo + hi) / 2; F(m) < c ? lo = m : hi = m; } const ra = hi; lo = R1; hi = Ro; for (let i = 0; i < 22; i++) { const m = (lo + hi) / 2; F(m) > c ? lo = m : hi = m; } const rb = lo, N = this.seg; pts.length = 0;
      const at = (u, s) => { const r = lerp(ra, rb, .5 - .5 * Math.cos(Math.PI * u)), w = Math.acos(Math.min(1, c / F(r))) / rad / 4, t = clamp01((r - 50) / 46); return [r, th + 45 * q + 22.5 + D * t * t * (3 - 2 * t) + s * w]; };
      for (let i = 0; i < N; i++) pts.push(at(i / (N - 1), 1)); for (let i = N - 1; i >= 0; i--) pts.push(at(i / (N - 1), -1));
      const xy = pts.map(([r, d]) => [r * Math.sin(d * rad), r * Math.cos(d * rad)]), L = xy.length, wd = .55; for (let i = 0; i < L; i++) { let A = xy[(i + L - 1) % L], B = xy[(i + 1) % L], dx = B[0] - A[0], dy = B[1] - A[1], n = Math.hypot(dx, dy) || 1; dx /= n; dy /= n; for (const s of [-1, 1]) { P[o++] = .632; P[o++] = (xy[i][1] + s * wd * dx) * K; P[o++] = -(xy[i][0] - s * wd * dy) * K; } }
    } f.geometry.attributes.position.needsUpdate = true;
  }
  buildArrow() { this.arrow = new THREE.Mesh(new THREE.BufferGeometry(), new THREE.MeshBasicMaterial({ color: this.tok.flow.force, transparent: true, side: 2, depthWrite: false })); this.arrow.renderOrder = 7; this.arrow.frustumCulled = false; this.group.add(this.arrow); this.aw = null; }
  poseArrow(T, a) { const g = this.arrow, w = Math.max(-150, Math.min(150, T * .62)); g.visible = a > .01 && Math.abs(w) > 4; if (!g.visible) return; g.material.opacity = a * .9; if (this.aw !== null && Math.abs(this.aw - w) < .5) return; this.aw = w; const p = [], ix = [], n = 30, s = Math.sign(w), q = [[25.4, 0]]; const put = (r, d) => { const v = PC(63.8, r, d); p.push(v.x, v.y, v.z); }; for (let i = 0; i <= n; i++) { put(24.6, w * i / n); put(28.6, w * i / n); if (i < n) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 2, i * 2 + 1, i * 2 + 3); } const b = p.length / 3; put(21.4, w); put(31.8, w); put(26.6, w + s * 21); ix.push(b, b + 1, b + 2); g.geometry.dispose(); g.geometry = new THREE.BufferGeometry(); g.geometry.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.geometry.setIndex(ix); }
  buildFlow() { // current moving along the two battery cables
    const V = (x, y, z) => new THREE.Vector3(x * K, z * K, -y * K); this.cab = [-24, 24].map(y => new THREE.CubicBezierCurve3(V(-74, y, 170), V(-110, y, 172), V(-150, y - 20, 160), V(-165, y - 60, 105))); this.flow = new THREE.InstancedMesh(new THREE.TorusGeometry(.098, .026, 8, 20), new THREE.MeshBasicMaterial({ color: this.tok.flow.electricity, toneMapped: false }), 14); this.flow.frustumCulled = false; this.group.add(this.flow); this.fp = 0; }
  poseFlow(kw, time, show) { this.flow.visible = show && Math.abs(kw) > .5; if (!this.flow.visible) return; const m = new THREE.Matrix4(), q = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1), Z = new THREE.Vector3(0, 0, 1), sp = time * .55 * Math.sign(kw); for (let i = 0; i < 14; i++) { const c = this.cab[i % 2], u = (((i >> 1) / 7 - sp * (i % 2 ? 1 : 1)) % 1 + 1) % 1; q.setFromUnitVectors(Z, c.getTangent(u)); one.setScalar(Math.min(1, u * 9, (1 - u) * 9)); this.flow.setMatrixAt(i, m.compose(c.getPoint(u), q, one)); } this.flow.instanceMatrix.needsUpdate = true; }
  // s: {theta (mech deg), mode, cut, explode, sol, cur?:[a,b,c], field:0..1, arrow:0..1, time, battery:0..1, flow, glow}
  update(s) {
    const { n, M } = this, mode = s.mode || 'full', cut = mode === 'full' ? 0 : (s.cut ?? 1), ex = s.explode || 0, th = s.theta; this.state = s;
    const O = this.off = { cover: [6.3, 0], bearing: [5.1, 0], rotor: [3.9, 0], stator: [1.3, 0], housing: [-.9, 0], inverter: [-.9, 1.5], bus: [-.9, .75], gears: [-2.7, 0], gearcase: [-4.7, 0] }, put = (o, k) => { const p = o.userData.p, e = O[k]; o.position.set(p.x + e[0] * ex * 100, p.y + e[1] * ex * 100, p.z); };
    const span = mode === 'front' ? lerp(1.3, .61, ease(cut)) : lerp(1.5, 0, ease(cut)); this.clip.normal.set(mode === 'front' ? -1 : 0, 0, mode === 'side' ? 1 : 0); this.clip.constant = mode === 'full' ? 99 : span; const wiping = mode !== 'full' && cut < 1;
    const cl = (o, on) => o.traverse(m => { if (m.isMesh) m.material = (on ? this.clipMats : this.mats)[m.userData.mat]; }), group = { housing: 'housing', inverter: 'inverter', cover: 'cover', gearcase: 'gearcase' };
    for (const k of this.st) { const cutBy = { front: ['housing', 'inverter', 'cover'], side: this.st }[mode] || [], f = n[k + '_full'], hit = cutBy.includes(k); f.visible = mode === 'full' || !hit || wiping; cl(f, hit && wiping); put(f, group[k]); for (const m of ['front', 'side']) if (n[`${k}_${m}`]) { n[`${k}_${m}`].visible = mode === m; put(n[`${k}_${m}`], group[k]); } }
    if (s.openGears) n.gearcase_full.visible = false;
    const G = { front: ['rotor_front', 'bearing_front', 'dressing', 'electronics', 'busbars'], side: ['dressing', 'yoke_full'], full: [] }, map = { rotor_front: 'rotor', bearing_front: 'bearing', dressing: 'cover', electronics: 'inverter', busbars: 'bus', yoke_full: 'stator' };
    for (const k in map) { const g = G[mode].includes(k); n[k].visible = !g || wiping; cl(n[k], g && wiping); put(n[k], map[k]); } if (mode === 'side' || mode === 'front') if (!wiping && mode === 'front') n.electronics.visible = false; if (mode === 'full' && ex < .05) n.electronics.visible = n.busbars.visible = false;
    n.core_side.visible = n.coils_side.visible = mode === 'side'; const X = this._x ||= new THREE.Vector3(1, 0, 0), spin = (o, d) => o.quaternion.setFromAxisAngle(X, d * rad);
    for (const k of ['rotor', 'rotor_front', 'magnets_n', 'magnets_s']) { spin(n[k], -th); put(n[k], 'rotor'); } spin(n.gear_mid, th / 3); spin(n.gear_out, -th / 9); put(n.gear_mid, 'gears'); put(n.gear_out, 'gears'); put(n.bearing_rear, 'gears'); n.bearing_rear.position.x += 130 * ex; put(n.hv_cables, 'inverter'); n.battery.position.copy(n.battery.userData.p); n.battery.visible = (s.battery || 0) > .3;
    const cur = this.cur = s.cur || M.currents(th, s.sol), I0 = 330, faded = s.sol?.fault === 'magnets' ? .55 : 0; this.mats.magnet_n.color.copy(this.magN).lerp(this.steel, faded); this.mats.magnet_s.color.copy(this.magS).lerp(this.steel, faded); const glow = s.glow ?? 1;
    for (let j = 0; j < 12; j++) { const i = cur[j % 3], v = Math.min(1, Math.abs(i) / I0) ** .75 * glow, c = i > 0 ? this.cS : this.cN, t = n['tooth_' + j], w = n['coil_' + j], sd = mode === 'side'; t.visible = w.visible = !sd || wiping; put(t, 'stator'); put(w, 'stator');
      for (const L of [this.toothM[j], this.toothC[j]]) { L.lamination.color.copy(this.steel).lerp(c, v); L.lamination.emissive.copy(c); L.lamination.emissiveIntensity = v * .22; } for (const L of [this.coilM[j], this.coilC[j]]) { L.copper.emissive.set('#FFB020'); L.copper.emissiveIntensity = v * .42; }
      t.traverse(m => { if (m.isMesh) m.material = (sd && wiping ? this.toothC : this.toothM)[j][m.userData.mat]; }); w.traverse(m => { if (m.isMesh) m.material = (sd && wiping ? this.coilC : this.coilM)[j][m.userData.mat]; }); }
    const face = mode === 'front' && cut > .97 && ex < .01 ? 1 : 0; this.poseField(th, s.fsol || s.sol, face * (s.field ?? 1)); this.poseArrow((s.sol?.torque || 0) * (s.sol ? M.ripple(th, s.sol) : 1), face * (s.arrow ?? 1)); this.poseFlow(s.sol?.elecKW || 0, s.time || 0, s.flow !== false && ex < .01 && !(s.battery > 0 && s.battery < .3));
  }
  anchor(k) {
    const s = this.state, ex = s.explode || 0, th = s.theta, v = (x, r, d, g) => { const o = PC(x, r, d), e = this.off[g] || [0, 0]; o.x += e[0] * ex; o.y += e[1] * ex; return o; }, m = k.match(/^([a-z]+)_?(\d+)?$/), j = +(m[2] || 0), near = (a, step, from) => { let b = th + from; const w = ((b - a) / step) % 1; return b - w * step; };
    switch (m[1]) {
      case 'tooth': return v(61, 74, 30 * j, 'stator'); case 'coil': return v(70, 90, 30 * j, 'stator'); case 'magnet': return v(61, 60, th + 45 * Math.round((((j || 90) - th) / 45)), 'rotor'); case 'magnetn': return v(61, 60, th + 90 * Math.round((j - th) / 90), 'rotor'); case 'magnets': return v(61, 60, th + 45 + 90 * Math.round((j - 45 - th) / 90), 'rotor');
      case 'rotor': return s.mode === 'side' ? v(10, 69, 80, 'rotor') : v(62, 46, 215, 'rotor'); case 'gap': return v(61, 69.5, j, 'stator'); case 'stator': return v(60, 107, 45, 'stator'); case 'housing': return s.mode === 'front' ? v(61, 128, 70, 'housing') : v(20, 134, 75, 'housing'); case 'water': return v(61, 122, 110, 'housing'); case 'watercut': return v(12, 122, 1, 'housing');
      case 'inverter': return v(74, 172, 18, 'inverter'); case 'cover': return v(97, 80, 60, 'cover'); case 'bearing': return v(94, 26, 60, 'bearing'); case 'gears': return new THREE.Vector3(-.95 + this.off.gears[0] * ex, .1, .55); case 'gearcase': return new THREE.Vector3(-1.72 + this.off.gearcase[0] * ex, .2, 1.3); case 'pinion': return v(-105, 32, 60, 'rotor'); case 'cables': return new THREE.Vector3(-1.35, 1.72, .05); case 'shaft': return v(70, 20, 60, 'rotor'); case 'coilcut': return v(68, 95, 180, 'stator'); case 'battery': return new THREE.Vector3(2, -2.4, 12); case 'motor': return new THREE.Vector3(.9, .6, -.6); case 'arrow': return v(64, 28, 40, 'rotor');
    }
  }
}
// signature strip: one electrical cycle, one lane per coil set. Filled in pole colours, so the pattern can be seen walking.
export function drawWaves(ctx, x, y, w, h, M, sol, theta, tok, { size = 16, family = 'Overpass', cur = null } = {}) {
  const lane = h / 3, amp = lane * .46, pos = M.wrap(M.thE(theta) + (sol.lead ?? 90)) / 360, k = Math.max(.12, Math.min(1, sol.I / 330)); ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, w, h, size * .35); ctx.clip(); ctx.fillStyle = tok.studio.petrol; ctx.fillRect(x, y, w, h);
  for (let p = 0; p < 3; p++) { const cy = y + lane * (p + .5), dead = sol.fault === 'phase' && p === 0; if (p) { ctx.fillStyle = 'rgba(255,255,255,.16)'; ctx.fillRect(x, y + lane * p, w, 1); }
    const val = u => dead ? 0 : sol.fault === 'frozen' ? [1, -.5, -.5][p] : sol.fault === 'phase' ? Math.cos((u * 360 - 120 * p) * Math.PI / 180) * .87 : Math.cos((u * 360 - 120 * p) * Math.PI / 180), N = Math.max(60, Math.round(w / 6));
    for (const s of [1, -1]) { ctx.beginPath(); ctx.moveTo(x, cy); for (let i = 0; i <= N; i++) ctx.lineTo(x + w * i / N, cy - Math.max(0, s * val(i / N)) * s * amp * k); ctx.lineTo(x + w, cy); ctx.closePath(); ctx.fillStyle = s > 0 ? tok.pole.south : tok.pole.north; ctx.fill(); }
    const v = cur ? cur[p] / 330 : val(pos) * k, px = x + w * pos; ctx.beginPath(); ctx.arc(px, cy - Math.max(-1, Math.min(1, v)) * amp, size * .36, 0, 7); ctx.fillStyle = '#fff'; ctx.fill();
    ctx.font = `600 ${size}px ${family}`; ctx.textBaseline = 'middle'; const t = dead ? `Coils ${'ABC'[p]}: disconnected` : `Coils ${'ABC'[p]}`, tw = ctx.measureText(t).width; ctx.fillStyle = 'rgba(18,48,59,.78)'; ctx.fillRect(x + size * .35, cy - size * .72, tw + size * .7, size * 1.44); ctx.fillStyle = '#fff'; ctx.fillText(t, x + size * .7, cy + size * .08); }
  ctx.fillStyle = '#fff'; ctx.fillRect(x + w * pos - size * .08, y, size * .16, h); ctx.restore();
}

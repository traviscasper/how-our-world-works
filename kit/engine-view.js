// Poses the four-stroke engine GLB from the pure model in engine-core.js. World units: decimetres.
import * as THREE from 'three';
import { clamp01, ease, lerp } from './stage.js';
const K = .01, P = (x, y, z, o = new THREE.Vector3()) => o.set(x * K, z * K, -y * K), rad = Math.PI / 180;
const NOISE = `float hw_h(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float hw_n(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hw_h(i),hw_h(i+vec3(1,0,0)),f.x),mix(hw_h(i+vec3(0,1,0)),hw_h(i+vec3(1,1,0)),f.x),f.y),mix(mix(hw_h(i+vec3(0,0,1)),hw_h(i+vec3(1,0,1)),f.x),mix(hw_h(i+vec3(0,1,1)),hw_h(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
export function castTexture(m, amt, scale) { // fine sand-cast grain computed in object space: no UVs or image files needed
  m.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vObj;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvObj=position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vObj;\n${NOISE}`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n{vec3 q=vObj*${scale.toFixed(1)};float k=${amt.toFixed(3)}*smoothstep(2.2,.35,length(fwidth(q)));vec3 g=vec3(hw_n(q+7.),hw_n(q+31.),hw_n(q+53.))-.5;normal=normalize(normal+g*k);}`);
  }; m.customProgramCacheKey = () => 'cast' + amt + scale;
}
const GAS_V = `attribute float aRoof; uniform float uCrown; varying vec3 vP; varying vec2 vQ;
void main(){ float t=position.y; vec3 p=vec3(position.x,mix(uCrown,aRoof,t),position.z); vP=p; vQ=vec2(t,0.); gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);} `;
const GAS_F = `${NOISE} uniform vec3 uFresh,uHot; uniform float uFA,uHA,uR,uTime; uniform vec3 uPlug; varying vec3 vP;
void main(){ float n=hw_n(vP*9.+uTime)*.6+hw_n(vP*21.-uTime*1.7)*.4; float d=distance(vP,uPlug)+(n-.5)*.22*smoothstep(0.,.2,uR); float in_=smoothstep(uR,uR-.07,d)*step(.001,uR);
 float edge=smoothstep(.10,.0,abs(d-uR))*step(.001,uR); vec3 c=mix(uFresh,uHot*(.8+.4*n),in_)+vec3(1.,.75,.35)*edge*.9*uHA; float a=mix(uFA*(.75+.5*n),uHA*(.8+.35*n),in_); a=max(a,edge*uHA); gl_FragColor=vec4(c,a);
 #include <colorspace_fragment>
}`;
export class EngineView {
  constructor(gltf, core, belt, tokens) {
    this.C = core; this.S = core.S; this.tok = tokens; this.group = new THREE.Group(); this.n = {}; const S = this.S;
    gltf.scale.setScalar(1); gltf.updateMatrixWorld(true); const holder = new THREE.Group(); holder.scale.setScalar(10); holder.add(gltf); this.group.add(holder);
    this.root = gltf.getObjectByName('root'); this.root.children.slice().forEach(o => { this.n[o.name] = o; o.userData.p = o.position.clone(); o.userData.r = o.quaternion.clone(); });
    this.mats = {}; this.clip = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 99);
    gltf.traverse(m => { if (!m.isMesh) return; m.castShadow = m.receiveShadow = true; const k = m.material.name; this.mats[k] ||= this.tune(k, m.material); m.material = this.mats[k]; m.userData.mat = k; });
    this.clipMats = Object.fromEntries(Object.entries(this.mats).map(([k, m]) => { const c = m.clone(); c.onBeforeCompile = m.onBeforeCompile; c.customProgramCacheKey = m.customProgramCacheKey; c.side = THREE.DoubleSide; c.clippingPlanes = [this.clip]; c.clipShadows = true; return [k, c]; }));
    this.buildBelt(belt); this.buildGas(); this.buildParticles(); this.buildSpark();
    this.shift = {}; this.statics = ['block', 'head', 'cover', 'sump', 'oil'];
  }
  tune(k, m) {
    m.envMapIntensity = 1; m.side = THREE.FrontSide;
    if (k === 'cast_aluminium') castTexture(m, .55, 420); if (k === 'cast_iron') castTexture(m, .8, 380); if (k === 'cut_face') { m.color.set(this.tok.studio.cut); m.roughness = .62; castTexture(m, .16, 500); }
    if (k === 'painted') { m.color.set('#24505F'); m.roughness = .42; } if (k === 'oil') { m.transparent = true; m.opacity = .82; }
    return m;
  }
  buildBelt(b) {
    const pts = b.belt.map(([y, z]) => [y, z]), seg = []; let len = 0; pts.forEach((p, i) => { const q = pts[(i + 1) % pts.length], d = Math.hypot(q[0] - p[0], q[1] - p[1]); seg.push([p, q, len, d]); len += d; });
    this.belt = { seg, len, count: Math.round(len / 7.854) }; const g = new THREE.BoxGeometry(.2, .024, .036);
    this.teeth = new THREE.InstancedMesh(g, this.mats.rubber, this.belt.count); this.teeth.frustumCulled = false; this.group.add(this.teeth); this.ribs = new THREE.InstancedMesh(new THREE.BoxGeometry(.2, .006, .01), new THREE.MeshStandardMaterial({ color: 0x4a5254, roughness: .7 }), this.belt.count); this.ribs.frustumCulled = false; this.group.add(this.ribs);
  }
  poseBelt(th, dx, show) {
    this.teeth.visible = this.ribs.visible = show; if (!show) return; const { seg, len, count } = this.belt, m = new THREE.Matrix4(), q = new THREE.Quaternion(), X = new THREE.Vector3(1, 0, 0), one = new THREE.Vector3(1, 1, 1), v = new THREE.Vector3(); let k = 0;
    const base = ((-th * rad * 25) % (len / count) + len / count) % (len / count);
    for (let i = 0; i < count; i++) {
      const s = i * len / count + base; while (k < seg.length - 1 && s > seg[k][2] + seg[k][3]) k++; const [a, b, s0, d] = seg[k], f = (s - s0) / d, y = lerp(a[0], b[0], f), z = lerp(a[1], b[1], f), ang = Math.atan2(b[1] - a[1], b[0] - a[0]), nx = -Math.sin(ang), nz = Math.cos(ang);
      q.setFromAxisAngle(X, -(Math.PI - ang)); P(this.S.beltX, y + nx * 2.2, z + nz * 2.2, v); v.x += dx; this.teeth.setMatrixAt(i, m.compose(v, q, one)); P(this.S.beltX, y - nx * 1.6, z - nz * 1.6, v); v.x += dx; this.ribs.setMatrixAt(i, m.compose(v, q, one));
    } this.teeth.instanceMatrix.needsUpdate = this.ribs.instanceMatrix.needsUpdate = true;
  }
  buildGas() {
    const { S, C } = this, R = C.B - .6, slices = 9, cols = 36;
    const make = (mode) => {
      const pos = [], roof = [], idx = []; let n = 0;
      for (let s = slices - 1; s >= 0; s--) { const d = .6 + (R - 3) * (s / slices), hw = Math.sqrt(R * R - d * d);
        for (let c = 0; c <= cols; c++) { const u = -hw + 2 * hw * c / cols, y = mode === 'front' ? u : -d, x = mode === 'front' ? -d : u; for (const t of [0, 1]) { pos.push(x * K, t, -y * K); roof.push((C.roof(y) - .3) * K); } if (c < cols) idx.push(n, n + 1, n + 2, n + 2, n + 1, n + 3); n += 2; } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('aRoof', new THREE.Float32BufferAttribute(roof, 1)); g.setIndex(idx); return g; };
    this.gasGeo = { front: make('front'), side: make('side') }; this.gas = []; this.glow = [];
    for (let i = 0; i < 4; i++) {
      const m = new THREE.ShaderMaterial({ vertexShader: GAS_V, fragmentShader: GAS_F, transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uCrown: { value: 0 }, uFresh: { value: new THREE.Color(this.tok.flow.freshCharge) }, uHot: { value: new THREE.Color() }, uFA: { value: 0 }, uHA: { value: 0 }, uR: { value: 0 }, uTime: { value: 0 }, uPlug: { value: new THREE.Vector3(0, (C.apex - 4) * K, 0) } } });
      const g = new THREE.Mesh(this.gasGeo.front, m); g.position.x = S.cylX[i] * K; g.frustumCulled = false; g.renderOrder = 5; this.group.add(g); this.gas.push(g);
      const l = new THREE.PointLight(0xff8a3c, 0, 5, 1.6); l.position.set(S.cylX[i] * K + .12, 2.05, 0); this.group.add(l); this.glow.push(l);
    }
  }
  buildParticles() {
    const S = this.S, N = this.N = 230; let s = 12345; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
    this.seed = [...Array(N)].map((_, i) => ({ te: 8 + 178 * Math.pow((i + rnd()) / N, .9), tx: 497 + 150 * Math.pow(rnd(), .85), u: rnd() * 2 - 1, v: Math.pow(rnd(), .5), h: .06 + .88 * rnd(), a: rnd(), b: rnd(), c: rnd() * 2 - 1, fuel: i % 9 === 0, w: rnd() * 6.28 }));
    this.parts = [0, 1, 2, 3].map(() => { const m = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial(), N); m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(N * 3), 3); m.frustumCulled = false; this.group.add(m); return m; });
    const path = side => { const C = this.C, ax = d => [side * (S.valveY + d * C.sinA), C.apex - S.valveY * C.tanA + d * C.cosA], Q = S.port.map(([d, z]) => z === null ? ax(d) : [side * d, z]);
      return t => { const k = 1 - t, w = [k * k * k, 3 * k * k * t, 3 * k * t * t, t * t * t]; return [0, 1].map(j => w.reduce((a, b, i) => a + b * Q[i][j], 0)); }; };
    this.port = { in: path(-1), ex: path(1) };
  }
  buildSpark() {
    const mk = r => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 2), new THREE.MeshBasicMaterial({ color: this.tok.flow.electricity, transparent: true, toneMapped: false })); m.visible = false; this.group.add(m); return m; };
    this.sparks = [0, 1, 2, 3].map(() => mk(.035));
  }
  // s: {theta, camTheta?, mode:'full'|'front'|'side', cut:0..1, explode:0..1, eng:{good,one}, gas:bool, particles:bool, time}
  update(s) {
    const { C, S, n } = this, mode = s.mode || 'full', cut = mode === 'full' ? 0 : (s.cut ?? 1), th = s.theta, tc = s.camTheta ?? th, ex = s.explode || 0, X = S.cylX; this.state = s;
    const E = this.off = { sump: [0, -2.7, 0], oil: [0, -2.7, 0], crank: [0, -1.35, 0], block: [0, 0, 0], piston: [0, 2.35, 0], head: [0, 3.35, 0], valve: [0, 5.0, 0], cam: [0, 5.9, 0], cover: [0, 7.1, 0], coil: [0, 8.1, 0], plug: [0, 6.6, 0], belt: [2.6, 0, 0], manifold_in: [0, 3.35, 2.6], manifold_ex: [0, 3.35, -2.2], dressing: [0, 0, 0] };
    const off = (k) => E[k].map(v => v * ex * 100), put = (o, k, x = 0, y = 0, z = 0) => { const e = off(k), p = o.userData.p; o.position.set(p.x + e[0] + x, p.y + e[1] + y, p.z + e[2] + z); };
    // which castings show; the full castings wipe away along the cut plane as `cut` goes 0 -> 1
    const span = mode === 'front' ? lerp(2.5, S.cylX[0] * K, ease(cut)) : lerp(2.6, 0, ease(cut)); this.clip.normal.set(mode === 'front' ? -1 : 0, 0, mode === 'side' ? 1 : 0); this.clip.constant = mode === 'full' ? 99 : span;
    const wiping = mode !== 'full' && cut < 1, cl = (o, on) => o.traverse(m => { if (m.isMesh) m.material = (on ? this.clipMats : this.mats)[m.userData.mat]; });
    for (const k of this.statics) { n[k + '_full'].visible = mode === 'full' || wiping; cl(n[k + '_full'], wiping); for (const m of ['front', 'side']) n[`${k}_${m}`].visible = mode === m; for (const m of ['full', 'front', 'side']) put(n[`${k}_${m}`], k); }
    const gone = { front: ['crank_front', 'cam_in_front', 'cam_ex_front', 'belt', 'coil_1', 'manifold_in', 'manifold_ex', 'dressing', ...['valve', 'spring', 'bucket'].flatMap(k => [`${k}_in_1_0`, `${k}_ex_1_0`])], side: ['manifold_in', 'manifold_ex', 'dressing'], full: [] }, all = [...new Set([...gone.front, ...gone.side])];
    for (const k of all) { const g = gone[mode].includes(k); n[k].visible = !g || wiping; cl(n[k], g && wiping); }
    const X3 = this._x ||= new THREE.Vector3(1, 0, 0), Y = this._y ||= new THREE.Vector3(0, 1, 0), v = this._v ||= new THREE.Vector3();
    for (const k of ['crank_rear', 'crank_front']) { n[k].quaternion.setFromAxisAngle(X3, -th * rad); put(n[k], 'crank'); }
    for (const a of ['in', 'ex']) for (const b of ['rear', 'front']) { const o = n[`cam_${a}_${b}`]; o.quaternion.setFromAxisAngle(X3, -tc * rad / 2); put(o, 'cam'); }
    for (const k of ['belt', 'manifold_in', 'manifold_ex', 'dressing']) put(n[k], k); n.belt.visible = n.belt.visible && !(ex > .001 && false);
    this.poseBelt(th, E.belt[0] * ex, mode !== 'front' || wiping);
    if (wiping && mode === 'front') this.teeth.visible = this.ribs.visible = span > 2.2;
    for (let i = 0; i < 4; i++) {
      const a = (th - S.firingOffset[i]) * rad, y = C.r * Math.sin(a), z = C.r * Math.cos(a), h = C.pinHeight(th - S.firingOffset[i]), pi = n[`piston_${i + 1}`], ro = n[`rod_${i + 1}`], e = off('piston');
      pi.position.set(X[i], h + e[1], 0); ro.position.set(X[i], z + e[1], -y); ro.quaternion.setFromAxisAngle(X3, Math.asin(y / C.L));
      for (const w of ['in', 'ex']) { const l = C.lift(tc - S.firingOffset[i], w); for (const k of [0, 1]) for (const kind of ['valve', 'bucket', 'spring']) { const o = n[`${kind}_${w}_${i + 1}_${k}`]; put(o, 'valve'); v.copy(Y).applyQuaternion(o.userData.r); if (kind === 'spring') o.scale.y = (33 - l) / 33; else o.position.addScaledVector(v, -l); } }
      put(n[`plug_${i + 1}`], 'plug'); put(n[`coil_${i + 1}`], 'coil');
    }
    this.gasState(s, mode, cut, ex);
  }
  flame(i, s) { // everything the viewer needs to know about the gas in cylinder i
    const { C } = this, a = C.cyl(s.theta, i), sim = i === 0 ? s.eng.one : s.eng.good, xb = C.at(sim.xb, Math.min(a, 719)), T = C.at(sim.T, a), hot = new THREE.Color(), t = clamp01((T - 1050) / 1500);
    if (a > 330) { const q = t > .5 ? [[1, .30, .03], [1, .66, .12], (t - .5) * 2] : [[.36, .27, .22], [1, .30, .03], ease(t * 2)]; hot.setRGB(...[0, 1, 2].map(i => lerp(q[0][i], q[1][i], q[2]))); hot.convertSRGBToLinear && 0; } return { a, sim, xb, T, hot, t };
  }
  gasState(s, mode, cut, ex) {
    const { C, S } = this, on = s.gas !== false && ex < .001 && mode !== 'full' && s.eng;
    for (let i = 0; i < 4; i++) {
      const g = this.gas[i], pt = this.parts[i], show = on && (mode === 'side' || i === 0) && cut > .98; g.visible = show && s.fill !== false; pt.visible = show && s.particles !== false; this.glow[i].intensity = 0; this.sparks[i].visible = false; if (!show) continue;
      g.geometry = this.gasGeo[mode]; const f = this.flame(i, s), u = g.material.uniforms, a = f.a, crown = C.crown(a), burnt = f.xb > .0005 && a > 330;
      const dens = clamp01((C.volume(180) / C.volume(a) - 1) / 9), fa = a < 180 ? .10 * Math.min(1, a / 60) : .10 + .27 * dens, fade = a > 540 ? Math.max(.25, 1 - (a - 540) / 180 * .7) : 1;
      u.uCrown.value = (crown - (Math.random, 0)) * K; u.uFA.value = f.sim.fuel || a > 0 ? (a > 540 && !f.sim.burns ? .08 : fa) : fa; u.uHA.value = burnt ? lerp(.14, .60, Math.min(1, f.t * 1.5)) * fade : 0; u.uHot.value.copy(f.hot); u.uTime.value = (s.time || 0) * 1.5 + a * .02;
      u.uR.value = burnt ? Math.max(.03, Math.cbrt(f.xb) * .56) + (f.xb > .97 ? 5 : 0) : 0; f.R = u.uR.value; f.crown = crown;
      const b = burnt ? f.t * f.t * clamp01(f.xb * 4) * fade : 0; this.glow[i].intensity = b * 9; this.glow[i].position.y = lerp(crown, C.apex, .6) * K;
      const ds = a - f.sim.sparkAt; if (f.sim.fault !== 'spark' && ds > -1 && ds < 16) { const sp = this.sparks[i]; sp.visible = true; sp.position.set(S.cylX[i] * K + .02, (C.apex - 2.8) * K, 0); sp.scale.setScalar(1.6 - ds / 16 + .3 * Math.sin(ds * 9)); this.glow[i].intensity += 2.2 * (1 - ds / 16); }
      if (pt.visible) this.poseParticles(i, pt, f, mode, s);
    }
  }
  poseParticles(i, mesh, f, mode, s) {
    const { C, S } = this, m = new THREE.Matrix4(), v = new THREE.Vector3(), w = new THREE.Vector3(), col = new THREE.Color(), blue = this._b ||= new THREE.Color(this.tok.flow.freshCharge), fuel = this._f ||= new THREE.Color(this.tok.flow.fuel), smoke = this._s ||= new THREE.Color(this.tok.flow.exhaust), a = f.a, cx = S.cylX[i], th = s.throttle ?? 1;
    const edge = (p, side, sc) => { const R = (side < 0 ? S.intakeDia : S.exhaustDia) / 2, l = C.lift(a, side < 0 ? 'in' : 'ex'), d = -l * .5; const y = side * (S.valveY + d * C.sinA) + Math.sin(p.w) * R * .95, z = C.apex - S.valveY * C.tanA + d * C.cosA - side * Math.sin(p.w) * R * C.sinA * 1.0; return P(cx - 17 - Math.cos(p.w) * R * .8, y, z, w); };
    const inCyl = p => { const R = (C.B - 4), h = Math.min(.96, Math.max(.04, p.h + .06 * Math.sin(p.w + a * .05))), rr = R * p.v, an = p.w + a * .012 * (1 + p.b); let x = rr * Math.cos(an), y = rr * Math.sin(an); if (mode === 'front') x = -Math.abs(x) - 1; else y = -Math.abs(y) - 1; const rf = C.roof(y) - 2, cr = f.crown + 1.5; return P(cx + x, y, lerp(cr, Math.max(cr, rf), h), v); };
    const inPort = (p, side, t) => { const [y, z] = this.port[side < 0 ? 'in' : 'ex'](t); return P(cx - (mode === 'front' ? 3 + 25 * p.a : 28 * p.u), y, z + p.c * 9, v); };
    for (let k = 0; k < this.N; k++) {
      const p = this.seed[k]; let sz = p.fuel ? .013 : .0165, vis = 1, burntp = false, inC = false; if (k / this.N > .25 + .75 * th) vis = 0;
      if (p.fuel && !f.sim.fuel) vis = 0;
      if (a < p.te) { const q = 1 - (p.te - a) / 60; if (q < 0 || (mode === 'side' && false)) vis = 0; else { inPort(p, -1, 1 - q * .97); vis *= Math.min(1, q * 6) * Math.min(1, a / 8 + (q > .5 ? 0 : .3)); } }
      else if (a < p.te + 42) { const q = ease((a - p.te) / 42); inCyl(p); edge(p, -1); v.lerpVectors(w.clone(), v, q); }
      else if (a < p.tx) { inCyl(p); inC = true; }
      else if (a < p.tx + 24) { const q = ease((a - p.tx) / 24); inCyl(p); edge(p, 1); if (mode === 'side') vis *= 1 - q; v.lerp(w, q); inC = true; }
      else if (a < p.tx + 78 && mode !== 'side') { const q = (a - p.tx - 24) / 54; inPort(p, 1, q); vis *= Math.min(1, (1 - q) * 5); } else vis = 0;
      if (f.R > 0 && a > 330) { const dx = v.x - cx * K, dy = v.y - (C.apex - 4) * K; burntp = a > 420 || Math.hypot(dx, dy, v.z) < f.R; }
      if (burntp && a < 720 && f.sim.burns) { col.copy(f.hot).lerp(smoke, clamp01((a - 470) / 120)); if (a < 480) sz *= 1.1; } else col.copy(p.fuel ? fuel : blue);
      m.makeScale(sz * vis, sz * vis, sz * vis); m.setPosition(v); mesh.setMatrixAt(k, m); mesh.setColorAt(k, col);
    } mesh.instanceMatrix.needsUpdate = true; mesh.instanceColor.needsUpdate = true;
  }
  anchor(name) { // world position of a named feature for callouts
    const { C, S, state: s } = this, th = s.theta, ex = s.explode || 0, o = (k, x, y, z) => { const v = P(x, y, z), e = this.off[k]; v.x += e[0] * ex; v.y += e[1] * ex; v.z += e[2] * ex; return v.applyMatrix4(this.group.matrixWorld); }, m = name.match(/^(\w+?)(?:_(\d))?$/), i = (m[2] || 1) - 1, x = S.cylX[i], a = (th - S.firingOffset[i]), h = C.pinHeight(a), front = s.mode === 'front', y = C.r * Math.sin(a * rad), z = C.r * Math.cos(a * rad), va = (sd, d) => [sd * (S.valveY + d * C.sinA), C.apex - S.valveY * C.tanA + d * C.cosA], sd = s.mode === 'side';
    switch (m[1]) {
      case 'piston': return o('piston', x + (front ? 30 : 0), front ? -22 : 43, h - 4); case 'rings': return o('piston', x, 43, h + 18); case 'pin': return o('piston', x + 32, 0, h);
      case 'rod': return o('piston', x + 8, y * .45, z + C.L * .55); case 'crankpin': return o('crank', x + 14, y, z); case 'crank': return s.mode === 'front' ? o('crank', x - 13, -y * .9, -z * .9) : o('crank', X4(S, i) , 27, 0);
      case 'crankshaft': return o('crank', 226, 6, 0); case 'intake_valve': case 'intake': return o('valve', x - 17, ...va(-1, -C.lift(th - S.firingOffset[i], 'in') + 3)); case 'exhaust': return o('valve', x - (front ? 17 : -17), ...va(1, -C.lift(th - S.firingOffset[i], 'ex') + 3));
      case 'spring': return o('valve', x - 17, ...va(-1, 72)); case 'camin': return o('cam', front ? x : x + 17, -53.8, 337.9 + 8); case 'camex': return o('cam', x, 53.8, 337.9 + 8); case 'plug': return o('plug', x + 4, 0, ex > .1 ? 270 : 252); case 'spark': return o('plug', x, 0, C.apex - 4);
      case 'inport': return o('head', x - 6, -80, 262); case 'export': return o('head', x - 6, 80, 262); case 'block': return front ? o('block', x, 66, 150) : o('block', 60, 74, 150); case 'coolant': return o('block', x, 54, 170); case 'coolantL': return o('block', x, -54, 170); case 'head': return o('head', front ? x : 80, front ? 78 : 90, 292); case 'cover': return o('cover', 60, 84, 384); case 'sump': return o('sump', 100, 82, -105); case 'belt': return o('belt', 226, 52, 200); case 'camsprocket': return o('cam', 228, 53.8 + 38, 337.9); case 'cranksprocket': return o('crank', 228, 0, -22); case 'flywheel': return o('crank', -226, 120, -40); case 'chamber': return o('head', x, -10, (C.crown(a) + C.apex) / 2); case 'manifold_in': return o('manifold_in', 0, -215, 400); case 'manifold_ex': return o('manifold_ex', 60, 180, 200); case 'coil': return o('coil', x, 10, 416); case 'oil': return o('sump', 100, 60, -112);
    }
  }
}
const X4 = (S, i) => (S.cylX[i] + S.cylX[Math.min(3, i + 1)]) / 2;
export class CarView {
  constructor(gltf, tokens) {
    this.group = new THREE.Group(); const h = new THREE.Group(); h.scale.setScalar(10); h.add(gltf); this.group.add(h); this.n = {}; gltf.getObjectByName('root').children.forEach(o => { this.n[o.name] = o; o.userData.r = o.quaternion.clone(); });
    this.group.position.set(-1.5, -.6, 1.8); gltf.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    this.shell = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.FrontSide, uniforms: { uA: { value: 0 }, uC: { value: new THREE.Color(tokens.studio.petrol) } },
      vertexShader: 'varying vec3 vN,vV; void main(){ vec4 p=modelViewMatrix*vec4(position,1.); vN=normalMatrix*normal; vV=-p.xyz; gl_Position=projectionMatrix*p; }',
      fragmentShader: 'uniform float uA; uniform vec3 uC; varying vec3 vN,vV; void main(){ float f=1.-abs(dot(normalize(vN),normalize(vV))); float s=pow(max(0.,dot(normalize(vN),normalize(vec3(.3,.9,.4)))),24.); gl_FragColor=vec4(mix(uC,vec3(1.),s*.7),(.10+.85*pow(f,1.7)+s*.35)*uA);\n#include <colorspace_fragment>\n}' });
    this.paint = new THREE.MeshPhysicalMaterial({ color: tokens.studio.cut, metalness: .1, roughness: .32, clearcoat: 1, clearcoatRoughness: .08, transparent: true }); this.glass = new THREE.MeshPhysicalMaterial({ color: 0x0b1519, metalness: .2, roughness: .08, clearcoat: 1, transparent: true }); this.lamp = new THREE.MeshPhysicalMaterial({ color: 0xe8efee, metalness: .4, roughness: .15, clearcoat: 1, transparent: true });
    this.xray = []; this.body = []; const list = []; this.n.car_shell.traverse(m => m.isMesh && list.push(m)); for (const m of list) { const k = m.material.name, c = m.clone(); c.material = k === 'glass' ? this.glass : k === 'ceramic' ? this.lamp : this.paint; c.renderOrder = 7; m.parent.add(c); this.body.push(c); m.material = this.shell; m.renderOrder = 8; m.castShadow = false; this.xray.push(m); }
  }
  update(solid, ghost, roll) { // solid paint -> x-ray glass
    this.shell.uniforms.uA.value = ghost; for (const m of this.xray) m.visible = ghost > .01; for (const m of [this.paint, this.glass, this.lamp]) { m.opacity = solid; m.transparent = solid < .999; m.depthWrite = solid > .999; } for (const m of this.body) { m.visible = solid > .01; m.castShadow = solid > .5; }
    const q = new THREE.Quaternion(), Y = new THREE.Vector3(0, 1, 0); for (const k of ['fr', 'rr', 'fl', 'rl']) { const o = this.n['wheel_' + k]; o.quaternion.copy(o.userData.r).multiply(q.setFromAxisAngle(Y, (k[1] === 'r' ? -1 : 1) * roll)); }
  }
}

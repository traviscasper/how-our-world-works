// Generic posable model for Shorts: any GLB from blender_kit, plus section wipes, flows and anchors.
// Coordinates everywhere are the Blender ones (x, y, z with z up) in model units; 100 units = 1 world unit.
import * as THREE from 'three'; import { clamp01, ease, lerp } from './stage.js'; import { castTexture } from './engine-view.js';
export const P = (x, y, z, o = new THREE.Vector3()) => o.set(x * .01, z * .01, -y * .01); export const rad = Math.PI / 180;
const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1);
export class Machine {
  constructor(gltf, tok, tune = {}) {
    this.tok = tok; this.group = new THREE.Group(); const h = new THREE.Group(); h.scale.setScalar(10); h.add(gltf); this.group.add(h); this.n = {}; this.mats = {}; this.clip = new THREE.Plane(new THREE.Vector3(0, 0, 1), 99);
    this.root = gltf.getObjectByName('root'); this.root.children.forEach(o => { this.n[o.name] = o; o.userData.p = o.position.clone(); o.userData.r = o.quaternion.clone(); });
    gltf.traverse(m => { if (!m.isMesh) return; m.castShadow = m.receiveShadow = true; const k = m.material.name; this.mats[k] ||= this.tune(k, m.material, tune); m.material = this.mats[k]; m.userData.mat = k; if (['water', 'glass'].includes(k)) { m.castShadow = false; m.renderOrder = 4; } });
    this.clipMats = Object.fromEntries(Object.entries(this.mats).map(([k, m]) => { const c = m.clone(); c.onBeforeCompile = m.onBeforeCompile; c.customProgramCacheKey = m.customProgramCacheKey; c.side = 2; c.clippingPlanes = [this.clip]; c.clipShadows = true; return [k, c]; }));
  }
  tune(k, m, t) {
    m.side = THREE.FrontSide; const set = (c, r, me) => { if (c) m.color.set(c); if (r !== undefined) m.roughness = r; if (me !== undefined) m.metalness = me; };
    if (k === 'cut_face') { set(this.tok.studio.cut, .62); castTexture(m, .05, 1.2); } if (k === 'cast_aluminium') castTexture(m, .06, 1); if (k === 'painted') set('#24505F', .42); if (k === 'forged') set('#7D868A', .34); if (k === 'concrete') { set('#A9A79F', .9); castTexture(m, .10, .5); } if (k === 'sand') castTexture(m, .9, .9); if (k === 'gravel') castTexture(m, 1.4, .35);
    if (k === 'water') { set(this.tok.flow.freshCharge, .12, 0); m.transparent = true; m.opacity = .52; m.depthWrite = false; } if (k === 'glass') { set('#BFD9DE', .05, 0); m.transparent = true; m.opacity = .28; m.depthWrite = false; } if (k === 'graphite') set('#4B5258', .6); if (k === 'accent') set(this.tok.flow.freshCharge, .4); if (k === 'mud') set('#6B4A2B', .9); if (k === 'white') set('#E9ECEA', .45); t[k]?.(m); return m;
  }
  own(name) { this.n[name].traverse(m => { if (m.isMesh) { m.material = m.material.clone(); m.userData.own = 1; } }); return this; }   // give one part its own material, so it can change color
  mat(name) { let r; this.n[name].traverse(m => { if (m.isMesh && !r) r = m.material; }); return r; }
  show(names, on) { for (const k of [].concat(names)) this.n[k].visible = on; }
  spin(k, axis, deg) { this.n[k].quaternion.setFromAxisAngle({ x: X, y: Z, z: Y }[axis], deg * rad * (axis === 'y' ? -1 : 1)).multiply(this.n[k].userData.r); }   // about a Blender axis
  move(k, x = 0, y = 0, z = 0) { const o = this.n[k], p = o.userData.p; o.position.set(p.x + x, p.y + z, p.z - y); }
  whole(x = 0, y = 0, z = 0, pitch = 0, yaw = 0, roll = 0) { this.root.position.set(x * .001, z * .001, -y * .001); this.root.rotation.set(roll * rad, yaw * rad, -pitch * rad, 'YZX'); this.root.updateMatrixWorld(true); }   // move the entire model: pitch is nose up when the nose is +X
  // stretch a unit rod (100 long, along Z from its origin) between two points
  rod(k, a, b) { const o = this.n[k], d = new THREE.Vector3(b[0] - a[0], b[2] - a[2], -(b[1] - a[1])), l = d.length(); o.position.set(a[0], a[2], -a[1]); o.quaternion.setFromUnitVectors(Y, d.normalize()); o.scale.set(1, l / 100, 1); }
  // wipe a cut across: keeps everything on the low side of `axis`; amount t 0..1 moves the plane from `from` to `to`
  cut({ axis = 'y', from, to, t, sign = 1, gone = [] }) {
    const c = lerp(from, to, ease(t)) * .01, N = { x: [-1, 0, 0], y: [0, 0, 1], z: [0, -1, 0] }[axis]; this.clip.normal.set(...N).multiplyScalar(sign); this.clip.constant = c * sign; const wiping = t > 0 && t < 1;
    const put = (o, on) => o.traverse(m => { if (m.isMesh && !m.userData.own) m.material = (on ? this.clipMats : this.mats)[m.userData.mat]; });
    for (const k in this.n) { if (k.endsWith('_full')) { this.n[k].visible = t < 1; put(this.n[k], wiping); } else if (k.endsWith('_cut')) this.n[k].visible = t > 0; } for (const k of gone) { this.n[k].visible = t < 1; put(this.n[k], wiping); }
  }
  at(p, node) { const v = P(...p); if (!node) return v; const o = node === 'root' ? this.root : this.n[node]; v.multiplyScalar(100); return o.localToWorld(v); }   // point given in the node's own (Blender-axis) space, or in the scene
}
// particles that run along a path. pts: [[x,y,z],...]; spread: random offset in units
export class Flow {
  constructor(group, pts, { n = 40, size = 3, color = '#1C7BD4', spread = 0, closed = false, seed = 7 } = {}) {
    this.curve = new THREE.CatmullRomCurve3(pts.map(p => P(...p)), closed, 'centripetal'); this.nn = n; let s = seed * 7919; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; this.sd = [...Array(n)].map((_, i) => ({ u: (i + r() * .8) / n, o: new THREE.Vector3(r() - .5, r() - .5, r() - .5).multiplyScalar(spread * .02), k: .7 + .6 * r(), v: .85 + .3 * r() })); this.size = size * .01;
    this.mesh = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial(), n); this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3); this.mesh.frustumCulled = false; group.add(this.mesh); this.c = new THREE.Color(color); this.m = new THREE.Matrix4(); this.v = new THREE.Vector3(); this.q = new THREE.Color();
  }
  // phase: how far along everything has moved (1 = whole path). vis 0..1. shape(u, seed) -> {size, color, spread, push:[x,y,z]}
  update(phase, vis = 1, shape) { const { mesh, m, v, q } = this; mesh.visible = vis > .01; if (!mesh.visible) return; this.sd.forEach((d, i) => { const u = ((d.u + phase) % 1 + 1) % 1, f = shape?.(u, d, i) || {}; this.curve.getPoint(u, v).addScaledVector(d.o, f.spread ?? 1); if (f.push) v.add(P(...f.push, this.t ||= new THREE.Vector3())); const z = this.size * d.k * vis * (f.size ?? 1) * Math.min(1, u * 14, (1 - u) * 14); m.makeScale(z, z, z).setPosition(v); mesh.setMatrixAt(i, m); mesh.setColorAt(i, f.color ? q.set(f.color) : this.c); }); mesh.instanceMatrix.needsUpdate = mesh.instanceColor.needsUpdate = true; }
}
// free particles placed by a function: place(i, seed) -> [x,y,z,size,color] or null
export class Cloud {
  constructor(group, n, { seed = 3, geo } = {}) { let s = seed * 6151; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; this.sd = [...Array(n)].map(() => [r(), r(), r(), r(), r()]); this.mesh = new THREE.InstancedMesh(geo || new THREE.IcosahedronGeometry(1, 1), new THREE.MeshBasicMaterial(), n); this.mesh.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3); this.mesh.frustumCulled = false; group.add(this.mesh); this.m = new THREE.Matrix4(); this.v = new THREE.Vector3(); this.q = new THREE.Color(); }
  update(on, place) { this.mesh.visible = on; if (!on) return; this.sd.forEach((d, i) => { const p = place(i, d) || [0, 0, 0, 0, '#fff']; this.m.makeScale(p[3] * .01, p[3] * .01, p[3] * .01).setPosition(P(p[0], p[1], p[2], this.v)); this.mesh.setMatrixAt(i, this.m); this.mesh.setColorAt(i, this.q.set(p[4])); }); this.mesh.instanceMatrix.needsUpdate = this.mesh.instanceColor.needsUpdate = true; }
}
export const seg = (t, a, b) => ease((t - a) / (b - a)), lin = (t, a, b) => clamp01((t - a) / (b - a)), win = (t, a, b, f = .3) => Math.min(clamp01((t - a) / f), clamp01((b - t) / f));
export const L = (t, a, b, text, at, x = {}) => ({ text, at, alpha: win(t, a, b), grow: seg(t, a, a + .45), ...x });

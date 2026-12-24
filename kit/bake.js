// Pose dump for the Blender export of the two hand-built episodes (Shorts made with short-runner have their own).
import * as THREE from 'three'; import { particles } from './short-runner.js';
const r = v => +v.toFixed(5), row = (p, q, s, on) => [...p.toArray(), ...q.toArray(), ...s.toArray(), on ? 1 : 0].map(r);
export function bakeScene(S, V, car) {
  S.scene.updateMatrixWorld(); const o = {}; for (const k in V.n) { const n = V.n[k]; o[k] = row(n.position, n.quaternion, n.scale, n.visible && n.parent); } o.root = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1];
  if (car) for (const k in car.n) { const p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3(), n = car.n[k]; n.matrixWorld.decompose(p, q, s); let op = 0; n.traverse(m => { if (m.isMesh) for (const x of [].concat(m.material)) op = Math.max(op, x.opacity ?? 1); }); o['car:' + k] = row(p, q, s, car.group.visible && n.visible && op > .5); }
  if (V.teeth) o.belt = [V.teeth.position.x * 100, 0, 0, 0, 0, 0, 1, 1, 1, 1, V.teeth.visible ? 1 : 0]; const c = S.camera; return { o, p: particles(S.scene), cam: [...c.position.toArray(), ...c.quaternion.toArray(), c.fov].map(r) };
}

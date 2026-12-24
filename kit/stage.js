// Studio stage shared by every episode: renderer, softbox environment, key light, seamless floor, camera moves.
import * as THREE from 'three';
export const ease = t => { t = Math.min(1, Math.max(0, t)); return t * t * t * (t * (6 * t - 15) + 10); };
export const clamp01 = t => Math.min(1, Math.max(0, t));
export const lerp = (a, b, t) => a + (b - a) * t;
export function makeStage(canvas, tokens, { shadow = 2048, antialias = true, preserve = false } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias, preserveDrawingBuffer: preserve, powerPreference: 'high-performance' });
  renderer.shadowMap.enabled = shadow > 0; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.localClippingEnabled = true;
  renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = 1.0;
  const scene = new THREE.Scene(), back = new THREE.Color(tokens.studio.backdrop); scene.background = back; scene.fog = new THREE.Fog(back, 22, 75);
  // environment: a dark room with three softboxes, so metal gets clean studio highlights
  const env = new THREE.Scene(); env.background = new THREE.Color(0x59625f);
  const soft = (w, h, p, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(i, i, i * .97), side: 2 })); m.position.set(...p); m.lookAt(0, 0, 0); env.add(m); };
  soft(9, 5, [0, 9, 2], 9); soft(4, 9, [10, 3, 5], 6); soft(4, 9, [6, 2, -10], 4); soft(3, 8, [-9, 3, 7], 3); soft(14, 1.2, [3, 5, -9], 5); soft(20, 20, [0, -9, 0], .28);
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(env, .03).texture; scene.environmentIntensity = .62; pm.dispose();
  const key = new THREE.DirectionalLight(0xfff1dc, 2.5); key.position.set(12, 15, -4); key.castShadow = shadow > 0; key.shadow.mapSize.set(shadow || 1, shadow || 1);
  Object.assign(key.shadow.camera, { left: -9, right: 9, top: 11, bottom: -9, near: 2, far: 45 }); key.shadow.bias = -.0004; key.shadow.normalBias = .03; key.shadow.radius = 4; scene.add(key, key.target);
  const fill = new THREE.DirectionalLight(0xdcecff, .7); fill.position.set(9, 3, 12); scene.add(fill);
  const floor = new THREE.Mesh(new THREE.CircleGeometry(140, 64), new THREE.MeshStandardMaterial({ color: tokens.studio.floor, roughness: 1, metalness: 0, envMapIntensity: .55 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -1.56; floor.receiveShadow = true; scene.add(floor);
  const camera = new THREE.PerspectiveCamera(30, 16 / 9, .3, 260);
  return { THREE, renderer, scene, camera, key, floor, fill, tokens };
}
// Camera pose {t:[x,y,z] target, az, el (deg), d distance, fov}. az 0 looks from the front (+X), 90 from the exhaust side.
export function applyCam(camera, c) {
  const a = c.az * Math.PI / 180, e = c.el * Math.PI / 180, k = Math.cos(e) * c.d;
  camera.position.set(c.t[0] + k * Math.cos(a), c.t[1] + Math.sin(e) * c.d, c.t[2] - k * Math.sin(a));
  if (c.fov && camera.fov !== c.fov) { camera.fov = c.fov; }
  camera.lookAt(...c.t); camera.updateProjectionMatrix(); camera.updateMatrixWorld();
}
export function mixCam(a, b, u) { return { t: a.t.map((v, i) => lerp(v, b.t[i], u)), az: lerp(a.az, b.az, u), el: lerp(a.el, b.el, u), d: Math.exp(lerp(Math.log(a.d), Math.log(b.d), u)), fov: lerp(a.fov || 30, b.fov || 30, u) }; }

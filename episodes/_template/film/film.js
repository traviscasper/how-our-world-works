// Generic frame renderer. You should rarely need to edit this: change director.js instead.
import * as THREE from 'three'; import A from '../../../build/assets.js'; import { makeStage, applyCam } from '../../../kit/stage.js'; import { drawCallouts } from '../../../kit/callouts.js'; import { drawMark, vignette } from '../../../kit/cycle-strip.js'; import { loadModel, loadFonts } from '../../../kit/load.js'; import { direct, pose, total } from './director.js';
let S, n = {}, W, H, ctx, out, kind;
window.setup = async (k, scale = 1) => {
  kind = k;[W, H] = (k === 'short' ? [1080, 1920] : [1920, 1080]).map(v => Math.round(v * scale)); const gl = document.createElement('canvas'); S = makeStage(gl, A.tokens, { shadow: 1536, preserve: true }); S.renderer.setPixelRatio(1); S.renderer.setSize(W, H, false); S.camera.aspect = W / H; await loadFonts(A.fonts);
  const g = await loadModel(A.machine), h = new THREE.Group(); h.scale.setScalar(10); h.add(g); S.scene.add(h); g.traverse(m => { if (m.isMesh) m.castShadow = m.receiveShadow = true; if (m.name) n[m.name] = m; }); h.updateMatrixWorld(true); S.floor.position.y = new THREE.Box3().setFromObject(h).min.y;
  out = document.createElement('canvas'); out.width = W; out.height = H; ctx = out.getContext('2d'); return { cues: {}, frames: total(k) * 30, total: total(k) };
};
window.frame = (i, q = .93) => {
  const s = direct(i / 30, kind), u = Math.min(W, H) / 1080, tall = kind === 'short'; pose(n, s, A.spec); applyCam(S.camera, s.cam); S.renderer.render(S.scene, S.camera); ctx.drawImage(S.renderer.domElement, 0, 0); vignette(ctx, W, H);
  drawCallouts(ctx, W, H, S.camera, s.labels.map(l => ({ ...l, pos: n[l.part].getWorldPosition(new THREE.Vector3()) })), { size: 34 * u, ink: A.tokens.studio.ink, top: tall ? 480 * u : 0, bottom: H * .1, left: W * .04, right: W * .04 });
  if (tall) { ctx.fillStyle = A.tokens.studio.petrol; ctx.fillRect(0, 0, W, 470 * u); ctx.fillStyle = A.tokens.studio.cut; ctx.fillRect(0, 470 * u, W, 10 * u); }
  ctx.textBaseline = 'alphabetic'; ctx.fillStyle = tall ? '#fff' : A.tokens.studio.ink; ctx.font = `800 ${(tall ? 76 : 84) * u}px Overpass`; ctx.fillText(s.title, 76 * u, (tall ? 290 : 170) * u); drawMark(ctx, 100 * u, (tall ? 118 : 60) * u, 20 * u, tall ? '#fff' : A.tokens.studio.petrol, A.tokens.studio.cut); return out.toDataURL('image/jpeg', q);
};

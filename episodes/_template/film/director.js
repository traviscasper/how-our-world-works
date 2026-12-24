// Cameras, machine state and labels as pure functions of time t (seconds). kind is 'film' (16:9) or 'short' (9:16).
import { mixCam, ease } from '../../../kit/stage.js';
export const total = kind => kind === 'short' ? 6 : 8;
export function direct(t, kind) {
  const tall = kind === 'short', a = { t: [.6, 0, 0], az: -60, el: 18, d: tall ? 15 : 9, fov: 28 }, b = { t: [.6, 0, 0], az: -88, el: 8, d: tall ? 12 : 7, fov: 28 };
  return { theta: t * 60, cam: mixCam(a, b, ease(t / 4)), title: 'Replace this machine', labels: [{ part: 'gear_a', text: '16 teeth', side: 'l', alpha: 1 }, { part: 'gear_b', text: '32 teeth: half speed', side: 'r', alpha: 1 }] };
}
export function pose(n, s, spec) { // move named model parts. Rotation is about the part's own origin.
  n.gear_a.rotation.z = -s.theta * Math.PI / 180; n.gear_b.rotation.z = s.theta * Math.PI / 180 * spec.teethA / spec.teethB + Math.PI / spec.teethB;
}

// The channel's signature instrument: one full machine cycle drawn as a strip you can read (and, on the web, drag).
import { STROKES } from './engine-core.js';
export function drawCycle(ctx, x, y, w, h, C, sim, theta, tok, { dots = [0], size = 16, names = true, family = 'Overpass', active = true, peak = 80 } = {}) {
  const X = a => x + a / 720 * w, cols = [tok.flow.freshCharge, '#3E63A8', tok.flow.burning, tok.flow.exhaust], a = C.wrap(theta), cur = Math.min(3, Math.floor(a / 180)), head = names ? size * 2.05 : 0, gy = y + head, gh = h - head, base = y + h, lo = size * .75;
  ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, w, h, size * .35); ctx.clip(); ctx.fillStyle = tok.studio.petrol; ctx.fillRect(x, y, w, h);
  for (let i = 0; i < 4; i++) { ctx.globalAlpha = i === cur && active ? .95 : .30; ctx.fillStyle = cols[i]; ctx.fillRect(X(i * 180) + (i ? 1 : 0), y, w / 4 - (i ? 1 : 0), h); }
  ctx.globalAlpha = 1; ctx.textBaseline = 'middle';
  for (const [k, col] of [['in', '#9CCBFF'], ['ex', '#D9CFC8']]) { ctx.beginPath(); for (let d = 0; d <= 720; d += 3) { const v = base - lo - C.lift(d, k) / C.S.maxLift * gh * .42; d ? ctx.lineTo(X(d), v) : ctx.moveTo(X(d), v); } ctx.strokeStyle = col; ctx.lineWidth = size * .1; ctx.setLineDash([size * .35, size * .28]); ctx.stroke(); ctx.setLineDash([]); }
  const py = d => base - lo - Math.min(1, sim.p[d] / 100 / peak) * (gh - lo) * .96;
  ctx.beginPath(); ctx.moveTo(X(0), base); for (let d = 0; d <= 720; d += 2) ctx.lineTo(X(d), py(d)); ctx.lineTo(X(720), base); ctx.globalAlpha = .22; ctx.fillStyle = '#fff'; ctx.fill(); ctx.globalAlpha = 1;
  ctx.beginPath(); for (let d = 0; d <= 720; d += 2) d ? ctx.lineTo(X(d), py(d)) : ctx.moveTo(X(d), py(d)); ctx.strokeStyle = '#fff'; ctx.lineWidth = size * .17; ctx.stroke();
  if (sim.fault !== 'spark') { const sx = X(sim.sparkAt); ctx.fillStyle = tok.flow.electricity; ctx.beginPath(); const q = size * .42, sy = py(Math.round(sim.sparkAt)) - size * .9; ctx.moveTo(sx + q * .3, sy - q * 1.5); ctx.lineTo(sx - q * .7, sy + q * .2); ctx.lineTo(sx, sy + q * .2); ctx.lineTo(sx - q * .3, sy + q * 1.5); ctx.lineTo(sx + q * .7, sy - q * .3); ctx.lineTo(sx, sy - q * .3); ctx.closePath(); ctx.fill(); }
  if (names) STROKES.forEach((n, i) => { ctx.font = `${i === cur && active ? 800 : 600} ${size}px ${family}`; ctx.fillStyle = '#fff'; ctx.globalAlpha = i === cur && active ? 1 : .8; ctx.fillText(n, X(i * 180) + size * .7, y + size * 1.15); }); ctx.globalAlpha = 1;
  for (const i of [...dots].reverse()) { const d = C.cyl(theta, i), px = dots.length > 1 ? Math.min(x + w - size * .7, Math.max(x + size * .7, X(d))) : X(d), v = py(Math.round(d)); if (i === dots[0]) { ctx.fillStyle = '#fff'; ctx.fillRect(px - size * .09, y, size * .18, h); }
    ctx.beginPath(); ctx.arc(px, v, size * (dots.length > 1 ? .62 : .45), 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); if (dots.length > 1) { ctx.fillStyle = tok.studio.petrol; ctx.font = `800 ${size * .82}px ${family}`; ctx.textAlign = 'center'; ctx.fillText(i + 1, px, v + size * .08); ctx.textAlign = 'left'; } else { ctx.lineWidth = size * .14; ctx.strokeStyle = tok.studio.petrol; ctx.stroke(); } }
  ctx.restore();
}
export function drawMark(ctx, x, y, r, col, cut) { // channel mark: a disc with one quarter cut away, cut faces red
  ctx.save(); ctx.translate(x, y); ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r, 0, Math.PI * 1.5); ctx.closePath(); ctx.fill(); ctx.fillStyle = cut; const t = r * .2; ctx.fillRect(0, -r, t, r); ctx.fillRect(0, -t, r, t); ctx.restore();
}
export function vignette(ctx, w, h, a = .34) { const g = ctx.createRadialGradient(w * .5, h * .46, Math.min(w, h) * .32, w * .5, h * .5, Math.hypot(w, h) * .56); g.addColorStop(0, 'rgba(14,30,38,0)'); g.addColorStop(1, `rgba(14,30,38,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, w, h); }

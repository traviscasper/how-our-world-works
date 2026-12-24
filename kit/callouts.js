// Leader-line callouts on a 2D canvas laid over the 3D view. Same painter in the web page and in rendered film.
import { Vector3 } from 'three';
const v = new Vector3();
export function drawCallouts(ctx, w, h, camera, labels, { size = 16, ink = '#0E1E26', paper = '#fff', family = 'Overpass', top = 0, bottom = 0, left = 0, right = 0 } = {}) {
  const items = labels.filter(l => l.alpha > .01 && l.pos).map(l => { v.copy(l.pos).project(camera); return { ...l, ax: (v.x * .5 + .5) * w, ay: (-v.y * .5 + .5) * h }; }).filter(l => l.ax > -40 && l.ax < w + 40);
  const pad = size * .55, bh = size * 1.75, gap = size * .5;
  ctx.font = `600 ${size}px ${family}`; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  for (const side of ['l', 'r']) {
    const S = items.filter(i => (i.side || (i.ax < w / 2 ? 'l' : 'r')) === side).sort((a, b) => a.ay - b.ay);
    let y = -1e9; for (const s of S) { s.y = Math.max(s.ay + (s.dy || 0) * size, y + bh + gap, top + bh); y = s.y; }
    let lim = h - bottom - bh; for (const s of [...S].reverse()) { s.y = Math.min(s.y, lim); lim = s.y - bh - gap; }
    for (const s of S) {
      ctx.globalAlpha = s.alpha; const tw = ctx.measureText(s.text).width, bw = tw + pad * 2, off = s.reach ? s.reach * size : null;
      let x = side === 'l' ? (off ? s.ax - off - bw : left + size) : (off ? s.ax + off : w - right - size - bw); x = Math.max(left + size * .5, Math.min(w - right - bw - size * .5, x));
      const ex = side === 'l' ? x + bw : x, kx = side === 'l' ? ex + size * .9 : ex - size * .9, g = s.grow ?? 1;
      const line = () => { ctx.beginPath(); ctx.moveTo(s.ax, s.ay); ctx.lineTo(s.ax + (kx - s.ax) * g, s.ay + (s.y - s.ay) * g); if (g >= 1) ctx.lineTo(ex, s.y); ctx.stroke(); };
      ctx.strokeStyle = paper; ctx.lineWidth = size * .28; line(); ctx.strokeStyle = ink; ctx.lineWidth = size * .11; line();
      ctx.beginPath(); ctx.arc(s.ax, s.ay, size * .26, 0, 7); ctx.fillStyle = ink; ctx.fill(); ctx.lineWidth = size * .13; ctx.strokeStyle = paper; ctx.stroke();
      ctx.fillStyle = s.fill || paper; ctx.beginPath(); ctx.roundRect(x, s.y - bh / 2, bw, bh, size * .22); ctx.fill();
      ctx.fillStyle = s.color || ink; ctx.fillText(s.text, x + pad, s.y + size * .09);
    }
  }
  ctx.globalAlpha = 1;
}

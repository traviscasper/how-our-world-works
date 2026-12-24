// A stand-in for <video> that needs no video player: pictures drawn on a canvas, sound through Web Audio.
// Used by the self-contained chapter files, because some in-app previews refuse to play embedded video.
export class Film extends EventTarget {
  constructor(canvas) { super(); this.c = canvas; this.x = canvas.getContext('2d'); this.fps = 10; this.reset(); }
  reset() { this.stopSound?.(); this.frames = null; this.buf = null; this.pos = 0; this.playing = false; this.ended = false; this.drawn = -1; this.ims = new Map(); this.duration = 0; }
  fire(n) { this.dispatchEvent(new Event(n)); }
  get paused() { return !this.playing; } get seeking() { return false; } get readyState() { return this.frames ? 4 : 0; }
  // slug of the lesson to show
  open(slug) { this.reset(); const t = self.HOWW.text('film/' + slug); if (!t) return; this.frames = t.split(','); this.duration = this.frames.length / this.fps; this.slug = slug; this.show(Math.min(this.frames.length - 1, 17)); clearInterval(this.tick); this.tick = setInterval(() => this.playing && this.fire('timeupdate'), 200); const go = () => { this.raf = requestAnimationFrame(go); if (this.playing) this.step(); }; cancelAnimationFrame(this.raf); go(); }
  close() { this.pause(); this.reset(); cancelAnimationFrame(this.raf); clearInterval(this.tick); }
  get currentTime() { return this.playing ? Math.min(this.duration, this.from + this.clock() - this.at) : this.pos; }
  set currentTime(t) { this.pos = Math.max(0, Math.min(this.duration - .05, t)); this.ended = false; if (this.playing) this.startSound(); this.show(Math.floor(this.pos * this.fps)); this.fire('seeked'); this.fire('timeupdate'); }
  clock() { return this.src && this.ac.state === 'running' ? this.ac.currentTime : performance.now() / 1000; }
  async play() {
    if (this.playing || !this.frames) return; if (this.ended) this.pos = 0; this.ended = false; this.playing = true; this.from = this.pos; this.at = performance.now() / 1000; this.fire('play');
    try { // must begin inside the tap, or phones keep the sound off
      this.ac = this.ac || new (self.AudioContext || self.webkitAudioContext)(); const s = this.slug, up = this.ac.resume();
      if (!this.buf) { const b = atob(self.HOWW.text('sound/' + s)), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); const buf = await new Promise((y, n) => this.ac.decodeAudioData(a.buffer, y, n)); if (s !== this.slug) return; this.buf = buf; }
      await up; if (this.playing) this.startSound(this.currentTime);
    } catch (e) { console.warn('no sound', e); }
  }
  startSound(t = this.pos) { this.stopSound(); this.from = t; if (this.buf && this.ac.state === 'running') { const n = this.src = this.ac.createBufferSource(); n.buffer = this.buf; n.connect(this.ac.destination); n.start(0, Math.min(t, this.buf.duration)); } this.at = this.clock(); }
  stopSound() { if (this.src) { try { this.src.stop(); } catch (e) { } this.src = null; } }
  pause() { if (!this.playing) return; this.pos = this.currentTime; this.playing = false; this.stopSound(); this.fire('pause'); }
  step() { const t = this.currentTime; this.show(Math.floor(t * this.fps)); if (t >= this.duration - .04) { this.pos = this.duration; this.playing = false; this.ended = true; this.stopSound(); this.fire('pause'); this.fire('ended'); } }
  get(i) { let m = this.ims.get(i); if (!m) { m = new Image(); m.src = 'data:image/webp;base64,' + this.frames[i]; this.ims.set(i, m); } return m; }
  show(i) { const n = this.frames.length; i = Math.min(n - 1, i); for (let k = i; k < Math.min(n, i + 10); k++) this.get(k); for (const k of this.ims.keys()) if (k < i - 3 || k > i + 14) this.ims.delete(k); if (i === this.drawn) return; const m = this.get(i), put = () => { if (this.c.width !== m.naturalWidth) { this.c.width = m.naturalWidth; this.c.height = m.naturalHeight; } this.x.drawImage(m, 0, 0); this.drawn = i; }; if (m.complete && m.naturalWidth) put(); else if (!this.playing) m.onload = put; }
}

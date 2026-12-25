import { Scene, PerspectiveCamera, WebGLRenderer, PMREMGenerator, Group, Color, Vector3, Quaternion, Matrix4, InstancedMesh, IcosahedronGeometry, MeshBasicMaterial, DirectionalLight, NeutralToneMapping, OrbitControls, GLTFLoader, RoomEnvironment } from "./lib/three-kit.js";
const bytes = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
const f32 = (s) => new Float32Array(bytes(s).buffer), i16 = (s) => new Int16Array(bytes(s).buffer), u16 = (s) => new Uint16Array(bytes(s).buffer);
const isTrack = (v) => typeof v === "string", lerp = (a, b, u) => a + (b - a) * u;
async function get(url, add) {
  var _a;
  const own = (_a = self.HOWW) == null ? void 0 : _a.text(url);
  if (own) {
    add(1e9);
    return own;
  }
  const r = await fetch(url);
  if (!r.ok) throw new Error(`${r.status} ${url}`);
  if (!r.body) {
    const b = await r.arrayBuffer();
    add(b.byteLength);
    return b;
  }
  const rd = r.body.getReader(), parts = [];
  let n = 0;
  for (; ; ) {
    const { done, value } = await rd.read();
    if (done) break;
    parts.push(value);
    n += value.length;
    add(value.length);
  }
  const out = new Uint8Array(n);
  let o = 0;
  for (const p of parts) {
    out.set(p, o);
    o += p.length;
  }
  return out.buffer;
}
export class Viewer {
  constructor(canvas) {
    if (!self.WebGL2RenderingContext) throw new Error("needs WebGL 2");
    this.canvas = canvas;
    this.gl = new WebGLRenderer({ canvas, antialias: true });
    this.gl.toneMapping = NeutralToneMapping;
    this.gl.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    this.scene = new Scene();
    const pm = new PMREMGenerator(this.gl);
    this.scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
    this.scene.environmentIntensity = 0.62;
    pm.dispose();
    this.key = new DirectionalLight("#fff1dc", 2.5);
    this.fill = new DirectionalLight("#dcecff", 0.7);
    this.scene.add(this.key, this.key.target, this.fill, this.fill.target);
    this.cam = new PerspectiveCamera(30, 1, 0.02, 600);
    this.ctl = new OrbitControls(this.cam, canvas);
    this.ctl.enableDamping = true;
    this.ctl.dampingFactor = 0.09;
    this.T = new Vector3();
    this.D = 10;
    this.free = false;
    this.ctl.addEventListener("start", () => {
      var _a;
      this.free = true;
      (_a = this.onTouch) == null ? void 0 : _a.call(this);
    });
    this.v = [new Vector3(), new Vector3(), new Vector3()];
    this.q = [new Quaternion(), new Quaternion()];
    this.m = new Matrix4();
    this.col = new Color();
    this.t = 0;
  }
  async load(slug, sizes, onProgress) {
    let got = 0;
    const all = sizes, add = (n) => onProgress(Math.min(1, (got += n) / all));
    const read = async (url, f) => {
      const raw = await get(url, f), S2 = JSON.parse(typeof raw === "string" ? raw : new TextDecoder().decode(raw)), glb2 = bytes(S2.glb).buffer;
      delete S2.glb;
      return [S2, glb2];
    };
    const [S, glb] = await read(`scene/${slug}.json`, add), loader = new GLTFLoader(), gltf = await loader.parseAsync(glb, "");
    const holder = new Group();
    holder.scale.setScalar(10);
    holder.add(gltf.scene);
    this.world = new Group();
    this.world.add(holder);
    this.scene.add(this.world);
    this.root = gltf.scene.getObjectByName("root");
    const nodes = {};
    [...this.root.children].forEach((o) => nodes[o.name] = o);
    this.root.rotation.set(0, 0, 0);
    if (S.car) {
      const g = await loader.parseAsync((await read("scene/generic-hatchback.json", () => {
      }))[1], "");
      [...g.scene.getObjectByName("root").children].forEach((o) => {
        nodes["car:" + o.name] = o;
        this.world.add(o);
      });
    }
    this.S = S;
    this.parts = [];
    for (const [k, p] of Object.entries(S.parts)) {
      const o = k === "root" ? this.root : nodes[k];
      if (!o) continue;
      const tr = { o, root: k === "root", vis: p.v || [1] };
      if (p.p) tr.p = isTrack(p.p) ? f32(p.p.slice(1)) : p.p;
      if (p.q) tr.q = isTrack(p.q) ? i16(p.q.slice(1)) : p.q;
      if (p.s) tr.s = isTrack(p.s) ? f32(p.s.slice(1)) : p.s;
      tr.mp = isTrack(p.p);
      tr.mq = isTrack(p.q);
      tr.ms = isTrack(p.s);
      this.parts.push(tr);
      const X = S.surf[k];
      o.traverse((m) => {
        if (!m.isMesh) return;
        const s = X == null ? void 0 : X[m.material.name];
        if (s) {
          m.material = m.material.clone();
          m.material.name = "own";
          m.material.transparent = true;
          (tr.surf || (tr.surf = [])).push([m.material, isTrack(s) ? bytes(s.slice(1)) : s, isTrack(s)]);
        }
        if (m.material.transparent) {
          m.material.depthWrite = !!s;
          m.renderOrder = 4;
        }
      });
    }
    for (const k in nodes) if (!S.parts[k]) nodes[k].visible = false;
    this.camTrack = f32(S.cam);
    this.bg = isTrack(S.bg) ? bytes(S.bg.slice(1)) : S.bg;
    this.scene.background = new Color();
    if (S.dots) {
      const d = S.dots;
      this.dots = { ...d, pos: u16(d.pos), size: bytes(d.size), col: bytes(d.col), pal: d.pal.map((c) => new Color().setRGB(...c, "srgb")) };
      const g = this.dotMesh = new InstancedMesh(new IcosahedronGeometry(1, 1), new MeshBasicMaterial(), d.n);
      g.frustumCulled = false;
      g.setColorAt(0, this.col);
      this.world.add(g);
    }
    this.free = false;
    this.at(this.t);
    this.start();
  }
  // put every part, dot and colour where it is t seconds into the lesson
  at(t) {
    var _a;
    if (!this.S) return;
    this.t = t;
    const { n, fps } = this.S, x = Math.max(0, Math.min(n - 1.001, t * fps)), i = Math.floor(x), u = x - i, [a, b, c] = this.v, [qa, qb] = this.q;
    const shown = (v, k) => {
      let on = v[0];
      for (let j = 1; j < v.length; j++) if (k >= v[j]) on = !on;
      return !!on;
    };
    for (const p of this.parts) {
      const o = p.o, on = p.vis.length === 1 ? !!p.vis[0] : shown(p.vis, i);
      if (!p.root) o.visible = on;
      if (!on && !p.root) continue;
      const w = p.vis.length > 1 && !shown(p.vis, i + 1) ? 0 : u;
      if (p.p) {
        if (p.mp) o.position.lerpVectors(a.fromArray(p.p, i * 3), b.fromArray(p.p, i * 3 + 3), w);
        else o.position.fromArray(p.p);
        if (p.root) o.position.multiplyScalar(0.1);
      }
      if (p.q) {
        if (p.mq) o.quaternion.slerpQuaternions(qa.fromArray(p.q, i * 4).normalize(), qb.fromArray(p.q, i * 4 + 4).normalize(), w);
        else o.quaternion.fromArray(p.q);
      }
      if (p.s && !p.root) {
        if (p.ms) o.scale.lerpVectors(a.fromArray(p.s, i * 3), b.fromArray(p.s, i * 3 + 3), w);
        else o.scale.fromArray(p.s);
      }
      for (const [m, s, track] of p.surf || []) {
        const g = (j) => track ? s[i * 7 + j] / 255 * (j > 3 ? 4 : 1) : s[j];
        m.color.setRGB(g(0), g(1), g(2));
        m.opacity = g(3);
        m.depthWrite = m.opacity > 0.9;
        m.emissive.setRGB(g(4), g(5), g(6));
        m.emissiveIntensity = 1;
      }
    }
    if (this.dots) this.placeDots(x);
    const B = this.bg;
    if (B.length > 3) this.scene.background.setRGB(B[i * 3] / 255, B[i * 3 + 1] / 255, B[i * 3 + 2] / 255);
    else this.scene.background.setRGB(...B);
    const C = this.camTrack, r = 8;
    c.fromArray(C, i * r).lerp(b.fromArray(C, i * r + r), u);
    qa.fromArray(C, i * r + 3).slerp(qb.fromArray(C, i * r + r + 3), u);
    const d = this.S.camd ? lerp(this.S.camd[i], (_a = this.S.camd[i + 1]) != null ? _a : this.S.camd[i], u) : Math.max(3, c.length()), look = a.set(0, 0, -1).applyQuaternion(qa).multiplyScalar(d).add(c);
    if (!this.free) {
      this.cam.position.copy(c);
      this.cam.quaternion.copy(qa);
      this.ctl.target.copy(look);
    } else {
      const k = d / this.D, off = b.copy(this.cam.position).sub(this.ctl.target).multiplyScalar(k), pan = this.ctl.target.clone().sub(this.T).multiplyScalar(k);
      this.ctl.target.copy(look).add(pan);
      this.cam.position.copy(this.ctl.target).add(off);
    }
    this.T.copy(look);
    this.D = d;
    this.ctl.minDistance = d * 0.12;
    this.ctl.maxDistance = d * 4;
    this.cam.near = d * 0.01;
    this.cam.far = Math.max(200, d * 14);
  }
  placeDots(x) {
    const d = this.dots, N = d.n, F = d.size.length / N, y = Math.min(F - 1.001, x / d.step), i = Math.max(0, Math.floor(y)), u = y - i, jump = 0.1 * Math.max(...d.span), P = d.pos, g = (f, j, k) => d.lo[k] + P[(f * N + j) * 3 + k] / 65535 * d.span[k];
    for (let j = 0; j < N; j++) {
      const sa = d.size[i * N + j], sb = d.size[(i + 1) * N + j];
      let w = u, ax = g(i, j, 0), ay = g(i, j, 1), az = g(i, j, 2), bx = g(i + 1, j, 0), by = g(i + 1, j, 1), bz = g(i + 1, j, 2);
      if (!sa || !sb || Math.hypot(ax - bx, ay - by, az - bz) > jump) w = u < 0.5 ? 0 : 1;
      const s = lerp(sa, sb, w) / 255 * d.zmax;
      this.m.makeScale(s, s, s).setPosition(lerp(ax, bx, w), lerp(ay, by, w), lerp(az, bz, w));
      this.dotMesh.setMatrixAt(j, this.m);
      this.dotMesh.setColorAt(j, d.pal[d.col[(w < 0.5 ? i : i + 1) * N + j]]);
    }
    this.dotMesh.instanceMatrix.needsUpdate = this.dotMesh.instanceColor.needsUpdate = true;
  }
  size() {
    const w = this.canvas.clientWidth, h = this.canvas.clientHeight;
    if (w < 20 || h < 20) return false;
    if (w !== this.w || h !== this.h) {
      this.w = w;
      this.h = h;
      this.gl.setSize(w, h, false);
      const A = w / h;
      this.cam.aspect = A;
      this.cam.fov = 2 * Math.atan(0.1507 * 1.04 / Math.min(A, 1.15)) * 57.2958;
    }
    this.cam.updateProjectionMatrix();
    return true;
  }
  draw() {
    if (!this.S || !this.size()) return;
    if (this.free) this.ctl.update();
    this.key.target.position.copy(this.ctl.target);
    const f = this.v[0].copy(this.cam.position).sub(this.ctl.target).normalize();
    this.key.position.copy(this.ctl.target).add(this.v[1].set(f.x * 0.7 - f.z * 0.7, 1.15, f.z * 0.7 + f.x * 0.7).multiplyScalar(this.D));
    this.fill.target.position.copy(this.ctl.target);
    this.fill.position.copy(this.ctl.target).addScaledVector(f, this.D);
    this.gl.render(this.scene, this.cam);
  }
  start() {
    cancelAnimationFrame(this.raf);
    const go = () => {
      var _a;
      this.raf = requestAnimationFrame(go);
      const t = (_a = this.clock) == null ? void 0 : _a.call(this);
      if (t !== void 0 && Math.abs(t - this.t) > 1e-3) this.at(t);
      this.draw();
    };
    go();
  }
  reset() {
    this.free = false;
    this.at(this.t);
  }
  clear() {
    cancelAnimationFrame(this.raf);
    this.S = null;
    this.dots = null;
    if (this.world) {
      this.world.traverse((m) => {
        var _a;
        (_a = m.geometry) == null ? void 0 : _a.dispose();
        if (m.material) m.material.dispose();
      });
      this.scene.remove(this.world);
      this.world = null;
    }
  }
}

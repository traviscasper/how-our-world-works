"""python3 site/build_scene.py [slug ...] : phone-size model and motion for the website's 3D view.
scene/<slug>.json: the model (GLB as base64: no texture coordinates, 1-byte normals, colours as in the video), part motion at 10 poses a second, flow dots at 5, camera path. Typed arrays are base64."""
import sys, os, json, struct, base64, numpy as np
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); W, O = f'{R}/site/work', f'{R}/site/public'; G = lambda s: base64.b64encode(open(f'{W}/{s}.glb', 'rb').read()).decode(); b64 = lambda a: base64.b64encode(a.tobytes()).decode()
DEF = json.load(open(f'{W}/key-and-pins.mats.json'))
def slim(src, dst, mats):
    d = open(src, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; J = json.loads(d[20:20+n]); B = d[28+n:]; T = {5120: 'i1', 5121: 'u1', 5122: '<i2', 5123: '<u2', 5125: '<u4', 5126: '<f4'}; C = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
    def acc(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; t = np.dtype(T[a['componentType']]); c = C[a['type']]; o = v.get('byteOffset', 0)+a.get('byteOffset', 0); st = v.get('byteStride', 0)
        if st and st != t.itemsize*c: return np.stack([np.frombuffer(B, t, c, o+k*st) for k in range(a['count'])])
        return np.frombuffer(B, t, a['count']*c, o).reshape(-1, c)
    out, V, A, seen = bytearray(), [], [], {}
    def put(i, kind):
        if (i, kind) in seen: return seen[i, kind]
        x = acc(i); g = dict(count=len(x)); tgt = 34962
        if kind == 'n': y = np.zeros((len(x), 4), 'i1'); y[:, :3] = np.clip(np.round(x*127), -127, 127); g.update(componentType=5120, type='VEC3', normalized=True); st = 4
        elif kind == 'p': y = x.astype('<f4'); g.update(componentType=5126, type='VEC3', min=x.min(0).tolist(), max=x.max(0).tolist()); st = 12
        else: big = x.max() > 65535; y = x.astype('<u4' if big else '<u2'); g.update(componentType=5125 if big else 5123, type='SCALAR'); tgt = 34963; st = 0
        while len(out) % 4: out.append(0)
        v = dict(buffer=0, byteOffset=len(out), byteLength=y.nbytes, target=tgt); v.update({'byteStride': st} if st else {}); out.extend(y.tobytes()); V.append(v); g['bufferView'] = len(V)-1; A.append(g); seen[i, kind] = len(A)-1; return len(A)-1
    for m in J['meshes']:
        m.pop('extras', None)
        for p in m['primitives']: a = p['attributes']; p['attributes'] = {'POSITION': put(a['POSITION'], 'p'), 'NORMAL': put(a['NORMAL'], 'n')}; p['indices'] = put(p['indices'], 'i'); p.pop('extensions', None)
    for m in J['materials']:
        q = m.get('pbrMetallicRoughness', {}); q = {k: q[k] for k in ('baseColorFactor', 'metallicFactor', 'roughnessFactor') if k in q}; s = mats.get(m['name'])
        if s: q = dict(baseColorFactor=[*s[:3], s[5]], roughnessFactor=s[3], metallicFactor=s[4]); 
        if q.get('baseColorFactor', [0, 0, 0, 1])[3] < .99: m['alphaMode'] = 'BLEND'
        nm = m['name']; em = m.get('emissiveFactor'); keep = dict(name=nm, pbrMetallicRoughness=q); al = m.get('alphaMode'); keep.update({'alphaMode': al} if al else {}); keep.update({'emissiveFactor': em} if em else {}); m.clear(); m.update(keep)
    for k in ('animations', 'textures', 'images', 'samplers', 'cameras', 'extensions', 'skins'): J.pop(k, None)
    J.update(accessors=A, bufferViews=V, buffers=[dict(byteLength=len(out))], extensionsUsed=['KHR_mesh_quantization'], extensionsRequired=['KHR_mesh_quantization'])
    for nd in J['nodes']: nd.pop('extras', None); nd.pop('camera', None); nd.pop('extensions', None)
    while len(out) % 4: out.append(0)
    j = json.dumps(J, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); open(dst, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(j)+len(out))+struct.pack('<II', len(j), 0x4E4F534A)+j+struct.pack('<II', len(out), 0x004E4942)+out)
def pack(e):
    s = e[4:]; D = json.load(open(f'{R}/build/{e}/short_bake.json')); F = D['data']; n = len(F); mp = f'{W}/{s}.mats.json'; mats = json.load(open(mp)) if os.path.exists(mp) else {k: v for k, v in DEF.items() if k in ('cut_face',)}
    slim(f'{R}/assets/models/{s}.glb', f'{W}/{s}.glb', mats); out = dict(fps=10, n=n, parts={}); names = sorted({k for f in F for k in f['o']}); out['car'] = any(k.startswith('car:') for k in names)
    for k in names:
        X = np.array([f['o'].get(k, [0]*3+[0, 0, 0, 1, 1, 1, 0]) for f in F], float); g = {}; vis = X[:, 10] > 0
        if not vis.any(): out['parts'][k] = {'v': [0]}; continue
        for key, a, b in (('p', 0, 3), ('q', 3, 7), ('s', 7, 10)):
            c = X[:, a:b]; r = c[vis]
            if np.ptp(r, 0).max() < 1e-4: g[key] = [round(v, 5) for v in r[0].tolist()]
            else: g[key] = '@'+b64(np.round(c*32767).astype('<i2') if key == 'q' else c.astype('<f4'))
        if not vis.all(): sw = np.flatnonzero(np.diff(vis.astype(int)))+1; g['v'] = [int(vis[0]), *sw.tolist()]   # first state, then the poses where it flips
        out['parts'][k] = g
    cam = np.array([f['cam'] for f in F], '<f4'); cd = f'{W}/{s}.camd.json'; out['cam'] = b64(cam); out['camd'] = json.load(open(cd))[:n] if os.path.exists(cd) else None
    bg = np.array([f.get('bg') or [.42327, .47353, .46208] for f in F]); out['bg'] = [round(v, 4) for v in bg[0]] if np.ptp(bg, 0).max() < 2e-3 else '@'+b64((np.clip(bg, 0, 1)*255).round().astype('u1'))
    # own colours
    surf = {}
    for k in {(p, m) for f in F for p, q in (f.get('m') or {}).items() for m in q}:
        last = None; X = []
        for f in F: last = (f.get('m') or {}).get(k[0], {}).get(k[1], last); X.append(last)
        first = next(x for x in X if x); X = np.clip(np.array([x or first for x in X], float), 0, 4)/[1, 1, 1, 1, 4, 4, 4]; Y = (np.clip(X, 0, 1)*255).round().astype('u1'); surf.setdefault(k[0], {})[k[1]] = [round(v, 3) for v in (X[0]*[1, 1, 1, 1, 4, 4, 4]).tolist()] if np.ptp(Y.astype(int), 0).max() <= 1 else '@'+b64(Y)
    out['surf'] = surf
    # flow dots: a fixed set of dots, thinned evenly and drawn slightly larger to make up for it
    ids = {}
    for f in F:
        for d in f.get('p') or []: ids[d[0]] = ids.get(d[0], 0)+1
    cap = {'autonomous-vehicle': 1100, 'noise-canceling-headphones': 700, 'ballpoint-pen': 700, 'smoke-alarm': 480, 'wind-turbine': 480, 'sailboat': 420}.get(s, 340)
    if ids:
        key = sorted(ids); peak = max(len(f.get('p') or []) for f in F); live = len(key); st = 8 if s in ('wind-turbine',) else 9 if s == 'sailboat' else 1
        if live > cap*1.0: r = cap/live; key = [k for k in key if ((k//st)*0.6180339887) % 1 < r] if st > 1 else [k for k in key if (k*0.6180339887) % 1 < r]
        ix = {k: i for i, k in enumerate(key)}; fr = list(range(0, n, 2)); P = np.zeros((len(fr), len(key), 3)); Z = np.zeros((len(fr), len(key))); C = np.zeros((len(fr), len(key), 3))
        for a, i in enumerate(fr):
            for d in F[i].get('p') or []:
                j = ix.get(d[0])
                if j is not None: P[a, j] = d[1:4]; Z[a, j] = d[4]; C[a, j] = d[5:8]
        on = Z > 0; lo = P[on].min(0); hi = P[on].max(0); sp = np.maximum(hi-lo, 1e-3); zm = Z.max(); c8 = (np.clip(C, 0, 1)**(1/2.2)*31).round().astype(int); code = c8[..., 0]*1024+c8[..., 1]*32+c8[..., 2]; pal, inv = np.unique(code, return_inverse=True)
        if len(pal) > 255: q = (c8//4)*4; code = q[..., 0]*1024+q[..., 1]*32+q[..., 2]; pal, inv = np.unique(code, return_inverse=True)
        assert len(pal) < 256, (s, len(pal)); g = min(1.45, (live/len(key))**.33)
        out['dots'] = dict(n=len(key), step=2, lo=lo.tolist(), span=sp.tolist(), zmax=float(zm*g), pos=b64((np.clip((P-lo)/sp, 0, 1)*65535).round().astype('<u2')), size=b64((Z/zm*255).round().astype('u1')), col=b64(inv.reshape(code.shape).astype('u1')), pal=[[round(((v >> h) & 31)/31, 3) for h in (10, 5, 0)] for v in pal.tolist()])
    out['glb'] = G(s); json.dump(out, open(f'{O}/scene/{s}.json', 'w'), separators=(',', ':')); print(s, os.path.getsize(f'{W}/{s}.glb')//1024, 'KB model', os.path.getsize(f'{O}/scene/{s}.json')//1024, 'KB motion', (out.get('dots') or {}).get('n'), 'dots', flush=True)
if __name__ == '__main__':
    slim(f'{R}/assets/models/generic-hatchback.glb', f'{W}/generic-hatchback.glb', {k: v for k, v in DEF.items() if k == 'cut_face'}); json.dump(dict(glb=G('generic-hatchback')), open(f'{O}/scene/generic-hatchback.json', 'w'))
    for e in sorted(os.listdir(f'{R}/episodes')):
        if e[:3].isdigit() and (len(sys.argv) < 2 or e[4:] in sys.argv[1:]): pack(e)

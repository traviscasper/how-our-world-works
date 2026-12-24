"""Generic two-stage launcher (not a real vehicle) and the Earth. Rocket 450 units tall; Earth radius 3000 units, so the rocket is enormously oversized."""
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import numpy as np; from PIL import Image, ImageDraw, ImageFilter
reset(); r = 24
def shell(n, pts, mat): o = lathe(n, pts, mat, 96); section(o, x=(0, 900)); return o
def tank(n, z0, z1, mat, R=22.6, face='cut_face'):
    d = 9; o = lathe(n, [(0, z0-d), (R*.5, z0-d*.86), (R*.86, z0-d*.5), (R, z0), (R, z1), (R*.86, z1+d*.5), (R*.5, z1+d*.86), (0, z1+d)], mat, 64); boolean(o, box('c', (-.6, 900), (-900, 900), (-900, 900), mat)); o.name = n; return o
def hull(name, z0, z1, domes, bands, mat='white'):
    """Skin, tank domes and paint bands, each sectioned on its own so every piece stays watertight."""
    ps = [lathe('p', [(r, z0), (r, z1), (r-1.8, z1), (r-1.8, z0), (r, z0)], mat, 96)]+[lathe('p', [(0, z), (r*.5, z+u*1.4), (r*.86, z+u*5), (r-1.7, z+u*9), (r-1.7, z+u*9+2.4), (r*.84, z+u*5+2.4), (r*.5, z+u*1.4+2.4), (0, z+2.4)], mat, 96) for z, u in domes]+[lathe('p', [(r+.5, z), (r+.5, z+w), (r-.3, z+w), (r-.3, z), (r+.5, z)], m, 96) for z, w, m in bands]; F, Cc = [], []
    for i, q in enumerate(ps): q.name = f'{name}{i}'; section(q, x=(0, 900)); F.append(bpy.data.objects[f'{name}{i}_full']); Cc.append(bpy.data.objects[f'{name}{i}_cut'])
    join(name+'_full', F); join(name+'_cut', Cc)
hull('stage1', 14, 262, [(17, 1), (143, 0.01), (252, -1)], [(14, 9, 'painted'), (136, 8, 'painted'), (254, 8, 'painted')])
fins = [prism('f', [(r-1, 8), (r+20, -4), (r+20, 12), (r-1, 48)], -1.4, 1.4, 'painted') for _ in range(4)]
for i, f in enumerate(fins): f.data.transform(Matrix.Rotation(math.pi/2*i+math.pi/4, 4, 'Z'))
join('fins', fins)
def moved(o, c): o.data.transform(Matrix.Translation((*c, 0))); return o
def bells(R, h, z, cs):
    o = [];
    for c in cs: n = lathe('n', [(R*.34, z), (R*.42, z-h*.18), (R*.72, z-h*.5), (R, z-h), (R*.94, z-h), (R*.66, z-h*.5), (R*.34, z-h*.18), (R*.24, z)], 'forged', 40); moved(n, c); m = cyl('m', R*.4, z-1, z+8, 'dark_steel', c=c, bevel=1); o += [n, m]
    return o
join('engines1', bells(7, 18, 8, [(0, 0)]+[(15*math.cos(math.pi*i/3), 15*math.sin(math.pi*i/3)) for i in range(6)])+[cyl('pl', r-1, 11, 14.5, 'dark_steel', n=64)])
tank('fuel1', 36, 128, 'gold'); tank('lox1', 162, 238, 'separator')
hull('stage2', 264, 372, [(296, 1), (335, 0.01), (370.5, -1)], [(364, 8, 'accent')])
tank('fuel2', 311, 323, 'gold'); tank('lox2', 349, 358, 'separator'); join('engine2', bells(13, 26, 288, [(0, 0)]))
fa = lathe('fair', [(r, 373), (r+3, 382), (r+3, 420), (r-1, 440), (r-9, 458), (6, 470), (.6, 472), (.6, 469.5), (5, 467.5), (r-10.4, 456), (r-3, 439), (r+1.4, 420), (r+1.4, 382), (r-1.6, 373), (r, 373)], 'white', 96); hb = copy(fa, 'fairing_b'); boolean(hb, box('c', (-90, 90), (-90, 0), (300, 600), 'cut_face')); hb.name = 'fairing_b'; boolean(fa, box('c', (-90, 90), (0, 90), (300, 600), 'cut_face')); fa.name = 'fairing_a'
join('satellite', [box('s', (-11, 11), (-11, 11), (380, 412), 'gold', 1.5), cyl('ad', 9, 372, 381, 'dark_steel'), lathe('dish', [(0, 414), (5, 416), (9, 421), (9.6, 421), (5, 414.6), (0, 412)], 'white', 40)])
for s, n in ((1, 'wing_a'), (-1, 'wing_b')): o = join(n, [box('w', (-9, 9), sorted((s*(3+26*i), s*(27+26*i))), (-.7, .7), 'magnet_s', .3) for i in range(2)]+[box('sp', (-1, 1), sorted((0, s*54)), (-1.2, -.6), 'steel')]); o.location = (0, s*12, 396)
fl = lambda n, R, L, m: lathe(n, [(0, 0), (R*.8, -1), (R*1.15, -L*.12), (R*1.05, -L*.35), (R*.6, -L*.7), (0, -L)], m, 48)
fl('flame1', 21, 130, 'lamp').location = (0, 0, -9); fl('flame1_core', 13, 76, 'lamp').location = (0, 0, -9); fl('flame2', 13, 84, 'lamp').location = (0, 0, 262); fl('flame2_core', 7.5, 44, 'lamp').location = (0, 0, 262)
join('pad', [box('p', (-130, 130), (-130, 130), (-44, -26), 'concrete', 3), box('t', (-26, 26), (-34, 34), (-27, -25.4), 'dark_steel')]+[box('l', (x-4, x+4), (y-4, y+4), (-26, 6), 'painted', 1) for x in (-30, 30) for y in (-30, 30)]+[box('c', (-70+dx, -67+dx), (60+dy, 63+dy), (-26, 400), 'painted') for dx in (0, 27) for dy in (0, 27)]+[box('g', (-70, -40), (60, 90), (z, z+3), 'painted') for z in range(20, 401, 38)]+[box('arm', (-56, -52), (26, 62), (z, z+6), 'painted') for z in (180, 330)])
# Earth: smooth ocean ball plus a land shell clipped along the coastline (Natural Earth 1:110m, public domain)
E = 3000; J = json.load(open(R0+'/assets/data/land-110m.json')); sc, tr = J['transform']['scale'], J['transform']['translate']; A = [np.cumsum(np.array(a), 0)*sc+tr for a in J['arcs']]; W, Hh = 1440, 720; im = Image.new('L', (W, Hh), 0); dr = ImageDraw.Draw(im)
for g in J['objects']['land']['geometries']:
    for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]):
        for k, ring in enumerate(poly): p = np.vstack([A[i] if i >= 0 else A[~i][::-1] for i in ring]); dr.polygon([((x+180)/360*W, (90-y)/180*Hh) for x, y in p], fill=0 if k else 255)
mk = np.asarray(im.filter(ImageFilter.GaussianBlur(1.6)), float)/255; la0, lo0 = math.radians(28.5), math.radians(-80.6); U = np.array([math.cos(la0)*math.cos(lo0), math.cos(la0)*math.sin(lo0), math.sin(la0)]); Ea = np.array([-math.sin(lo0), math.cos(lo0), 0]); No = np.cross(U, Ea); Yd = (No+Ea)/2**.5; Xd = np.cross(Yd, U); B = np.stack([Xd, Yd, U])  # launch site on top, flying north-east
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=1); o = bpy.context.object; me = o.data; v = np.empty(len(me.vertices)*3, 'f'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); v /= np.linalg.norm(v, axis=1)[:, None]; f = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', f); f = f.reshape(-1, 3); bpy.data.objects.remove(o)
def land(q): g = q@B; x = (np.degrees(np.arctan2(g[:, 1], g[:, 0]))+180)/360*W-.5; y = (90-np.degrees(np.arcsin(np.clip(g[:, 2], -1, 1))))/180*Hh-.5; x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int); a, b = x-x0, y-y0; G = lambda i, j: mk[np.clip(j, 0, Hh-1), i % W]; return (G(x0, y0)*(1-a)+G(x0+1, y0)*a)*(1-b)+(G(x0, y0+1)*(1-a)+G(x0+1, y0+1)*a)*b-.5
s = land(v); V = [tuple(p*E*1.0022) for p in v]; F = []; cache = {}
def edge(i, j):
    k = (min(i, j), max(i, j))
    if k not in cache: t = s[i]/(s[i]-s[j]); p = v[i]+(v[j]-v[i])*t; p /= np.linalg.norm(p); cache[k] = len(V); V.append(tuple(p*E*1.0022))
    return cache[k]
for t in f:
    q = [];
    for a in range(3):
        i, j = int(t[a]), int(t[(a+1) % 3])
        if s[i] > 0: q.append(i)
        if (s[i] > 0) != (s[j] > 0): q.append(edge(i, j))
    if len(q) > 2: F.append(q)
use = sorted({i for q in F for i in q}); ix = {k: n for n, k in enumerate(use)}
def raw(n, V, F, mat): m = bpy.data.meshes.new(n); m.from_pydata(V, [], F); m.materials.append(bpy.data.materials[mat]); m.shade_smooth(); o = bpy.data.objects.new(n, m); bpy.context.collection.objects.link(o); return o
raw('land', [V[k] for k in use], [[ix[k] for k in q] for q in F], 'grass'); bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=E); o = bpy.context.object; o.name = o.data.name = 'earth'; o.data.materials.append(bpy.data.materials['accent']); o.data.shade_smooth()
for n in ('land', 'earth'): bpy.data.objects[n].location = (0, 0, 300-3300)
export(os.path.join(R0, 'assets/models/rocket-to-orbit.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/rocket-to-orbit.glb'))//1024, 'KB')

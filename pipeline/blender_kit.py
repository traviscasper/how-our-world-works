"""Reusable Blender modelling helpers for every How Our World Works episode.
Units: build in millimetres, export in metres. Museum convention: any face made by a
section cut gets the material 'cut_face', so viewers can always tell cut from real surface."""
import bpy, bmesh, math
from mathutils import Vector, Matrix

MATS = {  # name: (rgb linear, metallic, roughness)
    'cast_aluminium': ((.50, .52, .53), .85, .48), 'machined': ((.72, .73, .74), 1, .24),
    'steel': ((.62, .63, .65), 1, .20), 'forged': ((.30, .31, .33), 1, .38),
    'dark_steel': ((.10, .105, .115), .9, .42), 'cut_face': ((.73, .065, .03), 0, .55),
    'painted': ((.035, .06, .075), .1, .38), 'rubber': ((.018, .018, .02), 0, .8),
    'ceramic': ((.85, .84, .80), 0, .22), 'copper': ((.80, .36, .17), 1, .3),
    'cast_iron': ((.16, .15, .15), .7, .62), 'glass_dark': ((.02, .03, .035), .2, .08), 'concrete': ((.44, .43, .41), 0, .85), 'water': ((.03, .22, .42), 0, .08), 'sand': ((.62, .47, .25), 0, .9), 'gravel': ((.25, .24, .23), 0, .9), 'glass': ((.55, .70, .74), 0, .05), 'white': ((.80, .81, .80), 0, .4), 'gold': ((1, .62, .18), 1, .25), 'graphite': ((.028, .03, .034), .1, .7), 'oxide': ((.12, .09, .16), .1, .65), 'separator': ((.78, .80, .80), 0, .6), 'silicon': ((.16, .19, .24), .5, .3), 'grass': ((.10, .19, .07), 0, .95), 'accent': ((.02, .22, .55), .1, .4), 'lamp': ((.9, .75, .3), 0, .3), 'mud': ((.16, .10, .05), 0, .8), 'magnet_n': ((.60, .025, .23), .3, .35), 'magnet_s': ((.01, .30, .62), .3, .35), 'insulation': ((.55, .52, .44), 0, .6), 'lamination': ((.36, .38, .40), .9, .42), 'cable': ((.80, .20, .02), 0, .5), 'oil': ((.55, .27, .03), 0, .1)}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for n, (c, m, r) in MATS.items():
        mat = bpy.data.materials.new(n); mat.use_nodes = True
        b = mat.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = m; b.inputs['Roughness'].default_value = r; b.inputs['Alpha'].default_value = {'water': .52, 'glass': .28}.get(n, 1)

def obj(name, bm, mat, smooth=35):
    me = bpy.data.meshes.new(name); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    me.materials.append(bpy.data.materials[mat]); o['smooth'] = smooth
    return o

def prism(name, pts, lo, hi, mat, axis='X', bevel=0):
    """Extrude a closed 2D outline along an axis. axis X: pts are (y,z); axis Z: (x,y); axis Y: (x,z)."""
    bm = bmesh.new()
    f = {'X': lambda a, b, t: (t, a, b), 'Z': lambda a, b, t: (a, b, t), 'Y': lambda a, b, t: (a, t, b)}[axis]
    A = [bm.verts.new(f(a, b, lo)) for a, b in pts]; B = [bm.verts.new(f(a, b, hi)) for a, b in pts]; n = len(pts)
    bm.faces.new(A); bm.faces.new(B)
    for i in range(n): bm.faces.new((A[i], A[(i+1) % n], B[(i+1) % n], B[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel:
        es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .5]
        bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=3, profile=.5, affect='EDGES', clamp_overlap=True)
    return obj(name, bm, mat)

def box(name, x, y, z, mat, bevel=0):
    return prism(name, [(y[0], z[0]), (y[1], z[0]), (y[1], z[1]), (y[0], z[1])], x[0], x[1], mat, 'X', bevel)

def circle(r, n=64, c=(0, 0), a0=0, a1=2*math.pi):
    full = abs(a1-a0-2*math.pi) < 1e-6
    return [(c[0]+r*math.cos(a0+(a1-a0)*i/(n if full else n-1)), c[1]+r*math.sin(a0+(a1-a0)*i/(n if full else n-1))) for i in range(n)]

def hull(pts):
    pts = sorted(set((round(a, 5), round(b, 5)) for a, b in pts))
    def half(p):
        h = []
        for q in p:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0]) <= 0: h.pop()
            h.append(q)
        return h[:-1]
    return half(pts)+half(pts[::-1])

def cyl(name, r, lo, hi, mat, axis='Z', c=(0, 0), n=72, bevel=0):
    return prism(name, circle(r, n, c), lo, hi, mat, axis, bevel)

def lathe(name, prof, mat, n=72):
    """Revolve (radius, z) profile about Z. The profile must start and end on r=0 or be closed by the caller."""
    bm = bmesh.new(); rings = []
    for r, z in prof:
        rings.append([bm.verts.new((0, 0, z))] if r < 1e-6 else [bm.verts.new((r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n), z)) for i in range(n)])
    for A, B in zip(rings, rings[1:]):
        for i in range(n):
            j = (i+1) % n
            v = [A[i % len(A)], A[j % len(A)], B[j % len(B)], B[i % len(B)]]
            u = []; [u.append(k) for k in v if k not in u]
            if len(u) > 2: bm.faces.new(u)
    return obj(name, bm, mat)

def sweep(name, path, section, mat, closed=False, up=Vector((1, 0, 0))):
    """Sweep a 2D section (along 'up', across) down a 3D path."""
    bm = bmesh.new(); P = [Vector(p) for p in path]; R = []; n = len(P)
    for i, p in enumerate(P):
        t = (P[(i+1) % n]-P[i-1] if closed else P[min(i+1, n-1)]-P[max(i-1, 0)]).normalized()
        s = t.cross(up); s.normalize(); u = s.cross(t).normalized()
        sec = section(i/(n-1)) if callable(section) else section
        R.append([bm.verts.new(p+u*a+s*b) for a, b in sec])
    m = len(R[0])
    for i in range(n if closed else n-1):
        A, B = R[i], R[(i+1) % n]
        for k in range(m): bm.faces.new((A[k], A[(k+1) % m], B[(k+1) % m], B[k]))
    if not closed: bm.faces.new(R[0]); bm.faces.new(R[-1])
    return obj(name, bm, mat)

def bezier(P, n=24):
    P = [Vector(p) for p in P]
    return [(1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3] for t in [i/(n-1) for i in range(n)]]

def quality(me):
    """(open or non-manifold edges, volume) after welding."""
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    q = sum(not e.is_manifold for e in bm.edges), abs(bm.calc_volume()); bm.free(); return q

def boolean(o, tools, op='DIFFERENCE', keep=False):
    """Boolean with a check: tries the Manifold solver, then Exact, and keeps whichever result is watertight."""
    for t in tools if isinstance(tools, (list, tuple)) else [tools]:
        best = None; v0 = quality(o.data)[1]
        for solver in ('MANIFOLD', 'EXACT'):
            m = o.modifiers.new('b', 'BOOLEAN'); m.object = t; m.operation = op; m.solver = solver; m.material_mode = 'TRANSFER'
            dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear()
            bad, vol = quality(me); wrong = len(me.polygons) == 0 or (op == 'DIFFERENCE' and vol > v0*1.0001) or (op == 'UNION' and vol < v0*.9999)
            score = bad+1e6*wrong
            if best is None or score < best[0]: best = (score, me, solver)
            if score == 0: break
        if best[0] > 0: print(f'  boolean warning {o.name} - {t.name}: {best[0]} open edges ({best[2]})')
        old = o.data; o.data = best[1]; bpy.data.meshes.remove(old)
        if not keep: bpy.data.objects.remove(t)
    return o

def copy(o, name):
    c = o.copy(); c.data = o.data.copy(); c.name = name; bpy.context.collection.objects.link(c); return c

def join(name, objs):
    bm = bmesh.new(); mats = []
    for o in objs:
        me = o.data; me.transform(o.matrix_basis); idx = []
        for m in me.materials:
            if m not in mats: mats.append(m)
            idx.append(mats.index(m))
        for p in me.polygons: p.material_index = idx[p.material_index]
        bm.from_mesh(me)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    [me.materials.append(m) for m in mats]
    r = bpy.data.objects.new(name, me); r['smooth'] = objs[0].get('smooth', 35); bpy.context.collection.objects.link(r)
    [bpy.data.objects.remove(o) for o in objs]; r.name = name; return r

def finish(o):
    """Merge doubles, sharp-by-angle smoothing."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='EAR_CLIP')   # before welding: a ring-shaped cut face is one slit polygon
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.01); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=.005)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], ngon_method='BEAUTY')
    lim = math.radians(o.get('smooth', 35))
    for f in bm.faces: f.smooth = True
    for e in bm.edges: e.smooth = not (len(e.link_faces) != 2 or e.calc_face_angle(9) > lim or e.link_faces[0].material_index != e.link_faces[1].material_index)
    bm.to_mesh(o.data); bm.free()

def export(path, scale=.001):
    root = bpy.data.objects.new('root', None); bpy.context.collection.objects.link(root); root.scale = (scale,)*3
    done = set()
    for o in list(bpy.data.objects):
        if o is root: continue
        if o.type == 'MESH' and o.data.name not in done: finish(o); done.add(o.data.name)
        if o.parent is None: o.parent = root
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', export_yup=True, export_apply=False, export_texcoords=False, export_animations=False)

def spur(name, m, z, x0, x1, mat, c=(0, 0), phase=0, bore=0, holes=0):
    """Spur gear about X at (y,z)=c. phase: angle of a tooth centre, counter-clockwise seen from +X."""
    r = m*z/2; pts = []
    for i in range(z):
        for k, rr in ((-.41, r-1.2*m), (-.27, r-.1*m), (-.19, r+.6*m), (-.12, r+m), (.12, r+m), (.19, r+.6*m), (.27, r-.1*m), (.41, r-1.2*m)):
            a = phase+2*math.pi*(i+k)/z; pts.append((c[0]+rr*math.cos(a), c[1]+rr*math.sin(a)))
    g = prism(name, pts, x0, x1, mat); t = []
    if bore: t.append(cyl('b', bore, x0-5, x1+5, mat, 'X', c=c))
    if holes: t += [cyl('h', r*.17, x0-5, x1+5, mat, 'X', c=(c[0]+r*.58*math.cos(a), c[1]+r*.58*math.sin(a)), n=32) for a in [2*math.pi*i/holes for i in range(holes)]]
    return boolean(g, t) if t else g

def mesh_phase(ca, cb, za, zb, pa):
    """Phase that makes gear b mesh with gear a (phase pa)."""
    psi = math.atan2(cb[1]-ca[1], cb[0]-ca[0]); A, B = 2*math.pi/za, 2*math.pi/zb; f = ((psi-pa)/A) % 1; return psi+math.pi+B*(f-.5)

def section(o, x=(-9e3, 9e3), y=(-9e3, 9e3), z=(-9e3, 9e3), face='cut_face'):
    """Split a casting into <name>_full and <name>_cut. The box is what gets removed; its faces turn red."""
    n = o.name; c = copy(o, n+'_cut'); boolean(c, box('cut', x, y, z, face)); c.name = n+'_cut'; o.name = n+'_full'; return c

def twist_blade(r0, r1, chord0, chord1, a0, a1, thick=.08, n=7, sweep_=0, camber=.06):
    """One blade standing on Z, chord along X at angle a (radians from X, turning about Z)."""
    bm = bmesh.new(); R = []; m = 9
    for i in range(n):
        u = i/(n-1); r = r0+(r1-r0)*u; c = chord0+(chord1-chord0)*u; a = a0+(a1-a0)*u; T = thick*c*(1-.55*u); up, lo = [], []
        for k in range(m):
            s = k/(m-1); x = (s-.5)*c; h = T*2.6*math.sqrt(max(0, s))*(1-s)+T*.04; y = camber*c*4*s*(1-s); up.append((x, y+h)); lo.append((x, y-h))
        R.append([bm.verts.new((x*math.cos(a)-y*math.sin(a)+sweep_*u*u, x*math.sin(a)+y*math.cos(a), r)) for x, y in up+lo[::-1]])
    for A, B in zip(R, R[1:]):
        for k in range(len(A)): bm.faces.new((A[k], A[(k+1) % len(A)], B[(k+1) % len(A)], B[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); return bm

def ring_of(name, bm_fn, count, mat, axis='X', at=0, phase=0, smooth=40):
    """Copy a Z-standing part around an axis and join the ring into one object."""
    src = obj('src', bm_fn(), mat, smooth); out = []
    for i in range(count): c = copy(src, 'c'); c.data.transform(Matrix.Rotation(phase+2*math.pi*i/count, 4, axis)); c.data.transform(Matrix.Translation({'X': (at, 0, 0), 'Y': (0, at, 0), 'Z': (0, 0, at)}[axis])); out.append(c)
    bpy.data.objects.remove(src); return join(name, out)

def turn(name, prof, mat, axis='X', n=96):
    """Lathe a closed (radius, along) profile about X (or Z)."""
    o = lathe(name, prof, mat, n)
    if axis == 'X': o.data.transform(Matrix.Rotation(math.pi/2, 4, 'Y'))
    return o

def loft(name, st, mat, n=40, glass=None, gmat='glass_dark'):
    """Body from super-ellipse sections along X. st: (x, y centre, z centre, half width, half height, exponent). glass(x, angle) picks window faces; angle 90 is the top."""
    bm = bmesh.new(); R = []
    def cr(a, b, c, d, t): return .5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)
    S = []
    for i in range(len(st)-1):
        a, b, c, d = st[max(i-1, 0)], st[i], st[i+1], st[min(i+2, len(st)-1)]
        for k in range(6): S.append([cr(a[j], b[j], c[j], d[j], k/6) for j in range(6)])
    S.append(st[-1])
    for x, yc, zc, w, h, e in S: R.append([bm.verts.new((x, yc+max(w, .3)*math.copysign(abs(math.cos(t))**(2/e), math.cos(t)), zc+max(h, .3)*math.copysign(abs(math.sin(t))**(2/e), math.sin(t)))) for t in [2*math.pi*i/n for i in range(n)]])
    for A, B in zip(R, R[1:]):
        for k in range(n):
            f = bm.faces.new((A[k], A[(k+1) % n], B[(k+1) % n], B[k])); c = f.calc_center_median()
            if glass and glass(c.x, 360*(k+.5)/n): f.material_index = 1
    bm.faces.new(R[0]); bm.faces.new(R[-1]); o = obj(name, bm, mat, 50); o.data.materials.append(bpy.data.materials[gmat]); return o

def basin(name, y0, y1, h=150, x0=-90, front=30, wall=9, floor=None):
    """Open concrete tank with its front sliced off at x = front. floor: (y,z) outline of the inside bottom, for hoppers."""
    b = box(name, (x0, front+60), (y0, y1), (-12 if floor is None else min(z for _, z in floor)-12, h), 'concrete', 2)
    f = floor or [(y0+wall, 0), (y1-wall, 0)]; boolean(b, prism('in', f+[(f[-1][0], h+40), (f[0][0], h+40)], x0+wall, front+80, 'concrete')); boolean(b, box('cut', (front, 900), (-9e3, 9e3), (-900, 900), 'cut_face')); b.name = name; return b
def water(name, pts, x0=-81, x1=30, mat='water'): return prism(name, pts, x0, x1, mat)
def pipe(name, pts, r, mat='painted', n=20, up=(1, 0, 0)): return sweep(name, pts, circle(r, n), mat, up=Vector(up))

def along_y(name, prof, mat, n=72, c=(0, 0)):
    """Lathe (radius, y) profile about the Y axis, centred on (x, z) = c."""
    o = lathe(name, prof, mat, n); o.data.transform(Matrix.Translation((c[0], 0, c[1])) @ Matrix.Rotation(-math.pi/2, 4, 'X')); return o
def cut_only(o, face='cut_face', **k):
    """Keep only the sectioned version of a part."""
    n = o.name; section(o, face=face, **k); bpy.data.objects.remove(bpy.data.objects[n+'_full']); r = bpy.data.objects[n+'_cut']; r.name = n; return r
def shift(o, x=0, y=0, z=0): o.data.transform(Matrix.Translation((x, y, z))); return o
def rot(o, deg, axis='Z'): o.data.transform(Matrix.Rotation(math.radians(deg), 4, axis)); return o
def hatchback(scale=.1, body='car', wheels='wheels', paint=None):
    """The channel's generic hatchback: nose toward +Y, ground at z = 0, front axle at y = 0. Returns body and four wheel objects."""
    import os; old = set(bpy.data.objects); om = set(bpy.data.materials); bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)), '../assets/models/generic-hatchback.glb')); new = [o for o in bpy.data.objects if o not in old]; bpy.context.view_layer.update(); keep = []
    for o in new:
        if o.type != 'MESH' or o.name.startswith(('gearbox', 'halfshaft')): continue
        o.data = o.data.copy(); o.data.transform(Matrix.Translation((0, 0, 316*scale)) @ Matrix.Scale(scale, 4) @ Matrix.Translation(Vector(o.location)) @ o.rotation_quaternion.to_matrix().to_4x4() if o.rotation_mode == 'QUATERNION' else Matrix.Identity(4)); o.parent = None; o.matrix_world = Matrix.Identity(4)
        for s in o.material_slots: s.material = bpy.data.materials[paint if paint and s.material.name.startswith('painted') else s.material.name.split('.')[0]]
        keep.append(o)
    out = []
    for o in keep:
        n = o.name.split('.')[0]; o.name = body if n == 'car_shell' else wheels+n[-3:]
        if n != 'car_shell': v = [q.co for q in o.data.vertices]; c = sum(v, Vector())/len(v); c = Vector((c.x, round((min(q.y for q in v)+max(q.y for q in v))/2, 3), 316*scale)); o.data.transform(Matrix.Translation(-c)); o.location = c
        out.append(o)
    for o in new:
        if o not in keep: bpy.data.objects.remove(o)
    for m in [m for m in bpy.data.materials if m not in om]: bpy.data.materials.remove(m)
    return out
def hollow(name, outer, inner, mat, x=0, y=0, z=0, imat=None, n=80):
    """Vessel of revolution: outer profile minus inner profile, both starting and ending on the axis."""
    o = shift(lathe(name, outer, mat, n), x, y, z); boolean(o, shift(lathe('i', inner, imat or mat, n), x, y, z)); o.name = name; return o
def mini_car(name, paint):
    """Small generic car for traffic: nose toward +Y, about 42 units long, wheels on z = 0."""
    b = prism('b', [(-21, 4), (21, 4), (21.5, 8), (19, 10.6), (9, 12), (3, 17.4), (-11, 17.8), (-18, 13), (-21.5, 12)], -8.6, 8.6, paint, 'X', 1.1)
    g = [prism('g', [(8, 12.1), (3, 16.4), (-10.5, 16.8), (-16.5, 12.7)], *sorted((s*8.2, s*8.75)), 'glass_dark') for s in (-1, 1)]+[prism('w', [(9.4, 12.1), (3.4, 17.3), (3, 16.8), (8.6, 11.8)], -7, 7, 'glass_dark'), prism('r', [(-18.2, 13.3), (-11.4, 18), (-11, 17.3), (-17.6, 12.8)], -7, 7, 'glass_dark')]
    w = [cyl('w', 4, *sorted((s*6.6, s*9)), 'rubber', 'X', c=(y, 4), n=20) for s in (-1, 1) for y in (-13, 13)]
    l = [box('l', sorted((s*5, s*8)), (20.4, 21.8), (8, 9.8), 'white') for s in (-1, 1)]+[box('t', sorted((s*5, s*8)), (-22, -20.6), (9, 11), 'cut_face') for s in (-1, 1)]
    return join(name, [b]+g+w+l)
def building(name, x, y, z1, mat='white', floors=5, win='glass_dark'):
    """Plain block with window bands on all four sides."""
    p = [box('b', x, y, (0, z1), mat, .8)]; h = z1/(floors+.4)
    for f in range(floors): p.append(box('w', (x[0]-.5, x[1]+.5), (y[0]-.5, y[1]+.5), (h*(f+.45), h*(f+1.0)), win))
    n = max(2, round((y[1]-y[0])/14)); m = max(2, round((x[1]-x[0])/14))
    p += [box('m', (x[0]-1, x[1]+1), (y[0]+(y[1]-y[0])*i/n-1.2, y[0]+(y[1]-y[0])*i/n+1.2), (0, z1), mat) for i in range(1, n)]+[box('m', (x[0]+(x[1]-x[0])*i/m-1.2, x[0]+(x[1]-x[0])*i/m+1.2), (y[0]-1, y[1]+1), (0, z1), mat) for i in range(1, m)]
    return join(name, p)
def tree(name, x, y, s=1): return join(name, [cyl('t', 1.4*s, 0, 12*s, 'mud', c=(x, y), n=10), shift(lathe('c', [(0, 9*s), (7*s, 12*s), (9*s, 19*s), (6*s, 27*s), (0, 31*s)], 'grass', 12), x, y)])

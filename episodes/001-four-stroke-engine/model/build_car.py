"""Generic original small hatchback, used as an x-ray shell to show where the engine lives. +Y is forward (matches the engine: exhaust side faces forward)."""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset()
# stations along Y (mm, 0 = front axle): sill z, belt z, roof z, half widths at sill, belt, roof
ST = [(820,-60,330,340,700,700,620),(780,-130,420,440,800,800,680),(560,-150,560,590,850,860,700),(250,-150,640,680,880,890,720),(-250,-150,700,760,890,900,720),(-560,-150,730,820,890,900,690),
      (-1000,-150,745,1130,890,900,610),(-1350,-150,755,1235,890,900,590),(-1900,-150,770,1260,890,900,590),(-2500,-150,790,1235,890,900,580),(-2950,-150,810,1150,885,890,560),(-3200,-130,800,960,860,860,560),(-3330,-60,700,740,800,800,560)]
bm = bmesh.new(); rows = []
for y, zs, zb, zr, ws, wb, wr in ST:
    half = [(ws*.86, zs), (ws, zs+90), (wb, zs+(zb-zs)*.55), (wb*.975, zb), (wr, zr-(12 if zr-zb > 100 else 4)), (wr*.55, zr+14), (0, zr+22)]
    rows.append([bm.verts.new((x, y, z)) for x, z in half]+[bm.verts.new((-x, y, z)) for x, z in half[-2::-1]])
F = {}
for k, (A, B) in enumerate(zip(rows, rows[1:])):
    for i in range(len(A)-1): F[k, i] = bm.faces.new((A[i], A[i+1], B[i+1], B[i]))
for R in (rows[0], rows[-1]):
    n = len(R)
    for i in range(n//2): 
        q = [R[i], R[i+1], R[n-2-i], R[n-1-i]]; u = []; [u.append(k) for k in q if k not in u]; bm.faces.new(u)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
def pane(keys, mat, inset):  # window or lamp: inset a group of cage faces and give it its own material
    fs = [F[k] for k in keys]; bmesh.ops.inset_region(bm, faces=fs, thickness=inset, depth=0, use_even_offset=True)
    for f in fs: f.material_index = mat
pane([(5, i) for i in (4, 5, 6, 7)], 1, 45)                                   # windscreen
for i in (3, 8): pane([(k, i) for k in (6, 7)], 1, 38); pane([(k, i) for k in (8, 9)], 1, 38)   # side glass, two doors
pane([(10, i) for i in (4, 5, 6, 7)], 1, 50)                                  # rear glass
for i in (2, 9): pane([(0, i), (1, i)], 2, 30); pane([(11, i)], 2, 24)            # lamps
sh = obj('car_shell', bm, 'painted', 60); sh.data.materials.append(bpy.data.materials['glass']); sh.data.materials.append(bpy.data.materials['ceramic']); m = sh.modifiers.new('s', 'SUBSURF'); m.levels = 3
dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(sh.evaluated_get(dg)); sh.modifiers.clear(); sh.data = me
s = sh.modifiers.new('t', 'SOLIDIFY'); s.thickness = 12; dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(sh.evaluated_get(dg)); sh.modifiers.clear(); sh.data = me
boolean(sh, [cyl('arch', 350, sx*600 if sx > 0 else -1100, 1100 if sx > 0 else -600, 'painted', 'X', c=(y, 0), n=96) for y in (0, -2560) for sx in (-1, 1)])
def wheel(name):
    t = [(200, -95), (290, -102), (312, -88), (316, -60), (316, 60), (312, 88), (290, 102), (200, 95), (200, -95)]
    ty = lathe('ty', t, 'rubber', 72); rim = lathe('rim', [(200, -92), (206, -92), (206, 88), (200, 88), (186, 40), (186, -60), (200, -92)], 'machined', 72)
    sp = [prism('sp', [(28*math.cos(a+.9), 28*math.sin(a+.9)), (190*math.cos(a+.16), 190*math.sin(a+.16)), (190*math.cos(a-.16), 190*math.sin(a-.16)), (28*math.cos(a-.9), 28*math.sin(a-.9))], 50, 74, 'machined', 'Z', 3) for a in [2*math.pi*i/5 for i in range(5)]]
    d = cyl('disc', 130, 0, 14, 'steel', n=64); return join(name, [ty, rim, cyl('hb', 42, -20, 80, 'machined', n=40, bevel=3), d]+sp)
w = wheel('wheel_fr'); w.location = (770, 0, 0); w.rotation_euler = (0, math.pi/2, 0)
for n, x, y, f in (('wheel_fl', -770, 0, -1), ('wheel_rr', 770, -2560, 1), ('wheel_rl', -770, -2560, -1)):
    c = bpy.data.objects.new(n, w.data); bpy.context.collection.objects.link(c); c.location = (x, y, 0); c.rotation_euler = (0, f*math.pi/2, 0)
gb = join('gearbox', [box('g', (-420, -130), (-190, 130), (-120, 190), 'cast_aluminium', 40), cyl('dif', 120, -330, -170, 'cast_aluminium', 'X', c=(-10, 0), bevel=20)])
cyl('halfshaft_r', 16, 0, 690, 'steel', 'X'); cyl('halfshaft_l', 16, -690, -200, 'steel', 'X')
out = os.path.join(R0, 'assets/models/generic-hatchback.glb'); export(out); print('GLB', os.path.getsize(out)//1024, 'KB')

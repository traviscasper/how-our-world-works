"""A ring-shaped fusion machine with the front cut away: vessel, blanket, ring magnets, center coil and glowing plasma. A generic design, not a copy of a real machine."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
RR = 165
def dee(r, k=1.45): return [(RR+r*math.cos(a+.32*math.sin(a)), k*r*math.sin(a)) for a in [2*math.pi*i/56 for i in range(57)]][::-1]
def ringshape(n, r0, r1, m): # hollow D-shaped ring about Z, front removed
    o = turn(n, dee(r1), m, 'Z', 112); boolean(o, turn('i', dee(r0), m, 'Z', 112)); boolean(o, box('c', (12, 500), (-500, 500), (-400, 400), 'cut_face')); o.name = n; return o
ringshape('vessel', 88, 96, 'cast_aluminium'); ringshape('blanket', 74, 86, 'copper')
bm = bmesh.new() if 'bmesh' in globals() else __import__('bmesh').new(); D = dee(48)[:-1]; K = 72; rows = []
for k in range(K+1): # half a ring, from one cut face to the other
    a = math.pi/2-.07+k/K*(math.pi+.14); rows.append([bm.verts.new((r*math.cos(a), r*math.sin(a), z)) for r, z in D])
n = len(D); [bm.faces.new((rows[k][i], rows[k][(i+1) % n], rows[k+1][(i+1) % n], rows[k+1][i])) for k in range(K) for i in range(n)]; bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); __import__('bmesh').ops.recalc_face_normals(bm, faces=bm.faces); obj('plasma', bm, 'lamp')
def coil(a):
    pts = [(RR+122*math.cos(q+.32*math.sin(q)), 1.42*122*math.sin(q)) for q in [2*math.pi*i/48 for i in range(48)]]; c, s = math.cos(a), math.sin(a)
    return sweep('c', [(r*c, r*s, z) for r, z in pts], [(-11, -13), (11, -13), (11, 13), (-11, 13)], 'accent', closed=True, up=Vector((-s, c, 0)))
cl = [coil(math.radians(a)) for a in range(100, 261, 20)]; join('coils', cl)
join('center', [cyl('s', 26, -170, 170, 'cut_face', c=(0, 0), n=56, bevel=3)]+[turn('r', [(26, z-1), (28, z-1), (28, z+1), (26, z+1), (26, z-1)], 'gold', 'Z', 56) for z in range(-150, 151, 30)])
for i, (r, z) in enumerate(((330, 90), (330, -90), (220, 212), (220, -212))): o = turn('p', [(r-11, z-11), (r+11, z-11), (r+11, z+11), (r-11, z+11), (r-11, z-11)], 'gold', 'Z', 112); boolean(o, box('c', (12, 500), (-500, 500), (-400, 400), 'cut_face')); o.name = f'loop_{i}'
join('loops', [bpy.data.objects[f'loop_{i}'] for i in range(4)]); join('base', [cyl('b', 330, -262, -240, 'concrete', c=(0, 0), n=96)]); out('fusion-reactor')

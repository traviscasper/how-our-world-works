"""Generic tilting train: one car cut across (looking along the track, X toward the viewer), its bogie and tilt pistons; and far behind, a small train on a curved track."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
def rrect(w, z0, z1, r, n=8): # body outline
    c = [(w-r, z1-r, 0), (-(w-r), z1-r, 90), (-(w-12), z0+12, 180), (w-12, z0+12, 270)]; q = [r, r, 12, 12]; return [(cy+q[i]*math.cos(math.radians(a+90*k/n)), cz+q[i]*math.sin(math.radians(a+90*k/n))) for i, (cy, cz, a) in enumerate(c) for k in range(n+1)]
b = prism('b', rrect(142, 60, 370, 62), -520, 0, 'white', 'X'); boolean(b, prism('i', rrect(132, 92, 360, 54), -510, 80, 'cast_aluminium', 'X')); boolean(b, box('c', (-.8, 90), (-300, 300), (0, 600), 'cut_face')); wn = [box('w', (-500+k*120, -410+k*120), (s*133-6, s*133+12 if s > 0 else s*133+6), (190, 270), 'glass_dark') for k in range(4) for s in (-1, 1)]
b.name = 'b0'; join('body', [b]+[box('w', (-500+k*120, -412+k*120), sorted((s*141, s*143.4)), (188, 272), 'glass_dark', 1) for k in range(4) for s in (-1, 1)]+[box('st', (-520, -1), sorted((s*141, s*143)), (150, 164), 'accent') for s in (-1, 1)]+[box('fl', (-510, -1), (-130, 130), (92, 98), 'painted')])
def seat(y, f): return [box('s', (-70, -20), (y-24, y+24), (128, 142), 'accent', 5), box('b', (-70, -20), sorted((y+f*24, y+f*36)), (128, 214), 'accent', 5), box('l', (-50, -40), (y-6, y+6), (98, 128), 'steel')]
join('seats', seat(-88, -1)+seat(88, 1)); join('table', [box('t', (-74, -12), (-36, 36), (164, 169), 'sand', 2), cyl('l', 4, 98, 164, 'steel', c=(-44, 0), n=20)])
cu = lathe('cup', [(0, 0), (6.4, 0), (8.6, 20), (7.6, 20), (6, 2), (0, 2)], 'cut_face', 32); join('cup', [cu, cyl('cf', 7.4, 16, 17, 'mud', n=28), pipe('h', [(0, 8, 16), (0, 14, 15), (0, 14, 7), (0, 7.4, 5)], 1.2, 'cut_face', 8)])
def ell(c, r, m, k=22): o = lathe('e', [(0, -1)]+[(math.cos(a), math.sin(a)) for a in [math.pi*(i/14-.5) for i in range(1, 14)]]+[(0, 1)], m, k); o.data.transform(Matrix.Translation(c) @ Matrix.Diagonal((*r, 1))); return o
join('rider', [ell((-45, 0, 32), (19, 14, 34), 'gold'), ell((-45, -2, 84), (13, 14, 17), 'sand'), pipe('th', [(-54, -4, 8), (-54, -44, 8), (-54, -46, -38)], 7.5, 'dark_steel', 16), pipe('th', [(-36, -4, 8), (-36, -44, 8), (-36, -46, -38)], 7.5, 'dark_steel', 16), pipe('ar', [(-28, 0, 54), (-24, -18, 34), (-28, -40, 30)], 5, 'gold', 12)]).location = (0, 88, 142)
join('bogie', [box('f', (-120, -20), (-96, 96), (22, 36), 'forged', 3), box('be', (-70, -30), (-104, 104), (4, 22), 'dark_steel', 2), cyl('ax', 7, -86, 86, 'machined', 'Y', c=(-60, -12), n=28)]+[cyl('w', 38, *sorted((s*70, s*82)), 'machined', 'Y', c=(-60, -12), n=64, bevel=1) for s in (-1, 1)]+[cyl('fl', 42, *sorted((s*66, s*70)), 'machined', 'Y', c=(-60, -12), n=64) for s in (-1, 1)])
for s in 'lr': cyl('pist_'+s, 8, 0, 36, 'accent', n=28, bevel=1); cyl('prod_'+s, 4.4, 0, 100, 'machined', n=20)
bl = box('bolster', (-90, -30), (-100, 100), (50, 60), 'cut_face', 3); join('track', [box('r', (-520, 40), (s*76-3, s*76+3), (-64, -52), 'steel', .6) for s in (-1, 1)]+[box('rh', (-520, 40), (s*76-5, s*76+5), (-54, -50), 'steel', .6) for s in (-1, 1)]+[box('sl', (-500+k*70, -476+k*70), (-130, 130), (-76, -64), 'concrete', 1) for k in range(8)]+[prism('bd', [(-190, -120), (190, -120), (150, -76), (-150, -76)], -520, 40, 'mud', 'X')])
# the small train on a curve: centre of the curve at (X0, 0)
X0, RC = -3000, 900; import random; random.seed(4); pt = lambda a, r=RC: (X0+r*math.cos(a)-RC, r*math.sin(a)); A = [math.radians(a) for a in range(-70, 71, 2)]
join('curve', [sweep('b', [(*pt(a), 4) for a in A], [(-4, -26), (-4, 26), (4, 20), (4, -20)], 'mud', up=Vector((0, 0, 1)))]+[sweep('r', [(*pt(a, RC+d), 10) for a in A], [(1.5, -1.5), (1.5, 1.5), (-1.5, 1.5), (-1.5, -1.5)], 'steel', up=Vector((0, 0, 1))) for d in (-9, 9)])
box('land', (X0-2400, X0+900), (-1700, 1700), (-14, -1), 'grass'); join('trees', [tree('t', X0+random.uniform(-2000, 500), random.uniform(-1500, 1500), random.uniform(1.6, 2.6)) for _ in range(60)]); tr = bpy.data.objects['trees']
for i in range(5): # each small car: origin at rail level, nose along +Y
    nose = i == 0; o = [prism('b', rrect(17, 6, 46, 8, 5), -62, 62 if not nose else 40, 'white', 'X')]
    if nose: o.append(prism('n', [(40, 6), (74, 8), (70, 20), (52, 38), (40, 46)], -14, 14, 'white', 'Y', 4))
    o += [box('w', (-56, 36), sorted((s*16.6, s*17.4)), (24, 34), 'glass_dark') for s in (-1, 1)]+[box('s', (-62, 40), sorted((s*16.8, s*17.6)), (14, 18), 'cut_face') for s in (-1, 1)]; c = join(f'car_{i}', o); rot(c, 90, 'Z')
out('tilting-train')

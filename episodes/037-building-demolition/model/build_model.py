"""A tower frame in three bays and nine floors, each part separate so it can fall, between two neighbors."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(3)
box('ground', (-300, 260), (-480, 480), (-20, 0), 'gravel', 3); H, N = 46, 9; BY = (-150, -50, 50, 150)
for b in range(3):
    y0, y1 = BY[b], BY[b+1]
    for f in range(N):
        z = f*H; join(f'slab_{b}_{f}', [box('s', (-90, 90), (y0+(.5 if b else -8), y1-(.5 if b < 2 else -8)), (H-7, H), 'concrete', 1)]).location = (0, 0, z)
        cs = ([-150] if b == 0 else [])+([150] if b == 2 else [])+([-50, 50] if b == 1 else []); join(f'col_{b}_{f}', [box('c', (x-7, x+7), (y-7, y+7), (0, H-7), 'cut_face' if f in (0, 1, 4) else 'concrete') for y in cs for x in (-74, 0, 74)]).location = (0, 0, z)
        if b != 1: s = -1 if b == 0 else 1; join(f'skin_{b}_{f}', [box('w', (-92, 92), sorted((s*158, s*161)), (3, H-1), 'white'), box('w2', (90, 92.5), sorted((s*50, s*161)), (3, H-1), 'white')]+[box('g', (92, 93.4), sorted((s*(64+24*k), s*(80+24*k))), (12, H-10), 'glass_dark') for k in range(4)]).location = (0, 0, z)
        else: join(f'skin_1_{f}', [box('w', (90, 92.5), (-50, 50), (3, H-1), 'white')]+[box('g', (92, 93.4), (-42+24*k, -26+24*k), (12, H-10), 'glass_dark') for k in range(4)]).location = (0, 0, z)
def nb(n, y0, y1, h): join(n, [box('b', (-110, 90), (y0, y1), (0, h), 'insulation', 2)]+[box('w', (89.6, 91), (y+6, y+18), (z, z+20), 'glass_dark') for y in range(int(y0)+4, int(y1)-18, 26) for z in range(14, h-26, 34)])
nb('left', -390, -240, 250); nb('right', 240, 390, 330); join('rubble', [shift(rot(rot(box('r', (-r, r), (-r*.7, r*.7), (-r*.3, r*.3), random.choice(('concrete', 'concrete', 'white')), .5), random.uniform(0, 180), 'Z'), random.uniform(-40, 40), 'X'), random.uniform(-100, 96), max(-168, min(168, random.gauss(0, 74))), 0) for r in [random.uniform(8, 24) for _ in range(150)]])
import bmesh
o = bpy.data.objects['rubble']
for v in o.data.vertices: v.co.z += max(0, 58*(1-(v.co.y/175)**2))*(.35+.65*((hash((round(v.co.x/30), round(v.co.y/30))) % 100)/100))
out('building-demolition')

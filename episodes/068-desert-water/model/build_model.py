"""Two sets: a water box standing in the desert (z = 0) and a magnified crystal of tiny cages (z = 1500)."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(4)
box('ground', (-420, 300), (-460, 460), (-30, 0), 'sand', 2); join('dunes', [shift(lathe('d', [(0, 0), (r, 0), (r*.7, r*.14), (r*.35, r*.27), (0, r*.31)], 'sand', 48), x, y, -2) for x, y, r in ((-340, -260, 210), (-380, 80, 260), (-320, 380, 170))]+[shift(lathe('r', [(0, 0), (r, 0), (r*.8, r*.5), (0, r*.7)], 'mud', 8), random.uniform(-260, 240), random.choice((-1, 1))*random.uniform(170, 430), -1) for r in [random.uniform(4, 12) for _ in range(26)]])
join('cactus', [cyl('c', 11, 0, 104, 'grass', c=(-150, -250), n=24, bevel=8), pipe('a', [(-150, -250, 44), (-150, -278, 46), (-150, -280, 80)], 7, 'grass', 16), pipe('b', [(-150, -250, 56), (-150, -224, 58), (-150, -222, 88)], 6, 'grass', 16)])
join('frame', [box('p', sorted((sx*78, sx*84)), sorted((sy*108, sy*114)), (0, 130), 'cast_aluminium', 1) for sx in (-1,) for sy in (-1, 1)]+[box('b', (-84, 84), (-114, 114), (0, 8), 'cast_aluminium', 1.5)]+[box('t', (-84, -78), (-114, 114), (124, 130), 'cast_aluminium', 1)]); box('back', (-80, -78), (-108, 108), (8, 124), 'glass'); box('glass', (-78, 80), (-108, -106), (8, 124), 'glass'); box('glass2', (-78, 80), (106, 108), (8, 124), 'glass')
bx = box('tray', (-66, 66), (-96, 96), (74, 86), 'dark_steel', 1.5); boolean(bx, box('i', (-62, 62), (-92, 92), (78, 95), 'dark_steel')); bx.name = 'tray'; join('stilts', [box('s', (x-2, x+2), sorted((s*98, s*106)), (78, 82), 'steel') for x in (-50, 50) for s in (-1, 1)]); box('powder', (-62, 62), (-92, 92), (78, 84), 'gold')
box('lid', (-84, 84), (-114, 114), (0, 7), 'glass', 1).location = (0, 0, 130); join('pool', [prism('w', [(-104, 8), (104, 8), (104, 12), (-104, 12)], -76, 78, 'water', 'X')]).location = (0, 0, 0); cyl('cup', 0.1, 0, 1, 'glass') if False else None
Z = 1500; S = 74; ps = [(i, j, k) for i in range(-1, 2) for j in range(-1, 3) for k in range(-1, 2)]; o = []
for i, j, k in ps:
    p = (i*S, (j-.5)*S, Z+k*S); o.append(shift(lathe('n', [(0, -9)]+[(9*math.cos(a), 9*math.sin(a)) for a in [math.radians(q) for q in range(-60, 61, 30)]]+[(0, 9)], 'accent', 16), *p))
    if i < 1: o.append(cyl('s', 2.6, p[0], p[0]+S, 'graphite', 'X', c=(p[1], p[2]), n=10))
    if j < 2: o.append(cyl('s', 2.6, p[1], p[1]+S, 'graphite', 'Y', c=(p[0], p[2]), n=10))
    if k < 1: o.append(cyl('s', 2.6, p[2], p[2]+S, 'graphite', 'Z', c=(p[0], p[1]), n=10))
join('cage', o); out('desert-water')

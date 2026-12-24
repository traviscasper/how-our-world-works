"""Two intersections of the same four roads: a crossing with signals (z = 0) and a roundabout (z = 1500), each with its meeting points marked."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
W = 26
def base(Z): return [box('g', (-330, 330), (-330, 330), (Z-10, Z-.6), 'grass', 3)]
def roads(Z, r0): return [box('r', (-W, W), sorted((s*r0, s*330)), (Z-.6, Z), 'graphite') for s in (-1, 1)]+[box('r', sorted((s*r0, s*330)), (-W, W), (Z-.6, Z), 'graphite') for s in (-1, 1)]+[box('l', (-.8, .8), sorted((s*(r0+18), s*326)), (Z, Z+.4), 'lamp') for s in (-1, 1)]+[box('l', sorted((s*(r0+18), s*326)), (-.8, .8), (Z, Z+.4), 'lamp') for s in (-1, 1)]
import random; random.seed(5); tr = lambda Z: [shift(tree('t', x, y, 1.1), 0, 0, Z-1) for x, y in [(random.choice((-1, 1))*random.uniform(120, 310), random.choice((-1, 1))*random.uniform(120, 310)) for _ in range(20)]]
join('a_land', base(0)+roads(0, 0)+[box('s', (-W, W), sorted((s*31, s*34)), (0, .5), 'white') for s in (-1, 1)]+[box('s', sorted((s*31, s*34)), (-W, W), (0, .5), 'white') for s in (-1, 1)]); join('a_trees', tr(0))
for n, m in (('ns', 'magnet_n'), ('ew', 'magnet_n')): pass
join('poles', [pipe('p', [(sx*36, sy*36, 0), (sx*36, sy*36, 58), ((sx*12, sy*36, 60) if sx == sy else (sx*36, sy*12, 60))], 1.6, 'steel', 12) for sx in (-1, 1) for sy in (-1, 1)]); join('sig_ns', [box('b', (sx*13-4, sx*13+4), (sx*36-4, sx*36+4), (48, 60), 'graphite', 1.5) for sx in (-1, 1)]); join('sig_ew', [box('b', (sx*36-4, sx*36+4), (-sx*13-4, -sx*13+4), (48, 60), 'graphite', 1.5) for sx in (-1, 1)])
join('lamp_ns', [cyl('l', 3.4, *sorted((sx*36+sx*4, sx*36+sx*5.4)), 'white', 'Y', c=(sx*13, 54), n=24) for sx in (-1, 1)]); join('lamp_ew', [cyl('l', 3.4, *sorted((sx*36+sx*4, sx*36+sx*5.4)), 'white', 'X', c=(-sx*13, 54), n=24) for sx in (-1, 1)])
Z = 1500; b = base(Z); ringr = turn('c', [(52, 0), (92, 0), (92, .7), (52, .7), (52, 0)], 'graphite', 'Z', 96); shift(ringr, 0, 0, Z-.6); isl = [shift(turn('i', [(0.5, 0), (50, 0), (50, 4), (40, 9), (.5, 14), (.5, 0)], 'grass', 'Z', 72), 0, 0, Z), shift(turn('k', [(50, 0), (53, 0), (53, 3), (50, 3), (50, 0)], 'concrete', 'Z', 96), 0, 0, Z)]
spl = [prism('s', [(-7, s*140), (0, s*92), (7, s*140)], Z, Z+2.4, 'concrete', 'Z') for s in (-1, 1)]+[prism('s', [(s*140, -7), (s*92, 0), (s*140, 7)], Z, Z+2.4, 'concrete', 'Z') for s in (-1, 1)]
join('b_land', b+[ringr]+roads(Z, 88)+isl+spl); join('b_trees', tr(Z)+[shift(tree('t', x, y, 1.2), 0, 0, Z+10) for x, y in ((0, 0), (16, 10), (-14, 14), (4, -18))])
q = [(x, y) for x in (-20, -7, 7, 20) for y in (-20, -7, 7, 20)]+[(sx*a, sy*30) for sx in (-1, 1) for sy in (-1, 1) for a in (9, 18)]+[(sx*30, sy*a) for sx in (-1, 1) for sy in (-1, 1) for a in (9, 18)]; print('points', len(q)); join('dots_a', [cyl('d', 3.6, 2, 6, 'cut_face', c=p, n=24, bevel=.6) for p in q])
q = [(76*math.cos(math.radians(a)), 76*math.sin(math.radians(a))) for k in range(4) for a in (90*k+20, 90*k-20)]; join('dots_b', [cyl('d', 6, Z+2, Z+7, 'cut_face', c=p, n=28, bevel=.8) for p in q])
for i in range(8):
    for s in 'ab': o = mini_car(f'{s}car_{i}', ('accent', 'white', 'gold', 'cut_face', 'insulation', 'accent', 'cast_aluminium', 'oxide')[i]); o.data.transform(Matrix.Scale(.86, 4)); o.location = (0, 0, 0 if s == 'a' else Z)
out('roundabout')

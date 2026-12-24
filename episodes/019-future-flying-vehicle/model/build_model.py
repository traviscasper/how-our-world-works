"""CONCEPT: original electric tilt-rotor air taxi, vertiport and city tiles. Nose toward +Y. Not a real aircraft."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(8)
def ybody(o): o.data.transform(Matrix.Rotation(math.pi/2, 4, 'Z')); return o
st = [(-150, 0, 22, 1, 1, 2), (-140, 0, 22, 4, 4, 2), (-90, 0, 17, 9, 9, 2.2), (-40, 0, 9, 19, 20, 2.5), (0, 0, 5, 24, 25, 2.8), (45, 0, 3, 23, 22, 2.7), (78, 0, -1, 17, 14, 2.4), (100, 0, -4, 8, 6, 2.1), (106, 0, -4.5, 1.5, 1.2, 2)]
g = lambda x, a: (-30 < x < 48 and (14 < a < 62 or 118 < a < 166)) or (48 < x < 80 and 24 < a < 156)
f = loft('fuselage', st, 'white', 56, glass=g); boolean(f, loft('i', [(x, y, z, max(w-1.6, .3), max(h-1.6, .3), e) for x, y, z, w, h, e in st[1:-1]], 'insulation', 56, gmat='insulation')); f.name = 'fuselage'; ybody(f); section(f, x=(0, 900))
join('cabin', [box('fl', (-20, 0), (-40, 74), (-10, -8), 'machined')]+[box('s', (-17, -3), (y-7, y+7), (-7, 0), 'painted', 2) for y in (-22, 8, 42)]+[box('b', (-17, -3), (y-9, y-5), (-3, 17), 'painted', 2) for y in (-22, 8, 42)]+[box('st', (-15, -5), (62, 66), (0, 9), 'dark_steel', 1)]); join('battery', [box('b', (-18, -1), (-36+17*i, -21+17*i), (-19, -10.6), 'gold', 1) for i in range(5)])
foil = lambda c, t: [(c*(1-u)-c*.62, t*c*2.6*math.sqrt(u)*(1-u)+.05*c*4*u*(1-u)*.6) for u in [i/14 for i in range(15)]]+[(c*(1-u)-c*.62, -t*c*1.5*math.sqrt(u)*(1-u)) for u in [1-i/14 for i in range(1, 14)]]
w = prism('w', foil(44, .16), -178, 178, 'white', 'X'); [setattr(v, 'co', Vector((v.co.x, (v.co.y)*(1-.32*abs(v.co.x)/178), v.co.z*(1-.4*abs(v.co.x)/178)))) for v in w.data.vertices]; shift(w, 0, 4, 31); wing = join('wing', [w, box('ps', (-9, 9), (-16, 20), (22, 33), 'white', 3)]); section(wing, x=(0, 14)) if False else None
t = prism('t', foil(26, .13), -58, 58, 'white', 'X'); shift(t, 0, -134, 42); join('tail', [t]+[prism('v', [(-150, 22), (-126, 22), (-134, 44), (-148, 44)], x-1.4, x+1.4, 'accent') for x in (-4, 4)])
join('skids', [cyl('w', 5, *sorted((x-2, x+2)), 'rubber', 'X', c=(y, -31), n=28) for x, y in ((0, 62), (-20, -30), (20, -30))]+[cyl('l', 1.6, -31, -14, 'steel', c=(x, y), n=16) for x, y in ((3.6, 62), (-16.6, -30), (16.6, -30))])
# six tilting rotor pods, origin on the tilt axis; thrust points +Z when hovering
for i, (x, y, z, r) in enumerate(((-168, 22, 31, 36), (-86, 24, 31, 36), (86, 24, 31, 36), (168, 22, 31, 36), (-54, -128, 42, 28), (54, -128, 42, 28))):
    p = lathe('p', [(0, -20), (3, -18), (6, -8), (6.6, 4), (5, 15), (0, 15)], 'accent', 36); q = join(f'pod_{i}', [p, box('a', (-3, 3), (-22, -2), (-3, 3), 'accent', 1)]); q.location = (x, y, z)
    b = [lathe('h', [(0, 14), (4.4, 15), (4, 20), (1.6, 25), (0, 26)], 'dark_steel', 30)]
    for k in range(5): e = obj('e', twist_blade(3, r, 6.4, 3.6, math.radians(28), math.radians(9), .1, 7), 'painted'); e.data.transform(Matrix.Rotation(math.pi/2, 4, 'Y')); e.data.transform(Matrix.Rotation(2*math.pi*k/5, 4, 'Z')); b.append(shift(e, z=18))
    q = join(f'prop_{i}', b); q.location = (x, y, z)
join('pad', [cyl('p', 230, -40, -36, 'concrete', n=96), shift(building('p2', (-125, 125), (-130, 130), 650, 'white', 18), z=-690), box('b1', (-60, -44), (-70, 70), (-36, -35.6), 'white'), box('b2', (44, 60), (-70, 70), (-36, -35.6), 'white'), box('b3', (-60, 60), (-8, 8), (-36, -35.6), 'white'), turn('r', [(176, -36), (188, -36), (188, -35.6), (176, -35.6), (176, -36)], 'gold', 'Z')])
for i in range(5):
    b = [box('g', (-1500, 700), (0, 700), (-700, -690), 'concrete'), box('r', (-90, 60), (0, 700), (-690, -689), 'rubber'), box('r2', (-1500, 700), (300, 380), (-690, -688.8), 'rubber')]
    for x0 in (-1400, -1150, -900, -620, -360, 130, 420):
        for y0 in (20, 160, 410, 560):
            if random.random() < .12: b += [shift(tree('t', x0+60+40*k, y0+50, 3), z=-690) for k in range(3)]; continue
            h = random.choice((90, 140, 200, 260, 330)); h = min(h, 200) if x0 > 100 else h; b.append(shift(building('b', (x0, x0+190), (y0, y0+116), h, random.choice(('white', 'sand', 'concrete')), max(3, h//34)), z=-690))
    join(f'city_{i}', b).location = (0, 0, 0)
out('future-flying-vehicle')

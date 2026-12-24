"""One-way street with four signals, running along Y, plus a detector loop and a controller cabinet. Generic and compressed: real blocks are much longer."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(3); YS = [0, 300, 600, 900]; Y0, Y1 = -330, 1230
box('ground', (-420, 420), (Y0, Y1), (-26, -2), 'concrete'); road = [box('r', (-34, 34), (Y0, Y1), (-2, 0), 'rubber')]+[box('c', (-420, 420), (y-24, y+24), (-1.9, .02), 'rubber') for y in YS]; join('road', road)
mk = []
for y in YS: mk += [box('s', (-32, 32), (y-40, y-36), (.05, .3), 'white')]+[box('z', (x-2.5, x+2.5), (y-34, y-26), (.05, .3), 'white') for x in range(-30, 31, 9)]+[box('z', (x-2.5, x+2.5), (y+26, y+34), (.05, .3), 'white') for x in range(-30, 31, 9)]
for y in range(Y0+8, Y1, 26):
    if all(abs(y+6-q) > 48 for q in YS): mk += [box('d', (-.9, .9), (y, y+13), (.05, .3), 'white')]
join('markings', mk)
# a slab of road lifted out to show the loop
loop = [(-15+a, -96+b) for a, b in ()]
sq = lambda cx, cy, w, h: [(cx-w, cy-h, .5), (cx+w, cy-h, .5), (cx+w, cy+h, .5), (cx-w, cy+h, .5)]
def tube(n, P, r, m): return sweep(n, [tuple(Vector(P[i]).lerp(Vector(P[(i+1) % len(P)]), k/6)) for i in range(len(P)) for k in range(6)], circle(r, 10), m, closed=True, up=Vector((0, 0, 1)))
join('loop', [tube('l', sq(-17, -66, 11, 14), .9, 'copper'), tube('l', sq(17, -66, 11, 14), .9, 'copper'), box('ld', (28, 52), (-66.7, -65.3), (0, .9), 'copper')])
join('cabinet', [box('c', (48, 66), (-76, -58), (0, 38), 'machined', 1.5), box('r', (46, 68), (-78, -56), (38, 41), 'painted', 1), box('d', (65.6, 66.6), (-73, -61), (5, 34), 'cast_aluminium', .5), box('sc', (66.4, 67), (-71, -63), (22, 30), 'glass_dark')])
def signal(i, y):
    o = [cyl('p', 2.4, 0, 92, 'painted', c=(44, y+36), n=20), cyl('b', 4.4, 0, 4, 'painted', c=(44, y+36), n=20), pipe('a', [(44, y+36, 88), (20, y+36, 90), (-20, y+36, 90)], 1.6, 'painted', 12, (0, 0, 1))]
    for x in (-17, 17): o += [box('h', (x-6.4, x+6.4), (y+33, y+38), (62, 97), 'dark_steel', 1.2)]
    join(f'signal_{i}', o)
    for k, z in (('red', 90.5), ('amber', 79.5), ('green', 68.5)): join(f'{k}_{i}', [cyl('l', 4.5, y+31.4, y+33.4, 'lamp', 'Y', c=(x, z), n=28, bevel=.6) for x in (-17, 17)])
for i, y in enumerate(YS): signal(i, y)
bl = []; tr = []
for i, (a, b) in enumerate([(-330, -30), (30, 270), (330, 570), (630, 870), (930, 1230)]):
    for s in (-1, 1):
        y = a+16
        while y < b-40:
            w = random.choice((52, 64, 76)); w = min(w, b-16-y); h = random.choice((60, 84, 110, 140)) if s < 0 else random.choice((26, 34, 44)); x = (-150, -78) if s < 0 else (110, 170); (s > 0 and -170 < y < 0) or bl.append(building('b', x, (y, y+w), h, random.choice(('white', 'sand', 'concrete')), max(2, h//22))); y += w+8
        for y in range(a+24, b-10, 48): tr.append(tree('t', s*62 if s < 0 else 88, y, .8))
join('buildings', bl); join('trees', tr)
src = {p: mini_car('src_'+p, p) for p in ('accent', 'white', 'gold', 'magnet_n', 'machined')}
for i in range(12): p = ('accent', 'white', 'machined', 'gold', 'magnet_n')[i % 5]; o = bpy.data.objects.new(f'car_{i}', src[p].data); bpy.context.collection.objects.link(o); o.location = (17 if i % 2 else -17, -200-30*i, 0)
for i in range(8): p = ('white', 'gold', 'accent', 'machined')[i % 4]; o = bpy.data.objects.new(f'cross_{i}', src[p].data); bpy.context.collection.objects.link(o); o.location = (200, YS[i % 4]-10, 0)
for o in src.values(): bpy.data.objects.remove(o)
out('traffic-signals')

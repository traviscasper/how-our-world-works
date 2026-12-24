"""Generic hammerhead tower crane that climbs with a steel cage. Mast pieces are 100 tall; the jib points along +Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(4)
def bar(a, b, r, m='gold', n=8): return pipe('b', [a, b], r, m, n, up=(1, 0, 0) if abs((Vector(b)-Vector(a)).normalized().x) < .9 else (0, 0, 1))
def lattice(name, w, z0, z1, k, r, m='gold', open_y=None):
    o = [box('c', (x*w-r, x*w+r), (y*w-r, y*w+r), (z0, z1), m, .4) for x in (-1, 1) for y in (-1, 1)]; h = (z1-z0)/k
    for i in range(k):
        a, b = z0+i*h, z0+(i+1)*h; s = 1 if i % 2 else -1
        for p, q in (((-w, -w*s), (-w, w*s)), ((w, -w*s), (w, w*s)), ((-w*s, -w), (w*s, -w)), ((-w*s, w), (w*s, w))):
            if open_y and p[1] == q[1] == w and open_y[0] < b and a < open_y[1]: continue
            o.append(bar((*p, a), (*q, b), r*.6, m))
    for z in (z0+1.5, z1-1.5): o += [box('e', (-w-r, w+r), sorted((s*(w+r), s*(w-r))), (z-1.5, z+1.5), m) for s in (-1, 1)]+[box('e', sorted((s*(w+r), s*(w-r))), (-w, w), (z-1.5, z+1.5), m) for s in (-1, 1)]
    return join(name, o)
src = lattice('src', 20, 0, 100, 3, 3.2)
for i in range(14): o = bpy.data.objects.new(f'mast_{i}', src.data); bpy.context.collection.objects.link(o); o.location = (0, 0, 100*i)
bpy.data.objects.remove(src); lattice('new_piece', 20, 0, 100, 3, 3.2, 'accent')
# cage: origin at the underside of the slewing ring; hangs 200 down, open on +Y where a new piece comes in
cg = lattice('cg', 29, -205, 0, 5, 2.8, 'cut_face', open_y=(-122, -2))
rail = [box('r', (x-1.6, x+1.6), (-20, 150), (-6, -1), 'cut_face') for x in (-14, 14)]+[box('r', (-16, 16), (147, 150), (-6, -1), 'cut_face')]
plat = [box('p', (-46, 46), sorted((s*31, s*46)), (-208, -205), 'steel') for s in (-1, 1)]+[box('p', sorted((s*31, s*46)), (-46, 46), (-208, -205), 'steel') for s in (-1, 1)]+[bar((x, y, -205), (x, y, -188), .9, 'white') for x in (-45, 45) for y in (-45, 0, 45)]+[bar((x, -45, -188), (x, 45, -188), .9, 'white') for x in (-45, 45)]
rollers = [cyl('w', 4, -4+x, 4+x, 'rubber', 'X', c=(y, z), n=16) for x in (-20, 20) for y in (-26, 26) for z in (-196, -136)]
join('cage', [cg]+rail+plat+rollers+[box('lug', (-10, 10), (-46, -29), (-64, -56), 'cut_face', 1)])
cyl('ram_cyl', 6, 0, 78, 'accent', n=28, bevel=1); cyl('ram_rod', 3.4, 0, 100, 'machined', n=20); box('ram_foot', (-24, 24), (-46, -18), (-4, 4), 'accent', 1)
def boom(y0, y1, w, h, k):
    s = (y1-y0)/k; o = [bar((x, y0, 0), (x, y1, 0), 2.4) for x in (-w, w)]+[bar((0, y0, h), (0, y1, h), 2.4)]
    for i in range(k):
        a, m, b = y0+i*s, y0+(i+.5)*s, y0+(i+1)*s
        for x in (-w, w): o += [bar((x, a, 0), (0, m, h), 1.2), bar((0, m, h), (x, b, 0), 1.2)]
        o.append(bar((-w, a, 0), (w, a, 0), 1.2))
    return o
jb = [shift(o, 0, 0, 58) for o in boom(18, 560, 13, 24, 18)]; tail = [box('t', (x-2.5, x+2.5), (-190, -16), (56, 62), 'gold', .5) for x in (-13, 13)]+[box('g', (-13, 13), (-190, -16), (59, 60.5), 'steel')]+[box('w', (-17, 17), (-186+i*17, -171+i*17), (18, 64), 'concrete', 1.5) for i in range(3)]+[box('win', (-12, 12), (-120, -84), (62, 82), 'accent', 2)]
ap = [bar((x*16, y*16, 40), (0, 0, 170), 2.6) for x in (-1, 1) for y in (-1, 1)]+[bar((0, 0, 170), (0, 380, 82), 1.3, 'steel'), bar((0, 0, 170), (0, 190, 82), 1.3, 'steel'), bar((0, 0, 170), (0, -165, 62), 1.6, 'steel')]
cab = [box('cab', (24, 52), (-6, 34), (12, 48), 'white', 3), box('gl', (30, 52.6), (4, 34.6), (22, 45), 'glass_dark', 2)]
join('top', [cyl('r', 31, 0, 8, 'forged', n=56, bevel=1), cyl('r2', 27, 8, 16, 'dark_steel', n=56), box('h', (-22, 22), (-22, 22), (16, 58), 'gold', 2)]+jb+tail+ap+cab)
join('trolley', [box('b', (-15, 15), (-14, 14), (52, 56), 'cut_face', 1)]+[cyl('w', 4, x-2, x+2, 'dark_steel', 'X', c=(y, 58), n=16) for x in (-15, 15) for y in (-9, 9)])
cyl('rope', .9, 0, 100, 'dark_steel', n=8); join('hook', [box('b', (-6, 6), (-9, 9), (0, 16), 'cut_face', 2)]+[pipe('s', [(x*19, y*19, -36), (0, 0, 2)], .7, 'dark_steel', 6, up=(1, .3, 0)) for x in (-1, 1) for y in (-1, 1)])
for i in range(22):
    p = [box('s', (-230, -60), (-120, 150), (0, 5), 'white', .6)]+[box('c', (x-5, x+5), (y-5, y+5), (5, 60), 'concrete', .6) for x in (-222, -150, -70) for y in (-110, -30, 50, 140)]
    join(f'floor_{i}', p).location = (0, 0, 60*i)
box('ground', (-1100, 700), (-1200, 1200), (-20, 0), 'concrete'); box('base', (-55, 55), (-55, 55), (0, 14), 'white', 2); nb = []
for x in (-640, -440):
    for y in range(-1000, 1000, 180): nb.append(building('b', (x, x+130), (y, y+135), random.choice((160, 240, 320, 400)), random.choice(('white', 'sand', 'concrete')), 7))
join('city', nb); out('tower-crane')

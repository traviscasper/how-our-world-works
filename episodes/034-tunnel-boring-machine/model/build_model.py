"""Generic earth pressure balance tunnel boring machine under a street, sectioned. It drives toward +Y; the cutting wheel face is at y = 0 of the machine."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random, bmesh as BM; random.seed(6); CX = dict(x=(0, 900)); R = 100
g = box('ground', (-260, 0), (-900, 900), (-230, 190), 'mud'); boolean(g, cyl('t', R+4, -1000, 1000, 'mud', 'Y', c=(0, 0), n=96)); g.name = 'ground'
pl = cyl('soil_plug', R+3.6, -100, 0, 'mud', 'Y', c=(0, 0), n=96); boolean(pl, box('c', (0, 200), (-200, 100), (-200, 200), 'mud')); pl.name = 'soil_plug'; pl.location = (0, 900, 0); st = []
for _ in range(230):
    y, z = random.uniform(-890, 890), random.uniform(-222, 182); r = random.uniform(2.5, 8)
    if abs(z) > R+12: st.append(shift(lathe('s', [(0, -r*.7), (r*.8, -r*.4), (r, 0), (r*.7, r*.5), (0, r*.7)], random.choice(('concrete', 'sand')), 7), 0, y, z))
join('stones', st); w = [cyl('hub', 24, -12, 0, 'forged', 'Y', c=(0, 0), n=48, bevel=2), along_y('rim', [(94, -26), (102, -26), (102, -2), (94, -2), (94, -26)], 'cut_face', 96)]
for k in range(6): w.append(rot(join('s', [box('sp', (-11, 11), (-14, -2), (16, 97), 'cut_face', 2)]+[box('t', (x-3, x+3), (-3, 7), (z-4, z+4), 'gold', 1) for z in range(30, 96, 13) for x in (-8, 8)]), 60*k, 'Y'))
join('wheel', w); cut_only(along_y('shield', [(97, -250), (102, -250), (102, -26), (97, -26), (97, -250)], 'painted', 96), **CX)
bh = cyl('bulkhead', 97, -74, -64, 'painted', 'Y', c=(0, 0), n=96); boolean(bh, cyl('h', 20, -120, 0, 'forged', 'Y', c=(0, -62), n=40)); cut_only(bh, **CX)
ch = cyl('chamber', 96.5, -63.5, -15, 'sand', 'Y', c=(0, 0), n=80); boolean(ch, box('c', (0, 200), (-200, 100), (-200, 200), 'sand')); ch.name = 'chamber'
join('motor', [cyl('sh', 13, -64, -12, 'machined', 'Y', c=(0, 0), n=40), cyl('bg', 40, -100, -74, 'accent', 'Y', c=(0, 0), n=64, bevel=2)]+[cyl('m', 11, -136, -100, 'accent', 'Y', c=(28*math.cos(a), 28*math.sin(a)), n=28, bevel=2) for a in [math.pi/3*k for k in range(6)]])
A, B = Vector((0, -36, -66)), Vector((0, -330, -6)); d = B-A; LN = d.length; ang = math.degrees(math.atan2(d.z, -d.y))   # screw axis
cut_only(along_y('screw_tube', [(16.5, -LN), (20, -LN), (20, -34), (16.5, -34), (16.5, -LN)], 'steel', 48), **CX)
N = int(LN/26*20); q = [((r*math.cos(2*math.pi*i/20), -i*26/20, r*math.sin(2*math.pi*i/20)) for r in (15.4, 4)) for i in range(N)]; b = BM.new(); V = [[b.verts.new((p[0], p[1]+s, p[2])) for p, s in ((a, -1.3), (a, 1.3), (c, 1.3), (c, -1.3))] for a, c in q]
for a, c in zip(V, V[1:]): [b.faces.new((a[i], a[(i+1) % 4], c[(i+1) % 4], c[i])) for i in range(4)]
b.faces.new(V[0]); b.faces.new(V[-1][::-1]); join('screw', [cyl('ax', 4.5, -LN+4, 0, 'forged', 'Y', c=(0, 0), n=20), obj('fl', b, 'gold', 40)])
for n in ('screw', 'screw_tube'): o = bpy.data.objects[n]; o.location = A; o.data.transform(Matrix.Rotation(math.radians(-ang), 4, 'X'))
print('screw axis', ang, LN)
join('belt', [box('b', (-16, 16), (-900, -316), (-34, -30), 'rubber', 1)]+[cyl('r', 5, -15, 15, 'steel', 'X', c=(-330-40*k, -38), n=16) for k in range(14)]+[box('f', (-19, -16), (-900, -316), (-42, -28), 'steel', .5)])
JA = [math.radians(a) for a in (100, 130, 160, 200, 230, 260)]; join('jack_body', [cyl('j', 6.5, -176, -78, 'accent', 'Y', c=(88*math.cos(a), 88*math.sin(a)), n=24, bevel=1) for a in JA])
join('jack_rod', [cyl('j', 3.8, -100, 0, 'machined', 'Y', c=(88*math.cos(a), 88*math.sin(a)), n=20) for a in JA]).location = (0, -100, 0); join('jack_shoe', [box('p', (88*math.cos(a)-8, 88*math.cos(a)+8), (-5, 0), (88*math.sin(a)-8, 88*math.sin(a)+8), 'forged', 1) for a in JA])
def piece(name, a0, a1, m='concrete'):   # ring piece: 60 wide, outer radius 95
    T = [math.radians(a0+.5+(a1-a0-1)*i/12) for i in range(13)]; return prism(name, [(95*math.cos(a), 95*math.sin(a)) for a in T]+[(82*math.cos(a), 82*math.sin(a)) for a in T[::-1]], .6, 59.4, m, 'Y', .7)
E = [90, 126, 162, 198, 234, 270]; rg = join('ring_src', [piece('s', E[i], E[i+1]) for i in range(5)]+[box('e', (-.2, .5), (1, 59), z, 'cut_face') for z in ((82, 95), (-95, -82))])
for i in range(16): o = bpy.data.objects.new(f'ring_{i}', rg.data); bpy.context.collection.objects.link(o); o.location = (0, -310-60*i, 0)
bpy.data.objects.remove(rg); [piece(f'seg_{i}', E[i], E[i+1], 'white') for i in range(5)]
join('erector', [along_y('r', [(30, -6), (40, -6), (40, 6), (30, 6), (30, -6)], 'gold', 48), box('arm', (-6, 6), (-5, 5), (38, 74), 'gold', 1), box('pd', (-16, 16), (-10, 10), (72, 78), 'dark_steel', 1)])
for i in range(24):   # street in strips so it can sag
    y = -900+75*i; join(f'road_{i}', [box('m', (-259, .3), (y, y+75), (140, 236), 'mud'), box('s', (-260, 0), (y, y+75), (236, 244), 'concrete'), box('r', (-128, -22), (y, y+75), (244, 246), 'graphite'), box('w', (-150, -128), (y, y+75), (244, 249), 'white'), box('l', (-77, -73), (y+15, y+55), (246, 246.6), 'white')])
k = 0; y = -880
while y < 860: w_ = random.choice((110, 140, 170)); h = random.choice((110, 150, 190, 230)); shift(building(f'bld_{k}', (-255, -165), (y, y+w_-12), h, random.choice(('white', 'sand', 'concrete')), h//32), 0, 0, 244); print('BLD', k, y+w_/2-6); k += 1; y += w_
shift(mini_car('car_a', 'accent'), -52, 0, 246); shift(mini_car('car_b', 'gold'), -98, 0, 246); out('tunnel-boring-machine')

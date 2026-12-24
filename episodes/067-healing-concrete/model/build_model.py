"""A block of concrete cut open, with pebbles, capsules and one jagged crack. The crack fills with 26 pieces of limestone."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(12); from shapely.geometry import Polygon, Point, box as rect; from shapely.ops import unary_union
polys = lambda g: [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > .3]; slab = lambda n, q, x0, x1, m: prism(n, list(q.exterior.coords)[:-1], x0, x1, m, 'X')
cy = lambda z: 9*math.sin(z*.045)+7*math.sin(z*.11+1)+4*math.sin(z*.27); hw = lambda z: 3+9.5*clamp((z+170)/320); clamp = lambda v: max(0, min(1, v))
zs = [150-8*i for i in range(41)]; crack = Polygon([(cy(z)-hw(z), z) for z in zs]+[(cy(z)+hw(z), z) for z in zs[::-1]])
blk = rect(-190, -230, 190, 150); body = blk.difference(crack.union(rect(cy(150)-13, 148, cy(150)+13, 152)))
for i, q in enumerate(polys(body)): slab(f'block{i}', q, -120, 0, 'concrete')
join('block', [o for o in list(bpy.data.objects) if o.name.startswith('block')]); slab('plug', crack.buffer(.3), -119.5, -.1, 'concrete')
caps = [(cy(z)+s*(hw(z)+off), z, r) for z, s, off, r in ((112, 1, 6, 15), (62, -1, 5, 14), (14, 1, 5, 14), (-34, -1, 5, 13), (-86, 1, 5, 12))]+[(random.choice((-1, 1))*random.uniform(70, 165), random.uniform(-205, 125), random.uniform(10, 15)) for _ in range(13)]
pb = []; used = [(y, z, r+3) for y, z, r in caps]
for _ in range(1400):
    y, z, r = random.uniform(-176, 176), random.uniform(-216, 136), random.uniform(6, 22)
    if any(math.hypot(y-a, z-b) < r+c for a, b, c in used): continue
    p = Point(y, z).buffer(r)
    if p.distance(crack) < 2 or not blk.buffer(-3).contains(p): continue
    used.append((y, z, r+2)); k = random.randint(6, 9); pb.append(prism('p', [(y+r*random.uniform(.78, 1)*math.cos(2*math.pi*i/k), z+r*random.uniform(.78, 1)*math.sin(2*math.pi*i/k)) for i in range(k)], -3, .7, random.choice(('gravel', 'insulation', 'forged', 'separator')), 'X'))
    if len(pb) > 130: break
join('pebbles', pb)
for i, (y, z, r) in enumerate(caps): join(f'cap_{i}', [turn('s', [(r-1.6, -4), (r, -4), (r, 2.4), (r-1.6, 2.4), (r-1.6, -4)], 'cut_face', 'X', 40), cyl('f', r-1.6, -4, .8, 'gold', 'X', c=(0, 0), n=40)]+[rot(cyl('b', 1.7, -4.5, 4.5, 'accent', 'Y', c=(1.8, 0), n=12, bevel=1.2), a, 'X') for a in ()]).location = (0, y, z)
for i in range(26):
    z0 = 150-12.4*(i+1); q = crack.intersection(rect(-60, z0-.5, 60, z0+12.8)); o = [slab('l', p, -118, -.6, 'white') for p in polys(q)]; join(f'stone_{i}', o)
box('puddle', (-118, -2), (-186, 186), (150, 157), 'water', 1); out('healing-concrete')

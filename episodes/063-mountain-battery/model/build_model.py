"""A mountain cut open: a high lake, a tunnel, a machine hall with one reversible turbine, and a low lake with a small town."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
from shapely.geometry import Polygon, LineString; from shapely.ops import unary_union
prof = [(-420, 0), (-400, 0), (-385, -46), (-235, -46), (-215, 0), (-150, 16), (-100, 70), (-40, 150), (20, 236), (60, 290), (96, 300), (110, 252), (290, 252), (306, 300), (350, 290), (420, 230), (420, -130), (-420, -130)]
tun = LineString([(150, 254), (140, 200), (100, 130), (30, 20), (-20, -62), (-70, -76), (-150, -72), (-226, -34)]).buffer(11, cap_style=2, join_style=1).simplify(.3); hall = Polygon([(-120, -104), (-28, -104), (-28, 6), (-44, 18), (-104, 18), (-120, 6)])
g = prism('ground', prof, -300, 0, 'mud', 'X')
for q in ([tun] if tun.geom_type == 'Polygon' else list(tun.geoms))+[hall]: boolean(g, prism('h', list(q.exterior.coords)[:-1], -46, 60, 'concrete', 'X'))
g.name = 'ground'; g = cut_only(g, x=(-.5, 900), face='mud')
def skin(n, a, b, m): # thin turf along the surface
    P = [p for p in prof[:-2] if a <= p[0] <= b]; return prism(n, P+[(y, z+5) for y, z in P[::-1]], -300, 0, m, 'X')
join('turf', [skin('a', -215, 96, 'grass'), skin('b', 306, 420, 'grass'), skin('c', -420, -400, 'grass')])
random.seed(3); hz = lambda y: next(a[1]+(b[1]-a[1])*(y-a[0])/(b[0]-a[0]) for a, b in zip(prof, prof[1:]) if a[0] <= y <= b[0]); join('trees', [shift(tree('t', random.uniform(-270, -30), y, random.uniform(.8, 1.2)), 0, 0, hz(y)+3) for y in [random.uniform(-90, 80) for _ in range(34)]+[random.uniform(315, 410) for _ in range(9)]])
box('low', (-298, -1), (-399, -217), (0, 100), 'water').location = (0, 0, -45); box('high', (-298, -1), (108, 292), (0, 100), 'water').location = (0, 0, 253)
w = Polygon(); tw = prism('tunnel_water', list(tun.exterior.coords)[:-1], -44, -2, 'water', 'X')
R = [box('b', (-3, 3), (-3, 3), (4, 26), 'cut_face', 1) for _ in range(8)]; [(rot(b, 28, 'Z') if 0 else None, rot(b, 45*i, 'X')) for i, b in enumerate(R)]; join('wheel', R+[cyl('h', 8, -6, 6, 'machined', 'X', c=(0, 0), n=32, bevel=1), turn('r', [(25, -4), (28, -4), (28, 4), (25, 4), (25, -4)], 'cut_face', 'X', 64)]).location = (-2, -72, -72)
join('generator', [turn('s', [(26, -40), (38, -40), (38, -6), (26, -6), (26, -40)], 'painted', 'X', 64)]); shift(bpy.data.objects['generator'], 0, -74, -14); join('rotor', [cyl('d', 23, -36, -8, 'cast_aluminium', 'X', c=(0, 0), n=48, bevel=1)]+[rot(box('m', (-34, -7), (-6, 6), (16, 24.5), 'magnet_n' if k % 2 else 'magnet_s', 1), 90*k, 'X') for k in range(4)]).location = (0, -74, -14); box('link', (-5, 1), (-76, -72), (-66, -20), 'steel')
def pyl(x, y, z, h=70): return [pipe('l', [(x+a*9, y+b*9, z), (x+a*2, y+b*2, z+h*.8), (x, y, z+h)], 1.3, 'steel', 8) for a in (-1, 1) for b in (-1, 1)]+[box('a', (x-1.5, x+1.5), (y-18, y+18), (z+h*.86, z+h*.86+2.5), 'steel')]
join('lines', pyl(-60, -72, 74)+pyl(-60, -190, 6)+[pipe('w', [(-60, y0+o+(y1-y0)*u, z0+(z1-z0)*u-36*u*(1-u)) for u in [k/12 for k in range(13)]], .9, 'dark_steel', 6) for o in (-16, 16) for y0, z0, y1, z1 in ((-72, 136, -190, 68), (-190, 68, -410, 60))])
tn = []; lt = []
for x, y, h in ((-120, -412, 60), (-170, -408, 44), (-220, -412, 74), (-268, -408, 50)):
    tn.append(box('b', (x-20, x+20), (y-8, y+22 if y+22 < -400 else -401), (0, h), 'white', 1)); lt += [box('w', (x+19.6, x+20.6), (y-4, y+4), (z, z+7), 'lamp') for z in range(8, h-8, 14)]
join('town', tn); join('lights', lt)
for i, (x, y) in enumerate(((-90, 330), (-200, 372), (-60, 404))):
    z = hz(y); join(f'mast_{i}', [cyl('m', 2.4, z, z+92, 'white', c=(x, y), n=20), box('n', (x-7, x+5), (y-4, y+4), (z+89, z+97), 'white', 1.5)]); join(f'blades_{i}', [rot(prism('b', [(-3, 4), (3, 4), (1, 48), (-1, 48)], -.8, .8, 'white', 'X'), 120*k, 'X') for k in range(3)]).location = (x+7, y, z+93)
out('mountain-battery')

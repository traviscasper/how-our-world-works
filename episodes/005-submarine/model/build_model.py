"""Generic submarine, sectioned lengthwise. Bow toward +Y. Ballast tanks are drawn large. Origin on the hull axis."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
N = 14; nose = [(48*math.sin(math.pi/2*i/N), 170+62*math.cos(math.pi/2*i/N)) for i in range(N+1)]; tail = [(48, -120), (46, -160), (38, -200), (24, -236), (9, -262), (0, -264)]
outer = nose+tail; inn = [(max(r-4, 0), 170+(y-170)*.93 if y > 170 else (y if y > -200 else y+3)) for r, y in outer]
def shell(n, prof, mat, face='cut_face'): return cut_only(along_y(n, prof, mat, 80), x=(0, 900), face=face)
hull_ = along_y('hull', outer, 'painted', 80); boolean(hull_, along_y('i', inn, 'dark_steel', 80))
for y in (152, 196, -150, -196): boolean(hull_, [cyl('vh', 5, 30, 60, 'painted', c=(-14, y), n=24), box('fh', (-24, -6), (y-9, y+9), (-60, -30), 'painted')])
cut_only(hull_, x=(0, 900))
ph = along_y('pressure_hull', [(0, 134), (24, 131), (38, 122), (42, 108), (42, -100), (38, -114), (24, -123), (0, -126)], 'machined', 80); boolean(ph, along_y('i', [(0, 130), (22, 127), (35, 119), (38.6, 107), (38.6, -99), (35, -111), (22, -119), (0, -122)], 'white', 80)); cut_only(ph, x=(0, 900))
def fill(n, prof): o = along_y(n, prof, 'water', 64); boolean(o, box('c', (-1.5, 900), (-900, 900), (-900, 900), 'water')); o.name = n; shift(o, z=44); o.location = (0, 0, -44); return o
fill('water_bow', [(0, 224), (14, 222), (27, 214), (37, 202), (43, 184), (43.6, 170), (43.6, 124), (39.4, 124), (26, 133.5), (0, 136.5)]); fill('water_stern', [(0, -128.5), (26, -125.5), (39.4, -115), (43.6, -115), (43.6, -122), (41.6, -160), (33.6, -199), (20, -232), (0, -246)])
join('bulkheads', [box('d', (-37, -1), (-104, 112), (-9, -6), 'steel'), box('d2', (-33, -1), (-100, 108), (-28, -26), 'steel')]+[box('w', (-37, -1), (y-1.2, y+1.2), (-37, 37), 'steel') for y in (58, -22)])
join('machines', [cyl('m', 13, -88, -42, 'accent', 'Y', c=(-15, 10), bevel=2), cyl('s', 3, -250, -88, 'steel', 'Y', c=(-1.6, 0)), box('mb', (-28, -2), (-92, -38), (-6, -3), 'dark_steel')]+[box('b', (-28, -3), (y, y+11), (-26, -11), 'painted', 1) for y in range(-14, 50, 14)]+[box('co', (-30, -12), (72+k*14, 82+k*14), (-6, 10), 'painted', 1.5) for k in range(2)]+[box('sc', (-31, -29), (66, 100), (6, 22), 'accent', 1), box('sc2', (-31, -29), (-12, 46), (4, 22), 'gold', 1)])
join('flasks', [cyl('f', 5.6, 62, 98, 'gold', 'Y', c=(x, -17), bevel=3) for x in (-22, -8)]+[pipe('p', bezier([(-8, 98, -17), (-8, 116, -17), (-8, 116, 20), (-8, 132, 26)], 14)+[(-8, 146, 30)], 1.5, 'gold')]+[pipe('p2', [(-8, 62, -17), (-8, 40, -19), (-8, -60, -19), (-8, -100, -19)]+bezier([(-8, -102, -19), (-8, -112, -19), (-8, -112, 20), (-8, -128, 26)], 12), 1.5, 'gold')])
for n, y in (('trim_bow', 116), ('trim_stern', -106)): join(n, [box('t', (-26, -2), (y-8, y+8), (-24, -9) if y > 0 else (-24, -9), 'magnet_s', 2)])
for i, y in enumerate((152, 196, -150, -196)): cyl(f'vent_{i}', 7, 0, 3, 'cut_face', bevel=1).location = (-14, y, 44 if abs(y) < 170 else 37)
sail = prism('sail', [(8*math.cos(t), 30*math.sin(t)) for t in [2*math.pi*i/40 for i in range(40)]], 40, 88, 'painted', 'Z'); boolean(sail, prism('i', [(6*math.cos(t), 27.5*math.sin(t)) for t in [2*math.pi*i/40 for i in range(40)]], 46, 85.5, 'dark_steel', 'Z')); shift(sail, y=62); cut_only(sail, x=(0, 900))
join('masts', [cyl('m', 1.6, 80, 122, 'steel', c=(-4, 70)), cyl('m', 1.2, 80, 112, 'steel', c=(-5, 58)), box('m', (-6, -2), (67, 73), (118, 124), 'dark_steel', 1)])
def plane(n, x, y, w, c): o = prism(n, [(c, 0), (0, 2.4), (-c, 0), (0, -2.4)], 0, w, 'accent'); o.location = (x, y, 0); return o
plane('plane_bow', -76, 130, 32, 13); plane('plane_stern', -62, -222, 40, 14)
join('rudder', [prism('r', [(-206, 24), (-222, 66), (-242, 66), (-248, 10)], -1.8, 1.8, 'accent'), prism('r2', [(-206, -24), (-222, -60), (-242, -60), (-248, -10)], -1.8, 1.8, 'accent')])
b = [cyl('h', 7, -278, -262, 'gold', 'Y', bevel=3)]
for i in range(7): q = obj('q', twist_blade(4, 32, 9, 15, 0, 0, .16, 7, 9), 'gold'); q.data.transform(Matrix.Rotation(math.radians(38), 4, 'Z')); q.data.transform(Matrix.Rotation(2*math.pi*i/7, 4, 'Y')); shift(q, y=-270); b.append(q)
join('propeller', b)
water('sea', [(-900, -760), (900, -760), (900, 0), (-900, 0)], -420, -110); box('seabed', (-420, 260), (-900, 900), (-800, -760), 'sand')
join('rocks', [shift(lathe('r', [(0, 0), (r*1.1, 0), (r, r*.5), (r*.55, r*.85), (0, r*.95)], 'gravel', 9), x, y, -762) for x, y, r in ((-160, -210, 60), (-240, -120, 40), (-190, 240, 74), (-120, 330, 34))])
out('submarine')

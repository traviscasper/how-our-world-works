"""Generic gravity toilet, sectioned. Y runs from the front of the bowl to the wall; the bend in the pipe holds the bowl water at z = 30. Water is stored as thin level slices."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
XB = -58; pipe_pts = [(0, -16, -40), (0, 2, -60)]+bezier([(0, 14, -72), (0, 44, -74), (0, 52, -30), (0, 58, 10)], 14)+bezier([(0, 62, 44), (0, 72, 48), (0, 98, 48), (0, 104, 20)], 14)+[(0, 108, -20), (0, 110, -80), (0, 110, -210)]
from shapely.geometry import Polygon, LineString, box as rect; from shapely.ops import unary_union
flat = [(p[1], p[2]) for p in pipe_pts]; pipe2 = LineString(flat).buffer(17, cap_style=2, join_style=1).simplify(.15)
cav2 = Polygon([(-138, 132), (36, 132), (30, 92), (18, 50), (6, 10), (4, -30), (-6, -58), (-22, -58), (-34, -40), (-58, 10), (-92, 60), (-126, 96)]); chan2 = LineString([(100, 170), (100, 122), (84, 112), (20, 112)]).buffer(8, cap_style=2, join_style=1).simplify(.15)
polys = lambda g: [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > .4]
slab = lambda n, q, x0, x1, m: prism(n, list(q.exterior.coords)[:-1], x0, x1, m, 'X')
body = prism('body', [(-156, 122), (-152, 98), (-118, 34), (-84, -30), (-66, -84), (-74, -138), (136, -138), (140, 60), (150, 118), (150, 134), (-150, 134)], -66, 0, 'white', 'X', 2)
hole = unary_union([cav2, pipe2, chan2, rect(-138, 128, 36, 150), rect(92, 120, 108, 150)])
for q in polys(hole): boolean(body, slab('h', q, XB, 40, 'white'))
body.name = 'body'; cut_only(body, x=(-.6, 900)); box('drain', (-40, 0), (84, 136), (-230, -138), 'dark_steel')
d = bpy.data.objects['drain']; boolean(d, box('i', (-34, 50), (93, 127), (-240, -130), 'dark_steel')); d.name = 'drain'
Z0, DZ = -92, 4; crest = 66 # water left of the crest is stored as thin level sheets just behind the cut, so the level can change
rise2 = pipe2.intersection(rect(30, -100, crest+12, 70)); bowl2 = unary_union([cav2, pipe2.intersection(rect(-60, -100, 34, 0))])
for side, g in (('l', bowl2.intersection(rect(-300, -100, 34, 140))), ('r', rise2.intersection(rect(34, -100, 300, 70)))):
    for k in range(56):
        z = Z0+DZ*k; ps = polys(g.intersection(rect(-300, z, 300, z+DZ+.02)))
        if ps: join(f'{side}_{k}', [slab('w', q, -2, -1.4, 'water') for q in ps])
join('fall', [slab('w', q, XB+2, -1, 'water') for q in polys(pipe2.intersection(rect(crest+12, -206, 200, 90)))])
tk = box('tank', (-66, 60), (54, 196), (142, 318), 'white', 6); boolean(tk, box('i', (-60, 54), (61, 189), (150, 330), 'white', 4)); boolean(tk, cyl('h', 17, 130, 160, 'white', c=(0, 100), n=40)); cut_only(tk, x=(0, 900)); box('lid', (-70, 4), (50, 200), (318, 330), 'white', 3)
box('tank_water', (-59, -1), (62, 188), (0, 100), 'water').location = (0, 0, 151); join('seat', [cyl('s', 21, -4, 0, 'gold', n=48), cyl('p', 17, -14, -4, 'gold', n=48)]).location = (0, 100, 156); boolean(bpy.data.objects['seat'], cyl('i', 14, -30, 10, 'gold', c=(0, 100), n=40)); bpy.data.objects['seat'].name = 'seat'
join('flap', [cyl('f', 20, 0, 5, 'cut_face', c=(0, -22), n=48, bevel=1.5), box('a', (-5, 5), (-10, 4), (1, 5), 'cut_face', 1), cyl('l', 2, 5, 10, 'gold', c=(0, -30), n=14)]).location = (0, 122, 157)
cyl('chain', .9, 0, 100, 'dark_steel', n=8); join('handle', [box('a', (-3, 3), (-58, 4), (-3, 3), 'steel', 1), cyl('p', 5, -70, 12, 'steel', 'X', c=(0, 0), n=20)]).location = (0, 146, 292); join('lever', [cyl('k', 7, -76, -66, 'steel', 'X', c=(146, 292), n=24), box('l', (-78, -72), (92, 148), (287, 297), 'steel', 2)])
join('fill', [cyl('p', 5, 150, 262, 'machined', c=(-20, 174), n=24), cyl('v', 10, 252, 274, 'accent', c=(-20, 174), n=28, bevel=1)]); join('float', [box('a', (-22, -18), (-66, 2), (-2, 2), 'steel', .6), ]).location = (0, 172, 262)
join('ball', [lathe('b', [(0, -17)]+[(17*math.cos(a), 17*math.sin(a)) for a in [math.pi*(k/18-.5) for k in range(1, 18)]]+[(0, 17)], 'gold', 32)]); box('floor', (-300, 200), (-420, 330), (-150, -138), 'sand', 1); box('wall', (-300, -110), (206, 214), (-138, 460), 'concrete'); out('toilet-siphon')

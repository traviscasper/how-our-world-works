"""Ground cut open to show a geyser's plumbing: a deep hot chamber, a side pocket, a narrow neck and a cone. Water is stored as thin level sheets so it can sink, refill and empty."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
from shapely.geometry import Polygon, Point, LineString, box as rect; from shapely.ops import unary_union
polys = lambda g: [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > .4]; slab = lambda n, q, x0, x1, m: prism(n, list(q.exterior.coords)[:-1], x0, x1, m, 'X')
pts = lambda P, r: LineString(P).buffer(r, join_style=1)
cave = unary_union([Polygon([(-44, -372), (30, -384), (62, -350), (54, -306), (22, -282), (-20, -286), (-52, -320)]).buffer(10), pts([(8, -300), (2, -230), (-10, -170)], 21), pts([(-10, -170), (-6, -120)], 15), pts([(-6, -124), (-4, -98)], 8), pts([(-4, -96), (4, -50), (0, 0)], 17), pts([(0, -10), (0, 27)], 12), Polygon([(30, -262), (84, -270), (112, -236), (96, -204), (58, -206), (10, -240)]).buffer(6)]).simplify(.4)
g = prism('ground', [(-300, 0), (-70, 0), (-34, 10), (-17, 27), (17, 27), (36, 9), (74, 0), (300, 0), (300, -420), (-300, -420)], -200, 0, 'cast_iron', 'X')
for q in polys(cave): boolean(g, slab('c', q, -26, 40, 'mud'))
g.name = 'ground'; cut_only(g, x=(-.5, 900), face='mud'); top = prism('grass', [(-300, .2), (-78, .2), (-78, 4), (-300, 4)], -200, 0, 'grass', 'X'); join('turf', [top, prism('g2', [(82, .2), (300, .2), (300, 4), (82, 4)], -200, 0, 'grass', 'X'), box('bk', (-200, -44), (-80, 84), (.2, 3.4), 'gravel')]+[shift(tree('t', x, y, 1.3), 0, 0, 3) for x, y in ((-160, -250), (-120, -190), (-170, -120), (-150, 150), (-110, 230), (-172, 270))])
join('magma', [prism('m', [(-300, -420), (300, -420), (300, -404), (160, -398), (60, -408), (-40, -402), (-170, -396), (-300, -406)], -198, 1.2, 'lamp', 'X')])
join('cracks', [pipe('c', [(-.6, a, -2), (-.6, a+s*18, -90), (-.6, a+s*6, -170), (-.6, a+s*60, -250), (-.6, b, c)], 2.2, 'water', 10) for a, s, b, c in ((-190, 1, -52, -330), (210, -1, 104, -232), (160, -1, 66, -330))])
for k in range(105): # z from -396 to +24
    z = -396+4*k; ps = polys(cave.intersection(rect(-300, z, 300, z+4.02)))
    if ps: join(f'w_{k}', [slab('w', q, -2.2, -1.5, 'water') for q in ps])
out('geyser')

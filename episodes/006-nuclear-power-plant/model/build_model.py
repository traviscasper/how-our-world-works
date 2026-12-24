"""Pressurised-water reactor plant as a cut-open row along +Y. Generic and not to scale: a teaching layout, not a design."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
HX = dict(x=(0, 900))
ct = hollow('containment', [(0, -40), (128, -40), (128, 200), (118, 246), (92, 284), (50, 310), (0, 319)], [(0, -30), (120, -30), (120, 199), (111, 242), (86, 278), (47, 302), (0, 311)], 'concrete', y=62, imat='white', n=96); cut_only(ct, **HX); box('ground', (-260, 60), (-140, 980), (-60, -41), 'grass', 2)
rv = hollow('vessel', [(0, -26), (20, -22), (36, -10), (40, 8), (40, 122), (36, 138), (20, 150), (0, 154)], [(0, -20), (17, -16), (31, -6), (34, 9), (34, 121), (30, 134), (18, 144), (0, 148)], 'machined'); cut_only(rv, **HX)
cw = lathe('core_water', [(0, -19), (17, -15), (30.6, -6), (33.6, 9), (33.6, 121), (29.6, 133), (18, 143), (0, 147)], 'water', 64); boolean(cw, box('c', (-1, 900), (-900, 900), (-900, 900), 'water')); cw.name = 'core_water'
rods = [cyl('f', 1.7, 6, 74, 'gold', c=(x, y), n=16) for y in range(-26, 27, 6) for x in (-3, -10, -17) if math.hypot(x, y) < 30]; join('fuel', rods+[box('g', (-22, -1), (-28, 28), (z, z+1.6), 'steel') for z in (5, 38, 73)])
join('control_rods', [cyl('c', 1.9, 76, 150, 'graphite', c=(-6, y), n=16) for y in range(-23, 24, 6)]+[box('b', (-9, -3), (-26, 26), (146, 150), 'dark_steel', 1)]+[cyl('d', 2.4, 150, 206, 'steel', c=(-6, y), n=16) for y in (-17, -5, 7, 19)])
join('drives', [cyl('d', 5, 156, 214, 'painted', c=(-10, y), n=24, bevel=1) for y in (-17, -5, 7, 19)])
sg = hollow('steam_generator', [(0, -6), (18, -2), (26, 10), (26, 128), (34, 146), (34, 206), (28, 222), (8, 230), (0, 230)], [(0, 0), (16, 3), (22, 11), (22, 129), (30, 147), (30, 204), (25, 217), (8, 224), (0, 224)], 'machined', y=128); cut_only(sg, **HX)
sw = lathe('w', [(0, 26), (21.7, 26), (21.7, 129), (29, 147), (29, 158), (0, 158)], 'water', 64); shift(sw, y=128); boolean(sw, box('c', (-1, 900), (-900, 900), (-900, 900), 'water')); sw.name = 'sg_water'
tb = [box('ts', (-22, -.5), (106.5, 149.5), (22, 26), 'steel'), box('dv', (-20, -.5), (127, 129), (2, 24), 'steel')]
for i, r in enumerate((5, 9, 13, 17)): tb.append(pipe('u', [(-4, 128-r, z) for z in (24, 60, 110)]+[(-4, 128-r*math.cos(a), 110+r*math.sin(a)) for a in [math.pi*k/14 for k in range(1, 14)]]+[(-4, 128+r, z) for z in (110, 60, 24)], 1.5, 'copper', 12))
join('u_tubes', tb)
pipe('hot_leg', [(-10, 36, 100), (-10, 52, 100)]+bezier([(-10, 60, 100), (-10, 88, 100), (-10, 70, 12), (-10, 108, 10)], 16), 6.5, 'cut_face'); pipe('cold_leg', bezier([(-10, 144, 8), (-10, 180, 0), (-10, 170, -20), (-10, 120, -20)], 14)+[(-10, 100, -20)]+bezier([(-10, 84, -20), (-10, 50, -20), (-10, 60, 84), (-10, 34, 84)], 16), 6.5, 'magnet_s')
join('pump', [cyl('p', 13, -31, -9, 'accent', c=(-14, 96), bevel=3), cyl('m', 8, -9, 16, 'painted', c=(-14, 96), bevel=2)])
pipe('steam_line', [(-10, 128, 228), (-10, 128, 240)]+bezier([(-10, 128, 244), (-10, 128, 262), (-10, 150, 262), (-10, 176, 230)], 12)+[(-10, 200, 200)]+bezier([(-10, 210, 190), (-10, 260, 170), (-10, 292, 200), (-10, 292, 128)], 16), 6, 'white'); pipe('feed_line', [(-24, 330, 8), (-24, 280, -8), (-24, 210, -8)]+bezier([(-24, 200, -8), (-24, 164, -8), (-24, 176, 70), (-24, 148, 70)], 14), 4.5, 'accent')
hall = box('hall', (-120, 60), (240, 500), (-41, 190), 'white', 2); boolean(hall, box('i', (-112, 90), (248, 492), (-30, 180), 'white')); cut_only(hall, **HX)
cas = along_y('casing', [(0, 276), (24, 276), (32, 300), (46, 392), (0, 392), (0, 386), (42, 386), (28, 302), (21, 281), (0, 281)], 'cast_aluminium', 80, (0, 100)); cut_only(cas, **HX)
bl = [cyl('sh', 5, 268, 470, 'steel', 'Y', c=(0, 100))]
for i in range(7):
    y = 292+14*i; R1 = 22+3.0*i
    for k in range(26): q = obj('q', twist_blade(8, R1, 5, 7, .9, .5, .12, 4), 'machined'); q.data.transform(Matrix.Rotation(2*math.pi*k/26, 4, 'Y')); shift(q, 0, y, 100); bl.append(q)
    bl.append(cyl('h', 9, y-4, y+4, 'forged', 'Y', c=(0, 100)))
r = join('rotor', bl); shift(r, z=-100); r.location = (0, 0, 100)
gn = along_y('generator', [(0, 412), (34, 412), (38, 418), (38, 470), (34, 476), (0, 476)], 'accent', 72, (0, 100)); gx = join('gen_base', [box('b', (-40, 34), (410, 478), (-30, 64), 'concrete', 2), box('b2', (-40, -4), (276, 396), (54, 60), 'dark_steel')])
cd = box('condenser', (-60, 40), (300, 396), (-28, 52), 'painted', 3); boolean(cd, box('i', (-54, 60), (306, 390), (-22, 80), 'dark_steel')); cut_only(cd, **HX); join('cond_tubes', [cyl('t', 2.4, 300, 396, 'copper', 'Y', c=(x, z), n=14) for x in (-6, -18, -30) for z in range(-4, 34, 8)]); water('cond_water', [(306.5, -21.5), (389.5, -21.5), (389.5, -10), (306.5, -10)], -53, -1)
pipe('cool_out', [(-20, 396, 24), (-20, 440, 24), (-20, 520, -20)]+bezier([(-20, 530, -26), (-20, 600, -30), (-20, 640, -30), (-20, 700, 20)], 14), 7, 'cut_face'); pipe('cool_in', [(-50, 396, 0), (-50, 440, -10), (-50, 540, -34), (-50, 640, -34)], 7, 'magnet_s')
tw = lathe('tower', [(118, -40), (104, 20), (84, 110), (76, 180), (78, 240), (84, 290), (80, 290), (74, 240), (72, 180), (80, 110), (100, 20), (113, -40), (118, -40)], 'concrete', 96); shift(tw, x=-60, y=760); cut_only(tw, x=(-60, 900)); join('tower_fill', [box('f', (-140, -62), (680, 840), (8+8*i, 12+8*i), 'painted') for i in range(3)]); water('tower_basin', [(652, -39), (868, -39), (868, -26), (652, -26)], -160, -62)
out('nuclear-power-plant')

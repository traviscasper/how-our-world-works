"""Generic light helicopter with a working rotor head. 1 unit = 2 cm. Nose is +X, rotor turns counter-clockwise from above. Blades, links and plates are separate so the page can drive them."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset()
win = lambda x, a: (36 < x < 106 and 6 < a < 174 and not (abs(x-63) < 3.2 and (a < 60 or a > 120))) or (-24 < x < 28 and (6 < a < 52 or 128 < a < 174))
loft('fuselage', [(118, 0, -10, 1, 1, 2), (110, 0, -8, 15, 13, 2.1), (90, 0, -2, 28, 25, 2.2), (60, 0, 5, 34, 35, 2.4), (20, 0, 7, 36, 39, 2.6), (-20, 0, 8, 34, 38, 2.6), (-55, 0, 12, 24, 27, 2.3), (-85, 0, 17, 12, 14, 2), (-130, 0, 21, 7.5, 8.5, 2), (-200, 0, 26, 4.6, 5.4, 2), (-226, 0, 28, 3.5, 4.4, 2)], 'accent', 48, win)
loft('cowling', [(46, 0, 42, 1, 1, 2), (36, 0, 46, 11, 8, 2.4), (10, 0, 49, 15, 11, 2.6), (-30, 0, 47, 14, 11, 2.6), (-58, 0, 38, 8, 7, 2), (-66, 0, 34, 1, 1, 2)], 'painted', 36)
join('fin', [prism('f', [(-206, 24), (-236, 78), (-250, 78), (-234, 24)], -1.6, 1.6, 'accent', 'Y', 1), prism('f2', [(-214, 28), (-232, 4), (-242, 4), (-234, 28)], -1.4, 1.4, 'accent', 'Y', 1), box('st', (-186, -168), (-38, 38), (24, 26), 'painted', .8)])
sk = []
for s in (-1, 1):
    sk.append(sweep('s', bezier([(92, s*42, -40), (84, s*42, -58), (70, s*42, -60), (-62, s*42, -60)], 24), circle(2.4, 12), 'dark_steel', up=Vector((0, 1, 0))))
    for x in (42, -30): sk.append(sweep('l', bezier([(x, s*14, -26), (x, s*28, -30), (x, s*38, -42), (x, s*42, -60)], 14), circle(2, 10), 'dark_steel', up=Vector((1, 0, 0))))
join('skids', sk)
Z = 92; cyl('mast', 4.6, 52, Z+8, 'steel'); cyl('gearbox_top', 11, 54, 62, 'cast_aluminium', bevel=1.5)
hb = [cyl('h', 9, Z-5, Z+6, 'forged', bevel=1.5), cyl('hc', 6, Z+6, Z+10, 'steel', bevel=1)]+[box('y', (0, 24), (-4.4, 4.4), (Z-3, Z+3), 'forged', 1) for _ in range(4)]
for i, o in enumerate(hb[2:]): o.data.transform(Matrix.Rotation(math.pi/2*i, 4, 'Z'))
join('hub', hb)
bl = obj('b', twist_blade(30, 232, 17, 15, 0, 0, thick=.10, n=8, camber=.02), 'white', 40); bl.data.transform(Matrix.Rotation(math.pi/2, 4, 'Y') @ Matrix.Rotation(math.pi/2, 4, 'Z'))  # span to +X, chord to Y
tip = box('tip', (222, 233), (-7.6, 7.6), (-.9, 1.3), 'cut_face'); grip = [cyl('g', 4.6, 14, 34, 'cast_aluminium', 'X', bevel=1), box('horn', (12, 18), (2, 24), (-1.8, 1.8), 'copper', .8), cyl('hj', 2.6, 21, 27, 'copper', 'Y', c=(15, 0), n=24)]
b0 = join('blade_0', [bl, tip]+grip); b0.location = (0, 0, Z)
for i in (1, 2, 3): c = bpy.data.objects.new(f'blade_{i}', b0.data); bpy.context.collection.objects.link(c); c.location = (0, 0, Z)
up = lathe('sw', [(7, -2), (29, -2), (30, -1), (30, 1), (29, 2), (7, 2), (7, -2)], 'machined', 72); lugs = []
for i in range(4): a = math.pi/2*i+math.atan2(24, 15); lugs.append(cyl('l', 2.4, -1, 4, 'copper', c=(28.3*math.cos(a), 28.3*math.sin(a)), n=20))
join('plate_spin', [up]+lugs).location = (0, 0, 72); lo = lathe('sl', [(7, -8), (24, -8), (25, -7), (25, -3), (7, -3), (7, -8)], 'forged', 72); join('plate_fixed', [lo]+[box('a', (22, 31), (-3, 3), (-7.4, -3.6), 'forged', .8)]).location = (0, 0, 72)
for i in range(4): cyl(f'link_{i}', 1.5, 0, 100, 'steel', n=16)
for i in range(3): join(f'actuator_{i}', [cyl('a', 3.2, 0, 62, 'cast_aluminium', n=24), cyl('a2', 1.8, 60, 100, 'steel', n=16)])
tr = [];
for i in range(2): t = obj('t', twist_blade(5, 34, 8, 7, .2, .12, thick=.1, n=4), 'white', 40); t.data.transform(Matrix.Rotation(math.pi/2, 4, 'Z')); t.data.transform(Matrix.Rotation(math.pi*i, 4, 'Y')); tr.append(t)
join('tail_rotor', tr+[cyl('th', 4.5, -3, 4, 'forged', 'Y', bevel=1)]).location = (-240, 8.5, 46); cyl('tail_hub', 2.4, 0, 8, 'steel', 'Y', c=(-240, 46))
export(os.path.join(R0, 'assets/models/helicopter.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/helicopter.glb'))//1024, 'KB')

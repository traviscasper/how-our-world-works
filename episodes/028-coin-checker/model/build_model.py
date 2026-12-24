"""Generic coin checker. A coin rolls along Y down a slope of 12 degrees, between light gates and a sensing coil, to a gate. A snack spiral stands to the right."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
SL = math.tan(math.radians(12)); R = 26; rz = lambda y: -SL*y
def slope(o): o.data.transform(Matrix.Rotation(math.radians(-12), 4, 'X')); return o
slope(join('back', [box('b', (-13, -8), (-250, 232), (-14, 96), 'painted', 2), box('r', (-8, 7), (-250, 170), (-14, -3), 'steel', 1)])); g = box('front', (7, 9), (-250, 232), (-14, 96), 'glass'); slope(g)
sl = box('slot', (-14, 16), (-292, -252), (30, 140), 'cast_aluminium', 3); boolean(sl, box('i', (-5, 5), (-300, -240), (52, 128), 'dark_steel', 1)); sl.name = 'slot'
for i, y in enumerate((-104, -44)):
    slope(join(f'gate_{i}', [cyl('a', 5, 9, 30, 'gold', 'X', c=(y, 20), n=24, bevel=1), cyl('b', 5, -34, -8, 'dark_steel', 'X', c=(y, 20), n=24, bevel=1)])); slope(cyl(f'beam_{i}', 1.3, -8, 9, 'accent', 'X', c=(y, 20), n=12))
co = []
for s in (-1, 1): x0 = 12 if s > 0 else -36; co += [turn('p', [(0, x0), (24, x0), (24, x0+22), (19, x0+22), (19, x0+8 if s > 0 else x0+8), (8, x0+8), (8, x0+22), (0, x0+22)], 'graphite', 'X', 48)]
o = join('core', co); shift(o, 0, 60, 24); slope(o); w = []
for k in range(4):
    for x in (24, -20): w.append(pipe('w', [(x+k*1.8, (10+0)*math.cos(a), 10*math.sin(a)) for a in [2*math.pi*i/40 for i in range(41)]], .8, 'copper', 8)); w.append(pipe('w', [(x+k*1.8, 15*math.cos(a), 15*math.sin(a)) for a in [2*math.pi*i/40 for i in range(41)]], .8, 'copper', 8))
o = join('coil', w); shift(o, 0, 60, 24); slope(o)
def coin(n, r, m, hole=0, rim=True):
    c = join(n, [cyl('c', r, -2.2, 2.2, m, 'X', c=(0, 0), n=80, bevel=.5)]+([turn('r', [(r-3, -3), (r, -3), (r, 3), (r-3, 3), (r-3, -3)], m, 'X', 80)] if rim else [])+([prism('st', [((13 if i % 2 == 0 else 5.6)*math.cos(math.pi*i/5+math.pi/2), (13 if i % 2 == 0 else 5.6)*math.sin(math.pi*i/5+math.pi/2)) for i in range(10)], 2, 3, m, 'X')] if rim else []))
    if hole: boolean(c, cyl('h', hole, -9, 9, m, 'X', c=(0, 0), n=48)); c.name = n
coin('coin', R, 'gold'); coin('fake', 22, 'machined', 8, False)
join('gate', [box('g', (-7, 7), (0, 62), (-3, 0), 'cut_face', 1), cyl('h', 3.4, -9, 9, 'forged', 'X', c=(0, -1.5), n=20)]).location = (0, 172, rz(172)-3); cyl('solenoid', 9, -34, -10, 'accent', 'X', c=(180, rz(180)-26), n=32, bevel=1)
join('box', [box('b', (-22, 22), (246, 330), (-190, -184), 'cast_aluminium', 1), box('c', (-22, -18), (246, 330), (-190, -120), 'cast_aluminium', 1), box('d', (-22, 22), (326, 330), (-190, -120), 'cast_aluminium', 1), box('e', (-22, 22), (246, 250), (-190, -120), 'cast_aluminium', 1)])
join('return', [prism('ch', [(168, -92), (173, -92), (176, -176), (120, -224), (60, -224), (60, -230), (124, -230), (182, -180), (236, -92), (240, -92), (186, -184), (181, -184)], -14, -10, 'steel', 'X'), box('t', (-14, 22), (40, 112), (-236, -230), 'steel', 1), box('t', (-14, 22), (36, 40), (-236, -206), 'steel', 1), box('t2', (18, 22), (40, 112), (-236, -216), 'steel', 1)])
join('chip', [box('p', (-16, -13), (-60, 70), (112, 168), 'grass', 1), box('i', (-13, -7), (-16, 26), (126, 154), 'silicon', 1)]+[box('l', (-13, -11), (-16+k*7, -13+k*7), (118, 126), 'gold') for k in range(6)]); slope(pipe('wire_0', [(-14, -104, 22), (-15, -104, 80), (-15, -40, 112)], 1.3, 'gold', 8)); slope(pipe('wire_1', [(-14, 60, 48), (-15, 60, 90), (-15, 30, 112)], 1.3, 'gold', 8))
sp = [(30*math.cos(t), 400+130*t/(2*math.pi*5), 30*math.sin(t)+10) for t in [2*math.pi*5*i/200 for i in range(201)]]; join('spiral', [shift(sweep('s', sp, circle(2.2, 10), 'steel', up=Vector((0, 1, 0))), 0, -400, -10)]).location = (0, 400, 10); join('shelf', [box('s', (-60, 50), (380, 540), (-26, -21), 'cast_aluminium', 1), box('b', (-64, -60), (372, 640), (-240, 120), 'painted', 2), box('f', (-60, 50), (540, 640), (-240, -234), 'cast_aluminium', 1)])
for i in range(4): join(f'snack_{i}', [box('b', (-22, 22), (-7, 7), (-20, 44), ('cut_face', 'accent', 'gold', 'cut_face')[i], 4), box('l', (-14, 14), (6.6, 7.6), (0, 24), 'white', 1)]).location = (0, 426+26*i, 0)
out('coin-checker')

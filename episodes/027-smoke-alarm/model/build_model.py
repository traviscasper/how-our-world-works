"""Generic photoelectric smoke alarm seen from below with its cover off. The disc faces the viewer (+X)."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
def P_(r, a): return (r*math.cos(math.radians(a)), r*math.sin(math.radians(a)))
bs = cyl('base', 190, -30, -16, 'white', 'X', c=(0, 0), n=120, bevel=4); rm = cyl('rim', 190, -18, 26, 'white', 'X', c=(0, 0), n=120, bevel=3); boolean(rm, cyl('i', 180, -40, 60, 'white', 'X', c=(0, 0), n=120)); boolean(rm, box('c', (18, 60), (-300, 300), (-300, 300), 'cut_face')); join('base', [bs, rm]); cyl('pcb', 168, -16, -12, 'grass', 'X', c=(0, 0), n=100)
cyl('floor', 96, -12, -8, 'dark_steel', 'X', c=(0, 14), n=96, bevel=1); fn = []
for k in range(26):
    a = 360*k/26
    if any(abs((a-c+180) % 360-180) < 13 for c in (180, 300)): continue
    q = [P_(94, a), P_(83, a+5), P_(80, a+15), P_(88, a+21)]; L_ = [(p[0], p[1]+14) for p in q]; fn.append(prism('f', L_+[(p[0]*.972, (p[1]-14)*.972+14) for p in L_[::-1]], -8, 26, 'dark_steel', 'X'))
join('fins', fn)
def holder(n, a, m, lens):   # barrel pointing at the chamber centre
    o = join(n, [cyl('b', 13, 62, 104, 'graphite', 'Y', c=(0, 0), n=40, bevel=1), cyl('l', 8, 59, 66, m, 'Y', c=(0, 0), n=32, bevel=2)]+[cyl('w', 1.4, 104, 126, 'gold', 'Y', c=(0, z), n=10) for z in (-4, 4)]); rot(o, a, 'X'); return shift(o, 9, 0, 14)
holder('led', 180, 'gold', 0); holder('sensor', 300, 'accent', 0)
hn = join('horn', [cyl('h', 40, -12, 14, 'dark_steel', 'X', c=(108, -96), n=64, bevel=3), cyl('d', 30, 14, 16, 'gold', 'X', c=(108, -96), n=48), cyl('c', 8, 15, 18, 'machined', 'X', c=(108, -96), n=24)])
join('battery', [box('b', (-10, 26), (-128, -28), (-150, -106), 'accent', 4), box('t', (-10, 26), (-28, -20), (-146, -110), 'steel', 2)]); join('parts', [box('ic', (-12, -6), (20, 60), (-128, -104), 'silicon', 1)]+[cyl('cp', 6, -12, 8, 'painted', 'X', c=(y, z), n=20) for y, z in ((38, -84), (58, -86), (132, 30), (136, 56))]+[box('r', (-12, -9), (y, y+10), (z, z+4), 'gold') for y, z in ((10, -140), (28, -144), (-140, 60), (-146, 40), (120, 84))])
join('trace', [pipe('t', [(-11, 58, -88), (-11, 58, -106)], 1.2, 'gold', 8), pipe('t2', [(-11, 44, -128), (-11, 60, -142), (-11, 90, -128)], 1.2, 'gold', 8)]); cv = lathe('cv', [(0, 0), (150, 0), (178, -14), (190, -40), (186, -40), (175, -18), (149, -4), (0, -4)], 'white', 120); rot(cv, 90, 'Y'); cv.name = 'cover'
gr = [rot(box('g', (-3, 6), (-3, 3), (70, 150), 'dark_steel', 1), 12*k, 'X') for k in range(30)]; o = join('cover_grille', gr); shift(cyl('button', 26, -2, 5, 'accent', 'X', c=(0, 0), n=48, bevel=2), 0, 0, 0)
out('smoke-alarm')

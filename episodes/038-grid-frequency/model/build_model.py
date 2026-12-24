"""Three generic power stations, each a spinning generator with a steam valve, joined by one power line to a city; plus solar panels and a battery."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(8); box('ground', (-520, 260), (-520, 520), (-20, 0), 'sand', 4)
for i, y in enumerate((-300, 0, 300)):
    x = -260+(40 if i == 1 else 0); st = [box('b', (x-60, x+20), (y-86, y+86), (0, 12), 'concrete', 2)]+[box('s', (x-50, x+10), sorted((y+s*70, y+s*58)), (12, 70), 'painted', 2) for s in (-1, 1)]; join(f'base_{i}', st)
    rg = turn('r', [(62, -26), (76, -26), (76, 12), (62, 12), (62, -26)], 'painted', 'X', 80); shift(rg, x, y, 92); rg.name = f'stator_{i}'; join(f'coils_{i}', [shift(rot(box('c', (-24, 13), (-6, 6), (58, 64), 'copper', 1), 30*k, 'X'), x, y, 92) for k in range(12)])
    ro = [cyl('d', 40, -22, 8, 'cast_aluminium', 'X', c=(0, 0), n=72, bevel=2), cyl('h', 9, -40, 20, 'machined', 'X', c=(0, 0), n=32, bevel=1)]+[rot(box('m', (-20, 9), (-11, 11), (38, 55), 'magnet_n' if k % 2 else 'magnet_s', 1), 90*k, 'X') for k in range(4)]+[box('mk', (8, 12), (-5, 5), (6, 54), 'cut_face', 1)]; join(f'rotor_{i}', ro).location = (x, y, 92)
    join(f'steam_{i}', [pipe('p', [(x-20, y-86, 210), (x-20, y-86, 120)], 10, 'steel', 24), pipe('p2', [(x-20, y-86, 120), (x-20, y-80, 104), (x-20, y-66, 96)], 10, 'steel', 24)]); join(f'wheel_{i}', [turn('w', [(17, -2), (20, -2), (20, 2), (17, 2), (17, -2)], 'cut_face', 'X', 40)]+[rot(box('k', (-1, 1), (-1.4, 1.4), (-18, 18), 'cut_face'), a, 'X') for a in (0, 90)]).location = (x+4, y-86, 160)
def pylon(x, y, h=150): return [pipe('l', [(x+a*16, y+b*16, 0), (x+a*3, y+b*3, h*.8), (x, y, h)], 1.8, 'steel', 8) for a in (-1, 1) for b in (-1, 1)]+[box('a', (x-2, x+2), (y-34, y+34), (z, z+3), 'steel') for z in (h*.8, h*.94)]
PY = [(-150, -400), (-150, -150), (-150, 150), (-150, 400)]; join('pylons', sum([pylon(*p) for p in PY], [])+pylon(-20, 0)); wr = []
for z, o in ((123, -30), (123, 30), (144, -30), (144, 30)):
    for a, b in zip(PY, PY[1:]): wr.append(pipe('w', [(a[0], a[1]+o+(b[1]-a[1])*u, z-22*4*u*(1-u)) for u in [k/12 for k in range(13)]], 1, 'dark_steel', 6))
join('wires', wr); ct = []
for k in range(12):
    r, c = divmod(k, 6); y = -270+c*92; x = 60+r*92; h = random.choice((60, 84, 110, 130)) if r == 0 else random.choice((40, 54, 70)); fl = max(2, h//16); join(f'block_{k}', [box('b', (x, x+58), (y, y+62), (0, h), 'white', 1)]); hh = h/(fl+.4)
    join(f'lit_{k}', [box('w', (x+57.8, x+58.8), (y+5+j*14, y+14+j*14), (hh*f+4, hh*f+hh-3), 'gold') for f in range(fl) for j in range(4)])
ps = []
for r in range(2):
    for c in range(4): q = rot(box('p', (-2, 0), (-34, 34), (-24, 24), 'accent', .5), -40, 'Y'); shift(q, 90+r*80, -150+c*84+20, 30); f = [q, box('l', (84+r*80, 88+r*80), (-152+c*84+20, -148+c*84+20), (0, 26), 'steel')]; ps += f
join('solar', ps); join('battery', [box('b', (70, 190), (230, 300), (0, 70), 'white', 4), box('s', (190, 192), (240, 290), (14, 56), 'grass', 1), box('i', (70, 190), (160, 206), (0, 40), 'painted', 4)]); out('grid-frequency')

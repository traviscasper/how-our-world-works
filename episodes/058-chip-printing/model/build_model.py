"""Three sets: a printer with mask, mirrors and wafer (z = 0), a magnified slice of silicon with its film (z = 1500), and the tin light source (z = 3000)."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
R = 130; ds = [(i, j) for i in range(-4, 5) for j in range(-4, 5) if math.hypot((abs(i)+.5)*24, (abs(j)+.5)*24) < R-4]; ds.sort(key=lambda p: (p[1], p[0]*(1 if p[1] % 2 == 0 else -1))); print('dies', len(ds))
join('wafer', [cyl('w', R, -3, 0, 'silicon', c=(0, 0), n=128, bevel=.6), cyl('f', R-1.5, 0, .8, 'oxide', c=(0, 0), n=128)]); 
for k, (i, j) in enumerate(ds): join(f'die_{k}', [box('d', (i*24-10.6, i*24+10.6), (j*24-10.6, j*24+10.6), (.8, 1.5), 'accent')]+[box('l', (i*24-9+q*4, i*24-7+q*4), (j*24-9, j*24+(9 if q % 2 else 2)), (1.5, 1.9), 'gold') for q in range(5)])
join('stage', [box('s', (-150, 150), (-150, 150), (-22, -4), 'cast_aluminium', 4)]); box('base', (-300, 260), (-330, 330), (-40, -26), 'painted', 3)
m = [box('m', (-46, 46), (-46, 46), (0, 7), 'graphite', 1.5)]+[box('l', (-34+q*16, -26+q*16), (-34, 34 if q % 2 else 8), (-1.2, 0), 'gold') for q in range(5)]; join('mask', m).location = (0, -60, 330)
def mir(n, r, p, rx): o = lathe(n, [(0, 0), (r*.5, r*.035), (r, r*.14), (r, -8), (0, -8)][::-1], 'gold', 56); rot(o, rx, 'X'); o.location = p; o.name = n; return o
mir('mirror_0', 40, (0, 60, 90), 14); mir('mirror_1', 34, (0, -10, 250), 180-6); mir('mirror_2', 30, (0, 70, 190), 40) if False else None; mir('lamp_mirror', 44, (0, -230, 200), -52)
join('mounts', [box('a', (-60, -50), (50, 70), (-26, 90), 'steel', 2), box('b', (-54, -20), (52, 68), (78, 84), 'steel', 1), box('c', (-60, -50), (-20, 0), (-26, 262), 'steel', 2), box('d', (-54, -16), (-18, -2), (256, 262), 'steel', 1), box('e', (-60, -50), (-240, -220), (-26, 200), 'steel', 2), box('f', (-60, -50), (-70, -50), (-26, 344), 'steel', 2), box('g', (-54, -40), (-68, -52), (336, 342), 'steel', 1)])
Z = 1500; box('sub', (-60, 0), (-200, 200), (Z-90, Z-34), 'silicon'); LN = [(-200, -150), (-110, -70), (-30, 10), (50, 90), (130, 200)]; GP = [(-150, -110), (-70, -30), (10, 50), (90, 130)]
join('ridge', [box('r', (-60, 0), g, (Z-34, Z), 'silicon') for g in LN]); 
for i, g in enumerate(GP): box(f'fill_{i}', (-60, 0), g, (0, 34), 'silicon').location = (0, 0, Z-34); box(f'soft_{i}', (-59.8, -.1), g, (0, 20), 'cable').location = (0, 0, Z)
join('film', [box('f', (-60, 0), g, (Z, Z+20), 'oxide') for g in LN]); join('shadow', [box('m', (-70, 10), g, (Z+150, Z+160), 'graphite') for g in LN])
Z = 3000; o = lathe('collector', [(18, -8), (18, 0), (70, 14), (120, 46), (124, 40), (72, 6), (18, -8)], 'gold', 72); rot(o, 90, 'Y'); shift(o, -130, 0, Z); o.name = 'collector'; join('nozzle', [cyl('n', 14, Z+170, Z+230, 'steel', c=(0, 0), n=40, bevel=2), lathe('t', [(3, Z+150), (14, Z+170), (0, Z+170)], 'copper', 32)]); join('catch', [cyl('c', 18, Z-210, Z-160, 'dark_steel', c=(0, 0), n=40, bevel=2)]); out('chip-printing')

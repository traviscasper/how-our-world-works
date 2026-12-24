"""Two sets: a scanner cut lengthwise with a person inside (z = 0), and a field of 36 tiny magnets in three tissues (z = 1200). A leg slice for the picture is drawn in the film."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
def ring(n, r0, r1, y0, y1, m): o = along_y(n, [(r0, y0), (r1, y0), (r1, y1), (r0, y1), (r0, y0)], m, 96); return cut_only(o, x=(0, 900))
Ls = 128
sh = along_y('shell', [(64, -Ls), (70, -Ls-8), (150, -Ls-8), (160, -Ls+4), (160, Ls-4), (150, Ls+8), (70, Ls+8), (64, Ls), (64, Ls-6), (72, Ls), (146, Ls), (152, Ls-6), (152, -Ls+6), (146, -Ls), (72, -Ls), (64, -Ls+6), (64, -Ls)], 'white', 96); cut_only(sh, x=(0, 900))
ring('liner', 62, 65, -Ls, Ls, 'white')
cs = [ring('c', 108, 134, y-w, y+w, 'copper') for y, w in ((-100, 13), (-56, 10), (-18, 8), (18, 8), (56, 10), (100, 13))]; join('magnet', cs)
join('gradient', [ring('g', 88, 94, y-5, y+5, 'gold') for y in range(-96, 97, 24)]); join('radio', [ring('r', 74, 78, y-4, y+4, 'accent') for y in (-60, -36, -12, 12, 36, 60)])
box('table', (-30, 30), (-330, 100), (-40, -32), 'painted', 3); join('stand', [box('s', (-24, 24), (-320, -190), (-190, -40), 'white', 5)]); box('floor', (-260, 220), (-420, 300), (-200, -190), 'concrete', 2)
Z = -20; S = lambda n, pts, rx, rz, m: loft(n, pts, m, 28)
def limb(p0, p1, r0, r1, m): return pipe('l', [p0, p1], (r0+r1)/2, m, 20)
sph = lambda r, x, y, z, m, sy=1.0: shift(lathe('s', [(0, -r)]+[(r*math.cos(a), r*math.sin(a)) for a in [math.radians(k) for k in range(-75, 90, 15)]]+[(0, r)], m, 28), x, y, z)
body = [sph(11, 0, 44, Z+4, 'insulation'), limb((0, 26, Z+1), (0, 36, Z+2), 5, 5, 'insulation')]+[shift(rot(lathe('t', [(0, -38), (11, -36), (13, -14), (14, 8), (15, 24), (10, 34), (0, 36)], 'accent', 32), -90, 'X'), 0, -8, Z)]+[limb((s*7, -44, Z), (s*8, -128, Z-3), 6, 6, 'graphite') for s in (-1, 1)]+[sph(7, s*8, -130, Z-1, 'white') for s in (-1, 1)]+[limb((s*17, 20, Z), (s*19, -36, Z-5), 4, 4, 'accent') for s in (-1, 1)]+[sph(4.6, s*19, -40, Z-5, 'insulation') for s in (-1, 1)]+[box('pil', (-13, 13), (34, 58), (-32, -27), 'white', 2)]
join('person', body)
for i in range(36): join(f'spin_{i}', [cyl('a', 5, 0, 50, 'magnet_s', n=20), cyl('b', 5, 50, 66, 'magnet_n', n=20), lathe('t', [(0, 66), (12, 66), (0, 100)], 'magnet_n', 24)])
for t, m in enumerate(('gold', 'cable', 'accent')): box(f'tissue_{t}', (-60, -52), (-230+t*156, -82+t*156), (1010, 1390), m, 4)
out('mri-scanner')

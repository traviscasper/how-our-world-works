"""Generic noise-cancelling headphone cup on a mannequin head, sectioned. Y points out of the ear; noise arrives from +Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
CX = dict(x=(0, 900))
hd = shift(lathe('head', [(0, -300)]+[(210*math.cos(a), 300*math.sin(a)) for a in [math.pi*(k/40-.5) for k in range(1, 40)]]+[(0, 300)], 'white', 80), 0, -203, 30)
boolean(hd, box('nk', (-400, 400), (-600, 200), (-500, -190), 'white')); boolean(hd, cyl('cn', 10, -78, 60, 'cast_aluminium', 'Y', c=(0, 0), n=36)); cut_only(hd, face='concrete', **CX)
ear = along_y('ear', [(11, -4), (16, -3), (22, 3), (36, 8), (46, 20), (50, 24), (53, 20), (47, 6), (34, -6), (11, -10), (11, -4)], 'sand', 64); ear.data.transform(Matrix.Diagonal((.72, 1, 1.18, 1))); cut_only(ear, x=(1.5, 900))
along_y('eardrum', [(0, -74), (10, -76), (10, -74.5), (0, -72.5)], 'cut_face', 32)
cut_only(along_y('cushion', [(94+20*math.cos(a), 24+22*math.sin(a)) for a in [math.pi*2*k/40 for k in range(41)]], 'rubber', 96), **CX)
s = along_y('shell', [(0, 46), (112, 46), (116, 50), (116, 84), (106, 112), (84, 126), (0, 130)], 'painted', 96); boolean(s, along_y('in', [(0, 54), (108, 54), (108, 82), (99, 106), (80, 118), (0, 122)], 'dark_steel', 96)); boolean(s, cyl('op', 56, 30, 60, 'dark_steel', 'Y', c=(0, 0), n=96)); cut_only(s, **CX)
cut_only(along_y('driver', [(54, 47), (50, 47), (30, 58), (12, 64), (0, 62), (0, 65), (12, 67), (30, 61), (49, 50), (54, 50), (54, 47)], 'accent', 80), **CX)
mg = cyl('magnet', 34, 72, 92, 'gold', 'Y', c=(0, 0), n=64, bevel=1); cut_only(mg, face='forged', **CX); fr = cyl('frame', 57, 50, 72, 'steel', 'Y', c=(0, 0), n=80); boolean(fr, along_y('fi', [(0, 40), (54, 40), (54, 56), (36, 69), (0, 69)], 'dark_steel', 80)); cut_only(fr, face='forged', **CX)
join('mic', [cyl('m', 9, 108, 121, 'gold', 'Y', c=(0, 58), n=40, bevel=1), cyl('n', 3.6, 120, 131, 'gold', 'Y', c=(0, 58), n=24)])
join('chip', [box('pcb', (-30, 2), (98, 102), (-70, -14), 'grass', .5), box('ic', (-22, 6), (92, 98), (-58, -28), 'silicon', .8)]+[box('p', (-22, 4), (96, 98.6), (z-1, z+1), 'gold') for z in range(-62, -22, 5)])
pipe('wire_a', [(4, 108, 50), (4, 102, 30), (4, 100, 0), (4, 100, -14)], 1.8, 'gold', 10); pipe('wire_b', [(4, 92, -44), (4, 78, -46), (4, 66, -40), (4, 58, -30)], 1.8, 'copper', 10)
pts = [(0, 84, 112), (0, 86, 150)]+bezier([(0, 86, 180), (0, 84, 350), (0, -20, 420), (0, -203, 424)], 26)+bezier([(0, -203, 424), (0, -330, 422), (0, -400, 400), (0, -470, 330)], 12)[1:]
sweep('band', pts, [(18*math.cos(a), 7*math.sin(a)) for a in [math.pi*2*k/24 for k in range(24)]], 'painted')
out('noise-canceling-headphones')

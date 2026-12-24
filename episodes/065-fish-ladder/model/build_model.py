"""A dam with a pool-and-step fish ladder in front, cut open along the pools. Eight pools climb from the river to the lake."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
N, Y0, LEN, RISE, W = 8, -230, 44, 20, -84
box('bed', (-420, 0), (-470, 420), (-96, -70), 'sand', 2); box('bank', (-420, 0), (160, 420), (-70, -40), 'mud', 1)
box('river', (-419, -1), (-469, Y0-2), (-70, 0), 'water'); box('river_b', (-419, W-13), (Y0-2, 119), (-70, 0), 'water'); box('lake', (-419, -1), (161, 419), (-40, 160), 'water')
dm = prism('dam', [(120, -70), (160, -70), (160, 190), (138, 190), (132, 150)], -420, W-12, 'concrete', 'X'); join('dam_top', [box('r', (-420, W-12), (136, 162), (190, 194), 'white')]+[box('p', (x-1.5, x+1.5), (y-1, y+1), (194, 208), 'steel') for x in range(-410, W-14, 36) for y in (139, 159)]+[box('h', (-420, W-12), (y-1, y+1), (207, 209), 'steel') for y in (139, 159)])
fl = []; wl = []
for i in range(N):
    y0 = Y0+i*LEN; z = (i+1)*RISE; fl.append(box('f', (W, 0), (y0, y0+LEN+(.1 if i < N-1 else 28)), (-70, z-34), 'concrete')); wl.append(box('w', (W, .8), (y0-3, y0+3), (-70, z-3), 'cut_face')); box(f'pool_{i}', (-7, -1), (y0+3, y0+LEN-3 if i < N-1 else 160), (z-34, z), 'water')
join('floors', fl); join('weirs', wl); b = [prism('bw', [(Y0-3, -70), (160, -70), (160, 176), (Y0+N*LEN-8, 176), (Y0-3, 26)], W-12, W, 'concrete', 'X')]; join('side', b)
join('turf', [box('g', (-420, -300), (-470, -240), (-70, 6), 'grass', 3)]+[tree('t', x, y) for x, y in ((-330, -440), (-390, -400), (-350, -350), (-400, -290))]); [None for _ in ()]
for k in range(4):
    st = [(-26, 0, 0, 1.2, 2.6), (-16, 0, 0, 3, 5.4), (-2, 0, 0, 4.6, 8), (12, 0, 0, 4.2, 7), (22, 0, -.6, 2.4, 3.8), (27, 0, -1, .6, 1)]
    bd = []
    for a, c in zip(st, st[1:]): pass
    prof = [(27, -1), (22, 3.4), (12, 6.6), (-2, 8), (-16, 5.6), (-26, 2.4), (-26, -2.4), (-16, -5.2), (-2, -8), (12, -7.2), (22, -4.4)]
    bd = [lathe('b', [(0, -26), (1.6, -26), (4, -16), (6.4, -4), (6.2, 8), (4, 19), (0, 27)], 'cable', 28)]; rot(bd[0], -90, 'X'); bd[0].data.transform(Matrix.Diagonal((.62, 1, 1.18, 1)))
    join(f'fish_{k}', bd+[prism('d', [(-6, 6), (6, 6), (2, 12), (-5, 11)], -.6, .6, 'cable', 'X'), prism('v', [(-10, -5), (-2, -6.4), (-8, -11)], -.6, .6, 'cable', 'X')]+[cyl('e', 1.1, *sorted((s*2.6, s*3.2)), 'graphite', 'X', c=(19, 1.6), n=14) for s in (-1, 1)]); join(f'tail_{k}', [prism('t', [(3, 1.8), (-7, 8), (-4.4, 0), (-7, -8), (3, -1.8)], -.8, .8, 'cable', 'X')])
out('fish-ladder')

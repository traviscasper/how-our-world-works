"""Four sections of track in a tunnel cut open, with a battery at one end of each section and a signal at the other, and two trains."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random
B = [-440, -220, 0, 220, 440]; box('bed', (-70, 60), (-460, 460), (-16, -5), 'concrete', 2); join('ties', [box('t', (-24, 24), (y-3, y+3), (-5, -1), 'mud') for y in range(-448, 450, 14)])
def rail(x, y0, y1): return [box('r', (x-2.6, x+2.6), (y0, y1), (-1, .6), 'steel'), box('w', (x-.8, x+.8), (y0, y1), (.6, 4), 'steel'), box('h', (x-1.8, x+1.8), (y0, y1), (4, 6.4), 'steel')]
for i in range(4):
    if i == 1: join('rails_1', rail(-14, B[1]+2, B[2]-2)+rail(14, B[1]+2, -128)+rail(14, -100, B[2]-2)); join('piece', [shift(o, 0, 114, 0) for o in rail(14, -128, -100)]).location = (0, -114, 0)
    else: join(f'rails_{i}', rail(-14, B[i]+2, B[i+1]-2)+rail(14, B[i]+2, B[i+1]-2))
join('gaps', [box('g', (x-3, x+3), (y-2, y+2), (-1, 6.6), 'cut_face') for y in B[1:-1] for x in (-14, 14)])
join('wall', [box('w', (-84, -70), (-460, 460), (-16, 118), 'cast_aluminium', 1), box('c', (-84, 40), (-460, 460), (118, 128), 'cut_face', 1)]+[box('rib', (-70, -64), (y-4, y+4), (-5, 118), 'concrete') for y in range(-440, 441, 110)]+[cyl('cb', 2, -460, 460, 'graphite', 'Y', c=(-66, 92-7*k), n=12) for k in range(3)])
for i in range(4): # signal stands at the entrance of section i, trains run toward +Y
    y = B[i]+8; join(f'post_{i}', [cyl('p', 2, -5, 58, 'steel', c=(36, y), n=16), box('h', (32, 41), (y-8, y+8), (54, 90), 'graphite', 2), box('r', (30, 44), (y-9, y+9), (-5, 12), 'painted', 2)]+[pipe('w', [(36, y, 2), (24, y, 0), (14, y, 1)], .8, 'copper', 8), pipe('w2', [(36, y+3, -3), (0, y+3, -4), (-14, y+3, 0)], .8, 'copper', 8)])
    for k, z, m in (('red', 80, 'magnet_n'), ('green', 64, 'grass')): cyl(f'{k}_{i}', 5.4, 41, 43, m, 'X', c=(y, z), n=32)
    y = B[i+1]-12; join(f'battery_{i}', [box('b', (30, 46), (y-7, y+7), (-5, 11), 'gold', 2), pipe('w', [(36, y, 2), (24, y, 0), (14, y, 1)], .8, 'copper', 8), pipe('w2', [(36, y-3, -3), (0, y-3, -4), (-14, y-3, 0)], .8, 'copper', 8)])
def train(n, m):
    ps = []
    for c in range(2):
        y = -c*76; f = c == 0; ps += [prism('b', [(y-72, 14), (y, 14), (y, 40 if f else 62), (y-(8 if f else 0), 62), (y-72, 62)], -20, 20, m, 'X', 3)]+[box('w', sorted((s*19.8, s*20.6)), (y-66+k*15, y-55+k*15), (36, 52), 'glass_dark') for s in (-1, 1) for k in range(4)]+[box('st', sorted((s*19.8, s*20.4)), (y-71, y-2), (24, 28), 'white') for s in (-1, 1)]+[cyl('wh', 7.5, *sorted((s*11, s*17)), 'machined', 'X', c=(yy, 13.9), n=28, bevel=.6) for s in (-1, 1) for yy in (y-60, y-46, y-26, y-12)]+[cyl('ax', 1.6, -14, 14, 'steel', 'X', c=(yy, 13.9), n=12) for yy in (y-60, y-46, y-26, y-12)]
        if f: ps += [box('gl', (-14, 14), (y-3.4, y+.6), (42, 55), 'glass_dark')]+[box('l', sorted((s*9, s*14)), (y-.4, y+1), (22, 26), 'lamp') for s in (-1, 1)]
    return join(n, ps)
train('train_a', 'accent'); train('train_b', 'gold'); out('subway-spacing')

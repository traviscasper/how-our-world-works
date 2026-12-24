"""Generic steel girder bridge in 24 pieces so it can stretch and bend, with a fixed bearing, sliding bearings and a finger joint at the right end. The road runs along Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(3); L = 800; N = 24; P = L/N
for i in range(N): join(f'seg_{i}', [box('d', (-46, 46), (-P/2-.1, P/2+.1), (0, 8), 'concrete', .2), box('r', (-40, 40), (-P/2-.1, P/2+.1), (8, 9.4), 'graphite'), box('l', (-1.4, 1.4), (-9, 9), (9.4, 9.9), 'white')]+[box('c', sorted((s*46, s*42)), (-P/2-.1, P/2+.1), (8, 18), 'concrete', .4) for s in (-1,)]+[box('w', (x-1.6, x+1.6), (-P/2-.1, P/2+.1), (-34, 0), 'cut_face') for x in (-30, 0, 30)]+[box('f', (x-8, x+8), (-P/2-.1, P/2+.1), (-38, -34), 'cut_face') for x in (-30, 0, 30)]+[box('s', (x+1.6, x+6), (-1, 1), (-34, 0), 'cut_face') for x in (30,)])
def pier(n, y): return join(n, [box('c', (-52, 52), (y-14, y+14), (-66, -50), 'concrete', 2)]+[box('p', (x-11, x+11), (y-11, y+11), (-260, -66), 'concrete', 2) for x in (-28, 28)])
pier('pier_0', -135); pier('pier_1', 135)
for i, y in enumerate((-392, -135, 135, 392)): join(f'plate_{i}', [box('b', (x-11, x+11), (y-11, y+11), (-50, -46), 'machined' if i else 'forged', .6) for x in (-30, 0, 30)])
join('fixed', [prism('k', [(-402, -46), (-382, -46), (-388, -38), (-396, -38)], x-9, x+9, 'accent', 'X', .5) for x in (-30, 0, 30)])
for i, y in enumerate((-135, 135, 392)): join(f'slider_{i}', [box('s', (x-8, x+8), (-8, 8), (-46, -38), 'gold', 1) for x in (-30, 0, 30)]).location = (0, y, 0)
join('abut', [box('l', (-60, 60), (-560, -412), (-260, 8), 'concrete', 1), box('ls', (-60, 60), (-420, -376), (-260, -50), 'concrete', 1), box('r', (-60, 60), (466, 640), (-260, 8), 'concrete', 1), box('rs', (-60, 60), (374, 470), (-260, -50), 'concrete', 1), box('rl', (-40, 40), (-560, -412), (8, 9.4), 'graphite'), box('rr', (-40, 40), (462, 640), (8, 9.4), 'graphite')])
box('joint_l', (-40, 40), (-412, -400), (8, 9.6), 'steel')
def comb(n, y0, d, m, off): return join(n, [box('b', (-42, 42), sorted((0, -d*12)), (4, 10), m, .3)]+[prism('t', [(x-2.7, 0), (x+2.7, 0), (x+1.9, d*30), (x-1.9, d*30)], 6.4, 10, m, 'Z', .2) for x in [-38+off+k*12.2 for k in range(7)]])
comb('finger_a', 0, 1, 'cut_face', 0).location = (0, 400, 0); comb('finger_b', 0, -1, 'machined', 6.1).location = (0, 452, 0)
box('water', (-700, 300), (-376, 374), (-262, -230), 'water'); box('bed', (-700, 300), (-1400, 1500), (-300, -260), 'sand'); join('banks', [box('b', (-700, 300), (-1400, -470), (-262, -6), 'grass', 6), box('b', (-700, 300), (480, 1500), (-262, -6), 'grass', 6)]+[tree('t', random.uniform(-650, -110), s*random.uniform(540, 1300), 1.4) for s in (-1, 1) for _ in range(14)])
for n, m in (('car_a', 'accent'), ('car_b', 'gold')): mini_car(n, m)
out('bridge-joint')

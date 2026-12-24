"""A runway with two antennas and a generic airliner. The beams are made of dots in the film."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(6)
box('ground', (-420, 420), (-700, 420), (-14, 0), 'grass', 3); box('runway', (-26, 26), (0, 330), (0, .8), 'graphite')
join('marks', [box('c', (-1, 1), (y, y+14), (.8, 1.2), 'white') for y in range(40, 320, 26)]+[box('t', (x-1.6, x+1.6), (6, 26), (.8, 1.2), 'white') for x in (-20, -14.5, -9, 9, 14.5, 20)]+[box('e', (x-.6, x+.6), (2, 328), (.8, 1.1), 'white') for x in (-24.5, 24.5)])
join('lights', [cyl('l', 1.5, 0, 3, 'lamp', c=(x, y), n=12) for y in range(-150, -5, 18) for x in (-10, -5, 0, 5, 10)]+[cyl('l', 1.3, 0, 2.6, 'lamp', c=(x, y), n=12) for y in range(4, 330, 24) for x in (-29, 29)])
join('array', [box('b', (x-1, x+1), (356, 358), (0, 15), 'cut_face') for x in range(-33, 34, 6)]+[box('r', (-34, 34), (358, 360), (6, 8), 'steel'), box('r', (-34, 34), (358, 360), (12, 14), 'steel')]+[box('h', (44, 62), (352, 366), (0, 10), 'white', 1)])
join('glide', [cyl('m', 1.4, 0, 46, 'cut_face', c=(48, 60), n=16)]+[box('d', (42, 54), (57, 59), (z, z+4), 'gold') for z in (12, 26, 40)]+[box('h', (54, 66), (54, 68), (0, 10), 'white', 1)])
join('trees', [tree('t', x, y, random.uniform(.6, 1)) for x, y in [(random.choice((-1, 1))*random.uniform(90, 400), random.uniform(-680, 400)) for _ in range(46)]])
# airliner, nose toward +Y, about 60 long
fu = lathe('f', [(0, -30), (1.2, -29), (2.6, -20), (3.4, -12), (3.5, 16), (3.1, 23), (2, 27.6), (0, 29.6)], 'white', 40); rot(fu, -90, 'X')
wing = [prism('w', [(s*3, 5), (s*3, -5), (s*30, -14), (s*30, -10.5)][::(1 if s > 0 else -1)], -1.4, -.5, 'cast_aluminium', 'Z') for s in (-1, 1)]; tail = [prism('h', [(s*1, -22), (s*1, -28), (s*11, -31), (s*11, -28.6)][::(1 if s > 0 else -1)], 1, 1.6, 'cast_aluminium', 'Z') for s in (-1, 1)]+[prism('v', [(-19, 2.6), (-28.4, 2.6), (-32, 14), (-28.6, 14)], -.5, .5, 'accent', 'X')]
eng = [cyl('e', 1.9, -3.4, 4.6, 'painted', 'Y', c=(s*11, -3.4), n=28, bevel=.3) for s in (-1, 1)]; win_ = [box('w', sorted((s*3.3, s*3.55)), (y, y+.9), (.5, 1.7), 'glass_dark') for s in (-1, 1) for y in range(-14, 20, 2)]+[prism('c', [(23, 1.1), (26, .9), (24.6, 2.3), (22.6, 2.7)], -1.7, 1.7, 'glass_dark', 'X')]
gear = [cyl('g', 1.2, *sorted((s*3, s*4.4)), 'rubber', 'X', c=(-3, -7.2), n=20) for s in (-1, 1)]+[box('l', sorted((s*3.4, s*3.9)), (-3.3, -2.7), (-7, -1.6), 'steel') for s in (-1, 1)]+[cyl('g', .9, -.6, .6, 'rubber', 'X', c=(20, -7.4), n=20), box('l', (-.25, .25), (19.7, 20.3), (-7, -2.6), 'steel')]
join('plane', [fu]+wing+tail+eng+win_+gear); out('blind-landing')

"""Three separate sets: the cable on the seabed with its amplifier tube (z = 0), one glass fiber cut open (z = 1500), and the cable peeled back layer by layer (z = 3000)."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
box('seabed', (-500, 160), (-900, 900), (-40, 0), 'sand', 6); random.seed(6)
join('rocks', [shift(lathe('r', [(0, 0), (r, 0), (r*.8, r*.45), (r*.35, r*.7), (0, r*.72)], 'concrete', 9), random.uniform(-440, -60), random.uniform(-800, 800), -2) for r in [random.uniform(10, 42) for _ in range(26)]])
cyl('line', 9, -900, 900, 'graphite', 'Y', c=(0, 10), n=36); lp = [(0, -92), (9, -92), (13, -70), (27, -56), (29, 56), (13, 70), (9, 92), (0, 92)]
rp = along_y('repeater', lp, 'gold', 64); shift(rp, 0, 0, 27); rp.name = 'repeater'
join('bands', [shift(along_y('b', [(27.5, y-3), (31, y-3), (31, y+3), (27.5, y+3), (27.5, y-3)], 'steel', 64), 0, 0, 27) for y in (-44, -15, 15, 44)])
Z = 1500; L_ = 420
def tube(n, r0, r1, m, y0=-L_, y1=L_, z=Z): return shift(along_y(n, [(r0, y0), (r1, y0), (r1, y1), (r0, y1), (r0, y0)], m, 80), 0, 0, z)
c = tube('clad', 20, 74, 'oxide'); cut_only(c, x=(0, 900)); k = shift(along_y('core', [(0, -L_), (19.6, -L_), (19.6, L_), (0, L_)], 'glass', 64), 0, 0, Z); cut_only(k, face='glass', x=(0, 900))
join('laser', [box('l', (-34, 34), (-L_-130, -L_-22), (Z-34, Z+34), 'dark_steel', 6), cyl('n', 15, -L_-24, -L_-4, 'copper', 'Y', c=(0, Z), n=40)])
Z = 3000
def layer(n, r0, r1, m, y1): return tube(n, r0, r1, m, -520, y1, Z)
layer('l_plastic', 74, 92, 'graphite', -150); join('l_steel', [cyl('w', 9.6, -520, -20, 'steel', 'Y', c=(63.5*math.cos(a), Z+63.5*math.sin(a)), n=18) for a in [2*math.pi*i/20 for i in range(20)]]); layer('l_copper', 42, 53, 'copper', 110); layer('l_gel', 25, 42, 'white', 220)
join('l_fiber', [cyl('f', 4.4, -520, 330, ('accent', 'gold', 'cut_face', 'magnet_s', 'grass', 'white')[i], 'Y', c=(12*math.cos(i*math.pi/3), Z+12*math.sin(i*math.pi/3)), n=16) for i in range(6)]); out('ocean-fiber')

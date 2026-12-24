"""Generic ballpoint tip, sectioned. The ball has radius 60 and its centre is at the origin; the paper is at z = -60."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
CX = dict(x=(0, 900)); A = lambda r, a0, a1, n: [(r*math.cos(math.radians(a0+(a1-a0)*i/n)), r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
s = lathe('socket', A(62.5, -24, 50, 16)+[(22, 62), (22, 150), (56, 190), (56, 420), (78, 420), (78, 200), (74, 170), (63, -28)]+[A(62.5, -24, 50, 16)[0]], 'gold', 96); cut_only(s, **CX)
b = lathe('barrel', [(78, 230), (92, 230), (110, 330), (118, 420), (118, 760), (78, 760), (78, 230)], 'painted', 96); cut_only(b, **CX)
ink = lathe('ink', [(0, 61.4)]+A(61.4, 50, 89, 12)[::-1][1:]+[(21.6, 62.5), (21.6, 150), (55.6, 190), (55.6, 680), (0, 680)], 'graphite', 72); boolean(ink, box('c', (0, 200), (-200, 200), (-200, 900), 'graphite')); ink.name = 'ink'
o = lathe('ball', [(0, -60)]+[(60*math.cos(a), 60*math.sin(a)) for a in [math.pi*(k/36-.5) for k in range(1, 36)]]+[(0, 60)], 'machined', 96)
box('paper', (-420, 420), (-900, 900), (-68, -60), 'white'); box('trail', (-17, 17), (-100, 0), (-60, -58.8), 'graphite').location = (0, 0, 0); box('desk', (-420, 420), (-900, 900), (-96, -68), 'sand')
box('ruled', (-420, 420), (-1, 1), (-60, -59.7), 'accent'); bpy.data.objects.remove(bpy.data.objects['ruled']); out('ballpoint-pen')

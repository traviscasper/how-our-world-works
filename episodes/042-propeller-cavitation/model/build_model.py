"""Ship stern with a five-bladed propeller, plus an enlarged blade-surface sample with one collapsing bubble (at y = 900). Water flows toward -Y. Generic."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
S = [(520, 0, 40, 96, 92, 4), (330, 0, 40, 94, 92, 4), (200, 0, 44, 76, 86, 3), (110, 0, 58, 40, 62, 2.4), (52, 0, 62, 17, 44, 2), (24, 0, 66, 7, 34, 2)]
h = loft('hull', [(x, y, z, w, hh, e) for x, y, z, w, hh, e in S], 'painted', 56); h.data.transform(Matrix.Rotation(math.pi/2, 4, 'Z')); boolean(h, box('t', (-300, 300), (-100, 900), (98, 400), 'machined')); h.name = 'hull'
bs = along_y('tube', [(0, 20), (15, 20), (19, 60), (26, 130), (0, 130)], 'painted', 48); bs.name = 'tube'; join('rudder', [prism('r', [(-58, -88), (-108, -88), (-112, 96), (-52, 96)], -5, 5, 'machined', 'X', 2), cyl('st', 6, 90, 128, 'steel', c=(0, -74), n=24)])
bl = [along_y('hub', [(0, -30), (6, -28), (13, -18), (17, -4), (17, 20), (0, 20)], 'gold', 48)]
def blade():
    bm = bmesh.new(); R = []; n, m = 16, 14
    for i in range(n):
        u = i/(n-1); r = 12+74*u; c = 58*math.sqrt(max(.02, 1-u**3.2))*(.52+.62*u); pit = math.atan2(108, 2*math.pi*r*.62); th = (6.4*(1-u)+.9); sk = -16*u*u; ring = []
        for k in range(m*2):
            s = (k/(m-1)) if k < m else ((2*m-1-k)/(m-1)); x = (s-.5)*c+sk; tt = (th*math.sin(math.pi*min(1, max(0, s)))**.7+.15)*(1 if k < m else -.35)+c*.03*math.sin(math.pi*s); tt = -tt; ty, tz = x*math.cos(pit)-tt*math.sin(pit), x*math.sin(pit)+tt*math.cos(pit); a = ty/r; ring.append(bm.verts.new((r*math.sin(a), -tz, r*math.cos(a))))
        R.append(ring)
    for A, B in zip(R, R[1:]):
        for k in range(2*m): bm.faces.new((A[k], A[(k+1) % (2*m)], B[(k+1) % (2*m)], B[k]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); return bm
for i in range(5): o = obj('b', blade(), 'gold', 50); o.data.transform(Matrix.Rotation(2*math.pi*i/5, 4, 'Y')); bl.append(o)
join('propeller', bl)
# close-up: slab of blade metal, sectioned, bubble over it
Y = 900; sl = box('metal', (-120, 60), (Y-130, Y+130), (-46, 0), 'gold', 2); cut_only(sl, x=(0, 900)); 
import random; random.seed(7)
for i in range(26): r = random.uniform(5, 13); o = lathe(f'pit_{i}', [(0, .5), (r*.5, .5), (r, .35), (r*1.12, -.4), (0, -1)], 'dark_steel', 12); o.data.transform(Matrix.Diagonal((1, random.uniform(.7, 1.4), 1, 1))); o.location = (random.uniform(-90, -6), Y+random.uniform(-90, 90), 0)
b = lathe('bubble', [(0, -1)]+[(math.sin(math.pi*k/24), -math.cos(math.pi*k/24)) for k in range(1, 24)]+[(0, 1)], 'glass', 48); o = b; o['smooth'] = 180
lathe('dent', [(0, -1), (.5, -.86), (.86, -.5), (1, 0), (.9, .1), (0, .1)], 'glass_dark', 32); lathe('jet', [(0, 0), (1.6, 4), (3, 12), (5.4, 30), (9, 40), (0, 41)], 'accent', 28)
lathe('crater', [(0, .5), (6, .5), (12, .35), (13.5, -.4), (0, -1)], 'dark_steel', 16).location = (-26, Y, 0)
out('propeller-cavitation')

"""Pin tumbler lock with five pin stacks, sectioned on its centre plane, plus a right and a wrong key. The lock runs along Y; the shear line is the top of the plug at z = 60."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
CX = dict(x=(0, 900)); PY = [40, 85, 130, 175, 220]; CUT = [0, -14, 8, -20, -4]; WRONG = [0, -14, 8, 6, -4]
def bores(o, z0, z1, r=12):
    for y in PY: boolean(o, cyl('b', r, z0, z1, 'forged', c=(0, y), n=40))
hs = cyl('hs', 84, -2, 262, 'machined', 'Y', c=(0, 0), n=96, bevel=3); boolean(hs, box('tw', (-34, 34), (-2, 262), (40, 206), 'machined', 5), 'UNION'); hs.name = 'housing'
boolean(hs, cyl('i', 61, -20, 300, 'forged', 'Y', c=(0, 0), n=96)); bores(hs, 40, 196); cut_only(hs, **CX)
pl = cyl('plug', 60, -8, 268, 'gold', 'Y', c=(0, 0), n=96, bevel=1.5); boolean(pl, box('k', (-6.5, 6.5), (-40, 257), (-50, 26), 'forged')); bores(pl, -34, 90); section(pl, **CX)
prism('cam', [(-13, -30), (13, -30), (16, 0), (13, 92), (0, 98), (-13, 92), (-16, 0)], 270, 282, 'accent', 'Y', 1.5)
def prof(cuts, y):
    v = min(20, min(h+max(0, abs(y-p)-7)*.95 for h, p in zip(cuts, PY))); return max(-34, min(v, -30+(254-y)*.95))
def key(n, cuts, mat):
    top = [(y/2, prof(cuts, y/2)) for y in range(-24, 509, 3)]; bl = prism('bl', [(-14, -47)]+top+[(254, -40), (246, -47)], -4.6, 4.6, mat, 'X')
    b = prism('bw', [(-95+62*math.cos(a), -8+58*math.sin(a)) for a in [math.pi*2*i/48 for i in range(48)]], -7, 7, mat, 'X', 2); boolean(b, cyl('h', 15, -30, 30, mat, 'X', c=(-122, -8), n=40)); return join(n, [bl, b, box('nk', (-6, 6), (-44, -10), (-47, 24), mat, 1)])
key('key', CUT, 'steel'); key('key_wrong', WRONG, 'copper')
for i, h in enumerate(CUT):
    L = 60-h; lathe(f'kp_{i}', [(0, 0), (3.5, 0), (11, 9), (11, L-.6), (10.4, L), (0, L)], 'accent', 40).location = (0, PY[i], 0)
    lathe(f'dp_{i}', [(0, .4), (10.4, .4), (11, 1), (11, 41), (10, 42), (0, 42)], 'painted', 40).location = (0, PY[i], 0)
    sweep(f'sp_{i}', [(8*math.cos(t), 8*math.sin(t), 100*t/(2*math.pi*8)) for t in [2*math.pi*8*k/150 for k in range(151)]], circle(1.2, 8), 'forged', up=Vector((0, 0, 1))).location = (0, PY[i], 0)
cyl('line', 1.3, -12, 272, 'white', 'Y', c=(12, 60), n=12)
out('key-and-pins')

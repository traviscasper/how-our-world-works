"""Generic three-blade upwind turbine. The nacelle, open on its near side, is built around the yaw axis at the tower top; the rotor points along -Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
HZ = 38; HY = -150
def gear(n, z, m, lo, hi, mat, bore=0):
    r = m*z/2; T = []
    for i in range(z):
        for k, rr in ((-.27, r-1.2*m), (-.15, r+.95*m), (.15, r+.95*m), (.27, r-1.2*m)): a = 2*math.pi*(i+k)/z; T.append((rr*math.cos(a), rr*math.sin(a)))
    g = prism(n, T, lo, hi, mat, 'Z')
    if bore: boolean(g, cyl('b', bore, lo-5, hi+5, mat, n=72))
    return g
tw = lathe('tower', [(0, -900), (62, -900), (38, -12), (38, -8), (0, -8)], 'white', 72); fnd = cyl('fd', 90, -906, -896, 'concrete', n=60, bevel=2); join('tower', [tw, fnd]); gear('ring', 64, 1.5, -8, 2, 'cut_face', 34)
for k, (x, y) in enumerate(((58.2, 0), (0, 58.2), (0, -58.2))): gear(f'pin_{k}', 14, 1.5, -7, 3, 'gold').location = (x, y, 0); join(f'ymot_{k}', [cyl('m', 9, 9, 30, 'accent', n=28, bevel=1.5), cyl('s', 3, -7, 10, 'machined', n=16)]).location = (x, y, 0)
sh = box('sh', (-56, 56), (-124, 104), (5, 90), 'white', 12); boolean(sh, box('i', (-51, 51), (-119, 99), (9, 85), 'dark_steel', 8)); boolean(sh, box('c', (-8, 200), (-300, 300), (14, 200), 'cut_face')); boolean(sh, cyl('h', 18, -200, -100, 'dark_steel', 'Y', c=(0, HZ), n=40)); sh.name = 'nacelle'
join('bed', [box('b', (-44, 44), (-112, 92), (8, 14), 'forged', 1), box('p', (-18, 18), (-104, -88), (14, 30), 'forged', 1), box('p', (-22, 22), (-50, 2), (14, 18), 'forged', 1), box('p', (-22, 22), (28, 84), (14, 26), 'forged', 1)])
join('bearing', [turn('b', [(11, -8), (18, -8), (18, 8), (11, 8), (11, -8)], 'steel', 'X', 40)]); o = bpy.data.objects['bearing']; rot(o, 90, 'Z'); shift(o, 0, -96, HZ)
def yc(n, r, a, b, m, bev=0, k=48): return shift(cyl(n, r, a, b, m, 'Y', c=(0, 0), n=k, bevel=bev), 0, 0, 0)
join('shaft_low', [yc('s', 10, -150, -46, 'machined'), yc('f', 17, -56, -48, 'forged', 1)]+[rot(cyl('bt', 1.8, -59, -56, 'dark_steel', 'Y', c=(13.5, 0), n=10), 45*k, 'Y') for k in range(8)]).location = (0, 0, HZ)
gb = yc('gb', 27, -46, 0, 'accent', 2); boolean(gb, yc('i', 23.5, -42, -4, 'dark_steel')); gb.name = 'gearbox'; shift(cut_only(gb, x=(0, 200)), 0, 0, HZ)
def yg(n, z, m, a, b, mat): g = gear(n, z, m, a, b, mat); g.data.transform(Matrix.Rotation(-math.pi/2, 4, 'X')); return g
yg('gear_big', 32, 1.0, -36, -27, 'gold').location = (0, 0, HZ); yg('gear_small', 8, 1.0, -36, -8, 'machined').location = (0, 0, HZ+20)
join('shaft_high', [yc('s', 3.4, -8, 34, 'machined'), yc('d', 9, 8, 11, 'cut_face')]+[rot(box('m', (-1, 1), (12, 16), (3, 7), 'gold'), 90*k, 'Y') for k in range(4)]).location = (0, 0, HZ+20)
ge = yc('ge', 25, 30, 84, 'painted', 2); boolean(ge, yc('i', 21, 34, 80, 'dark_steel')); ge.name = 'generator'; shift(cut_only(ge, x=(0, 200)), 0, 0, HZ+20); join('coils', [box('c', (-20, -16), (38, 76), (-6+8*(j-1), 0+8*(j-1)), 'copper', 1) for j in range(3)]); shift(bpy.data.objects['coils'], 0, 0, HZ+20)
rt = [yc('r', 14, 38, 76, 'cast_aluminium', 1)]+[rot(box('mg', (-4, 4), (40, 74), (13, 16), 'magnet_n' if k % 2 else 'magnet_s', .4), 60*k, 'Y') for k in range(6)]; join('gen_rotor', rt).location = (0, 0, HZ+20)
hb = [along_y('n', [(0, -44), (10, -41), (20, -30), (27, -12), (28, 6), (24, 18), (0, 18)], 'white', 56)]+[rot(cyl('s', 11, 10, 31, 'steel', n=36), 120*k, 'Y') for k in range(3)]; join('hub', hb).location = (0, HY, HZ)
def sec(u):
    r = 26+u*400; c = 20 if u < .04 else (20+26*min(1, (u-.04)/.16) if u < .2 else 46*(1-.86*((u-.2)/.8)**.9)); f = 1 if u < .04 else max(.16, 1-.84*min(1, (u-.04)/.16)); a0 = math.radians(16*(1-u)**2*min(1, u/.1)); P = []
    for i in range(28):
        a = 2*math.pi*i/28; x, y = c/2*math.cos(a), c*f/2*math.sin(a)*(1 if u < .05 else (.55+.45*math.cos(a))); x += c*.18*min(1, u/.2); P.append((-(x*math.sin(a0)+y*math.cos(a0)), x*math.cos(a0)-y*math.sin(a0)))
    return P
for k in range(3): b = sweep(f'blade_{k}', [(0, 0, 26+400*i/40) for i in range(41)], sec, 'white'); b['smooth'] = 60; tp_ = b
join('vane', [box('t', (-.8, .8), (6, 26), (12, 26), 'cut_face', .4), pipe('r', [(0, -14, 18), (0, 10, 18)], 1.3, 'steel', 10), lathe('p', [(0, -4), (3, 0), (0, 4)], 'gold', 16)]); shift(bpy.data.objects['vane'], 0, 0, 0); cyl('vane_post', 1.6, 86, 102, 'steel', c=(-20, 80), n=14)
join('cups', [cyl('p', 1.3, -14, 4, 'steel', n=12)]+[rot(join('c', [pipe('a', [(0, 0, 3), (11, 0, 3)], .7, 'steel', 8, up=(0, 0, 1)), shift(lathe('b', [(0, -3), (3, 0), (0, 3)], 'dark_steel', 12), 12, 0, 3)]), 120*k, 'Z') for k in range(3)]).location = (-20, 50, 96)
g = box('ground', (-1400, 900), (-1800, 1800), (-930, -900), 'grass'); import random; random.seed(5)
join('scenery', [shift(tree('t', random.uniform(-900, 500), random.choice((-1, 1))*random.uniform(170, 1500), random.uniform(1.3, 2.2)), 0, 0, -900) for _ in range(46)]+[shift(building('h', (-260, -200), (150, 220), 34, 'sand', 2), 0, 0, -900), prism('rf', [(144, -866), (226, -866), (185, -842)], -266, -194, 'cut_face', 'X')]+[box('rd', (60, 100), (-1800, 1800), (-900, -899), 'concrete')])
out('wind-turbine')

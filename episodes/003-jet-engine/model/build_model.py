"""Generic two-shaft high-bypass turbofan. 1 unit = 1 cm. +X is the front. Rotors are whole; casings and fixed vanes are cut at y = 0."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); D = math.radians; HALF = dict(y=(0, 900))
def smooth(P, n=5):
    o = []
    for i in range(len(P)-1):
        a, b, c, d = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        for k in range(n): t = k/n; o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0, 1)))
    return o+[P[-1]]
def shell(name, outer, inner, mat): p = smooth(outer)+smooth(inner)[::-1]; return section(turn(name, p+[p[0]], mat, n=120), **HALF)
# profiles are (radius, x)
shell('nacelle', [(116, 168), (126, 160), (136, 120), (138, 60), (132, 0), (121, -50), (113, -75)], [(116, 168), (111.5, 158), (110.5, 120), (111, 60), (112, 0), (111, -50), (111.5, -75)], 'painted')
shell('casing', [(49, 78), (55, 60), (58, 20), (55, -40), (56, -70), (56, -110), (58, -150), (50, -186)], [(49, 78), (45, 62), (40, 30), (31.5, -34), (47, -48), (47, -74), (38, -84), (42, -104), (53, -148), (48.5, -186)], 'cast_aluminium')
shell('liner', [(27, -40), (42, -47), (43, -72), (37, -82)], [(27, -40), (40, -49), (41, -71), (36, -82)], 'copper'); shell('liner_in', [(26, -41), (21, -49), (21, -72), (27, -82)], [(26, -41), (19.6, -49), (19.6, -72), (25.6, -82)], 'copper')
fl = turn('flame', smooth([(30, -45), (39, -55), (39.5, -69), (36, -84), (27, -84), (22.5, -69), (23, -55), (30, -45)], 4), 'lamp', n=96); section(fl, y=(0, 900), face='lamp'); bpy.data.objects.remove(bpy.data.objects['flame_full']); bpy.data.objects['flame_cut'].name = 'flame'
inj = [];
for i in range(9): a = D(90+22.5*i); o = cyl('i', 1.6, 24, 56, 'steel', n=12); o.data.transform(Matrix.Translation((-43, 0, 0))); o.data.transform(Matrix.Rotation(a-D(90), 4, 'X')); inj.append(o)
join('injectors', inj)
def row(x, r0, r1, n, c0, c1, a0, a1, mat='steel', half=False, seg=4, th=.10):
    o = [];
    src = obj('s', twist_blade(r0, r1, c0, c1, D(a0), D(a1), thick=th, n=seg), mat, 40)
    for i in range(n):
        a = 2*math.pi*(i+.5)/n
        if half and -math.sin(a) > -.02: continue
        c = copy(src, 'c'); c.data.transform(Matrix.Rotation(a, 4, 'X')); c.data.transform(Matrix.Translation((x, 0, 0))); o.append(c)
    bpy.data.objects.remove(src); return o
def disc(x, r, w, mat='forged'): return turn('d', [(8, x-w), (r, x-w), (r, x+w), (8, x+w), (8, x-w)], mat, n=72)
fan = row(104, 27, 108, 22, 26, 34, 22, 62, 'machined', seg=9, th=.055); hub = turn('spin', smooth([(0, 168), (12, 160), (24, 138), (30, 112), (30, 88)], 5)+[(0, 88)], 'dark_steel', n=96)
sw = sweep('sw', [((160-38*u), (6+18*u)*math.cos(7*u), (6+18*u)*math.sin(7*u)) for u in [i/40 for i in range(41)]], circle(1.3, 8), 'white')
lp = [hub, sw]+fan
for k in range(3): x = 58-11*k; lp += row(x, 28-.5*k, 44-1.8*k, 46, 6.5, 6, 40, 55); lp.append(disc(x, 28.2-.5*k, 3.6))
lp.append(turn('drum', [(20, 88), (28, 66), (27, 34), (8, 28), (8, 88), (20, 88)], 'forged', n=72))
for k in range(5): x = -106-9.4*k; lp += row(x, 25, 41+2.6*k, 60, 6.5, 6.5, -38, -55, 'copper'); lp.append(disc(x, 25.2, 3.3))
lp.append(turn('cone', smooth([(25, -150), (22, -164), (12, -186), (0, -200)], 5)+[(0, -150)], 'forged', n=72)); join('spool_lp', lp); cyl('shaft_lp', 7.5, -150, 90, 'steel', 'X')
hp = []
for k in range(8): x = 22-7.6*k; hp += row(x, 22+.55*k, 37-.85*k, 54, 4.6, 4.2, 42, 58); hp.append(disc(x, 22.2+.55*k, 3.3))
for k in range(2): x = -88-9*k; hp += row(x, 27, 37.4+.8*k, 56, 6.2, 6.2, -36, -52, 'copper'); hp.append(disc(x, 27.2, 3.4))
hp.append(turn('tube', [(9.5, 26), (12.5, 26), (12.5, -100), (9.5, -100), (9.5, 26)], 'machined', n=64)); join('spool_hp', hp)
vn = row(40, 58, 111.5, 40, 17, 19, 8, 4, 'cast_aluminium', True, 5)
for k in range(3): vn += row(52.5-11*k, 28, 43.2-1.8*k, 48, 4.4, 4.4, -28, -34, 'forged', True, 3)
for k in range(8): vn += row(18.2-7.6*k, 22.3+.55*k, 36.6-.85*k, 54, 3.2, 3.2, -30, -36, 'forged', True, 3)
for k in range(5): vn += row(-101.3-9.4*k, 25, 40+2.6*k, 50, 3.6, 3.6, 40, 44, 'forged', True, 3)
join('vanes', vn); box('pylon', (-90, 70), (-9, 9), (120, 178), 'painted', 5); section(bpy.data.objects['pylon'], **HALF)
export(os.path.join(R0, 'assets/models/jet-engine.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/jet-engine.glb'))//1024, 'KB', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'))

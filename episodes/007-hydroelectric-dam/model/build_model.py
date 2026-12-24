"""Hydroelectric dam, cut through one turbine. Roughly 1:500 for the dam; the powerhouse is drawn larger so it can be read. Upstream is -Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); TY, TZ = 178, -6; HX = dict(x=(0, 900)); X0 = -170
def cut_only(o, face='cut_face'): n = o.name; section(o, face=face, **HX); bpy.data.objects.remove(bpy.data.objects[n+'_full']); bpy.data.objects[n+'_cut'].name = n
pen = bezier([(0, -70, 128), (0, -10, 128), (0, 0, 60), (0, 60, 16)], 20)+bezier([(0, 72, 9), (0, 100, -6), (0, 110, TZ), (0, TY-46, TZ)], 10); PR = 15
draft = bezier([(0, TY, TZ-14), (0, TY, -92), (0, TY+30, -86), (0, 330, -62)], 24)
dam = prism('dam', [(-40, -20), (-40, 232), (-14, 232), (-12, 205), (112, 0), (112, -20)], X0, 90, 'concrete'); boolean(dam, box('road', (X0-5, 95), (-36, -18), (226, 240), 'dark_steel')); boolean(dam, sweep('p', pen, circle(PR, 36), 'machined')); cut_only(dam)
rk = prism('rock', [(-420, -130), (-420, -4), (-300, 6), (-41, -20), (112, -20), (118, -34), (255, -34), (262, -20), (300, -40), (430, -36), (430, -130)], X0-40, 90, 'gravel'); boolean(rk, sweep('d', draft, lambda u: circle(16+15*u, 32), 'concrete')); boolean(rk, cyl('pit', 60, -40, -10, 'concrete', c=(0, TY))); cut_only(rk, 'mud')
water('reservoir', [(-420, -3), (-300, 7), (-41, -19), (-41, 205), (-420, 205)], X0-38, -1); water('tailwater', [(262, -19), (300, -39), (430, -35), (430, 2), (262, 2)], X0-38, -1)
ph = box('powerhouse', (X0+40, 90), (112, 258), (-34, 118), 'concrete', 2); boolean(ph, box('i', (X0+52, 120), (122, 248), (32, 108), 'white')); boolean(ph, cyl('gp', 47, 8, 40, 'white', c=(0, TY))); boolean(ph, cyl('tp', 58, -28, 12, 'concrete', c=(0, TY))); boolean(ph, sweep('p', pen, circle(PR, 36), 'machined')); boolean(ph, sweep('d', draft, lambda u: circle(16+15*u, 32), 'concrete')); cut_only(ph)
# spiral casing, shrinking as it wraps
sp = []
for i in range(61): a = math.pi+2*math.pi*(i/60)*.96; sp.append((44*math.sin(a+math.pi)*1, TY+44*math.cos(a), TZ))
cs = sweep('spiral', sp, lambda u: circle(14.5*(1-.62*u), 28), 'cast_aluminium', up=Vector((0, 0, 1))); inn = sweep('si', sp, lambda u: circle(12.8*(1-.62*u), 28), 'machined', up=Vector((0, 0, 1))); boolean(cs, inn); boolean(cs, cyl('slot', 41, TZ-6.5, TZ+6.5, 'machined', c=(0, TY))); cut_only(cs)
for i in range(20): g = prism('g', [(-5.2, 0), (-1, 1.5), (5.4, 0), (-1, -1.1)], -6.3, 6.3, 'copper', 'Z'); g.name = f'gate_{i}'; a = 2*math.pi*i/20; g.location = (36*math.cos(a), TY+36*math.sin(a), TZ)
vane = []
for i in range(13):
    P = [];
    for k in range(9): u = k/8; r = 30-19*u; a = 1.05*u**1.2; P.append((r*math.cos(a), r*math.sin(a)))
    Q = [(x+1.5*math.cos(1.9+k*.12), y+1.5*math.sin(1.9+k*.12)) for k, (x, y) in enumerate(P)]; v = prism('v', P+Q[::-1], -11, 8, 'gold', 'Z'); v.data.transform(Matrix.Rotation(2*math.pi*i/13, 4, 'Z')); vane.append(v)
runner = join('runner', vane+[lathe('cr', [(0, 14), (9, 13), (30.5, 9), (31, 6.4), (12, 6.4), (6, -10), (0, -14)], 'gold', 72), lathe('bd', [(22, -13), (24.5, -13), (31, -6.4), (31, -8.6), (25.4, -14.4), (22, -14.4), (22, -13)], 'gold', 72)]); runner.location = (0, TY, TZ)
cyl('shaft', 5, TZ+12, 98, 'steel', c=(0, TY), n=40); mg = [cyl('rh', 27, 47, 70, 'forged', bevel=1)]
for i in range(16): a = 2*math.pi*(i+.5)/16; b = box('m', (27, 33), (-4.6, 4.6), (47, 70), 'magnet_n' if i % 2 else 'magnet_s', .6); b.data.transform(Matrix.Rotation(a, 4, 'Z')); mg.append(b)
join('gen_rotor', mg).location = (0, TY, 0)
st = lathe('gen_stator', [(35, 44), (44, 44), (44, 73), (35, 73), (35, 44)], 'lamination', 96); st.location = (0, TY, 0); cut_only(st)
cl = []
for i in range(24):
    a = 2*math.pi*i/24; 
    if math.cos(a) > .12: continue
    b = box('c', (34.6, 40), (-3, 3), (39, 78), 'copper', 1.4); b.data.transform(Matrix.Rotation(a, 4, 'Z')); b.data.transform(Matrix.Translation((0, TY, 0))); cl.append(b)
join('coils', cl); join('gen_cap', [cyl('gc', 15, 84, 96, 'painted', c=(0, TY), bevel=3), box('gb', (-6, 6), (TY-46, TY+46), (80, 85), 'painted', 1)])
def pylon(y, h=250, x=-70): L = lambda a, b, r=1.6: pipe('l', [a, tuple((p+q)/2 for p, q in zip(a, b)), b], r, 'steel', 8, (0, 1, 0) if abs(a[1]-b[1]) < 1 and abs(a[0]-b[0]) < 1 else (.3, .2, .1)); o = [L((x+sx*16, y+sy*16, -20), (x+sx*3, y+sy*3, h)) for sx in (-1, 1) for sy in (-1, 1)]; [o.append(box('a', (x-w, x+w), (y-1.5, y+1.5), (z, z+3), 'steel')) for z, w in ((h-8, 26), (h-44, 34), (h-80, 26))]; [o.append(L((x-16+13*k/5, y+16-13*k/5, -20+(h+20)*k/5), (x+16-13*(k+1)/5, y+16-13*(k+1)/5, -20+(h+20)*(k+1)/5), 1)) for k in range(5)]; return o
join('pylon', pylon(350)); wr = [pipe('w', bezier([(-70+s*24, 200, 122), (-70+s*24, 230, 150), (-70+s*30, 300, 190), (-70+s*33, 350, 204)], 14), .9, 'copper', 8, (1, 0, 0)) for s in (-1, 1)]+[pipe('w2', bezier([(-70+s*33, 350, 204), (-70+s*33, 390, 186), (-70+s*33, 420, 184), (-70+s*33, 470, 192)], 10), .9, 'copper', 8) for s in (-1, 1)]; join('wires', wr); box('trafo', (-105, -35), (182, 222), (118, 146), 'painted', 3)
join('trees', [lathe('t', [(0, 0), (2, 0), (2, 8), (11, 9), (7, 20), (8.5, 21), (4.5, 32), (5.5, 33), (0, 48)], 'grass', 14) for _ in range(1)]).location = (-150, 285, -20)
export(os.path.join(R0, 'assets/models/hydroelectric-dam.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/hydroelectric-dam.glb'))//1024, 'KB')

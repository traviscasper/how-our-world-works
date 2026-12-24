"""Generic car interior from the side, with a mannequin, seat belt, steering wheel, sectioned airbag module and vented bag. The car faces +Y. Two units are about one centimetre."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
TILT = -25; W = (0, 40, 88); CX = dict(x=(0, 900))
def tip(o): rot(o, TILT, 'X'); return shift(o, *W)
tip(join('wheel', [along_y('rim', [(38+4*math.cos(a), 4*math.sin(a)) for a in [2*math.pi*i/20 for i in range(21)]], 'rubber', 72)]+[rot(box('sp', (-4, 4), (2, 6), (15, 37), 'dark_steel', 1), a, 'Y') for a in (90, 180, 270)]+[cyl('col', 7, 20, 130, 'forged', 'Y', c=(0, 0), n=32)]))
hb = cyl('hb', 18, -6, 20, 'dark_steel', 'Y', c=(0, 0), n=56, bevel=2); boolean(hb, cyl('i', 15, -9, 17, 'dark_steel', 'Y', c=(0, 0), n=56)); hb.name = 'hub'; tip(cut_only(hb, **CX))
cn = cyl('cn', 11, 5, 16, 'machined', 'Y', c=(0, 0), n=48, bevel=1); boolean(cn, cyl('i', 9, 6.5, 14.5, 'dark_steel', 'Y', c=(0, 0), n=48)); cn.name = 'inflator'; tip(cut_only(cn, **CX))
import random; random.seed(2); pl = []
while len(pl) < 34:
    r, a, y = random.uniform(2.6, 7.6), random.uniform(math.pi*.5, math.pi*1.5), random.uniform(7.8, 13.2); pl.append(cyl('p', 1.2, y-.7, y+.7, 'sand', 'Y', c=(r*math.cos(a), r*math.sin(a)), n=12))
tip(join('pellets', pl)); tip(join('igniter', [cyl('g', 2, 8, 18, 'gold', 'Y', c=(0, 0), n=20), cyl('g2', 1.2, 6.8, 8, 'cut_face', 'Y', c=(0, 0), n=14)]))
fd = [cyl('f', 1.6, -13, 0, 'white', 'X', c=(y, z), n=12) for y in (-3.6, -.6, 2.4) for z in (-11, -7.4, -3.8, 0, 3.8, 7.4, 11)]; tip(join('folded', fd))
b = along_y('bag', [(0, 0), (16, -1), (40, -8), (56, -20), (62, -34), (56, -48), (38, -58), (18, -62), (0, -63)], 'white', 72); vt = [cyl('v', 5.5, -15.5, -12.5, 'dark_steel', 'Y', c=(0, k*46), n=24) for k in (-1, 1)]; b = join('bag', [b]+[rot(v, 0) for v in vt]); b.location = W; b.rotation_euler = (math.radians(TILT), 0, 0)
# mannequin: hip pivot at the origin of the torso part
HIP = (0, -92, 14)
def ell(n, c, r, m, k=24): return (lambda o: (o.data.transform(Matrix.Translation(c) @ Matrix.Diagonal((*r, 1))), o)[1])(lathe(n, [(0, -1)]+[(math.cos(a), math.sin(a)) for a in [math.pi*(i/16-.5) for i in range(1, 16)]]+[(0, 1)], m, k))
tr = join('t', [ell('a', (0, 0, 8), (30, 22, 24), 'accent', 32), ell('b', (0, 0, 48), (31, 21, 40), 'accent', 32), ell('c', (0, 0, 84), (36, 19, 22), 'accent', 32), cyl('nk', 9, 96, 122, 'sand', n=24)])
hd = [ell('h', (0, 2, 142), (18, 22, 26), 'sand', 40), ell('ns', (0, 24, 138), (3, 4, 5), 'sand', 14)]+[cyl('mk', 5, *sorted((s*17, s*18.6)), 'gold', 'X', c=(0, 142), n=24) for s in (-1, 1)]
belt = sweep('belt', [(30-60*u, 21.5*math.sin(math.pi*(.12+.76*u))+3, 88-76*u) for u in [i/20 for i in range(21)]], [(5, -.7), (5, .7), (-5, .7), (-5, -.7)], 'dark_steel', up=Vector((0, 1, 0)))
join('torso', [tr]+hd+[belt]).location = HIP
def limb(n, r, m): return join(n, [cyl('l', r, 0, 100, m, n=20)])
for s in 'lr': limb('uarm_'+s, 7.5, 'accent'); limb('farm_'+s, 6, 'sand'); ell('elb_'+s, (0, 0, 0), (7.6,)*3, 'accent', 18); ell('hand_'+s, (0, 0, 0), (7, 7, 8), 'sand', 18)
join('legs', [pipe('th', [(x, -92, 10), (x, 4, 26)], 13, 'dark_steel', 24) for x in (-17, 17)]+[pipe('sh', [(x, 4, 26), (x, 52, -52)], 9.5, 'dark_steel', 24) for x in (-17, 17)]+[ell('k', (x, 4, 26), (13, 13, 13), 'dark_steel', 20) for x in (-17, 17)]+[box('sho', (x-8, x+8), (44, 80), (-64, -54), 'rubber', 4) for x in (-17, 17)])
bk = box('bk', (-40, 40), (-24, 0), (0, 122), 'painted', 9); rot(bk, 14, 'X'); shift(bk, 0, -116, -6); hr = box('hr', (-22, 22), (-14, 2), (0, 36), 'painted', 6); rot(hr, 14, 'X'); shift(hr, 0, -146, 124)
sb = box('s', (-40, 40), (-128, -12), (-34, 0), 'painted', 9); join('seat', [sb, bk, hr])
dash = prism('dash', [(66, 104), (150, 112), (170, 60), (170, 20), (112, 20), (92, 64), (68, 82)], -80, -10, 'graphite', 'X', 3)
join('body', [box('fl', (-85, 60), (-190, 170), (-72, -64), 'cast_aluminium', 1), box('fw', (-85, 60), (164, 172), (-72, 112), 'cast_aluminium', 1), pipe('ap', [(-82, 160, 112), (-82, 60, 214), (-82, -40, 232), (-82, -170, 226)], 6, 'painted', 16), box('dr', (-90, -84), (-190, 164), (-66, 70), 'painted', 2), prism('ws', [(158, 114), (160, 116), (62, 214), (60, 212)], -80, 20, 'glass', 'X')])
hood = join('hood', [prism('hd', [(0, 4), (0, 112), (60, 108), (190, 92), (226, 74), (230, 8), (224, 0)], -84, -70, 'painted', 'X', 2), prism('tp', [(0, 108), (0, 113), (60, 109), (190, 93), (226, 75), (222, 72), (188, 89), (60, 104)], -84, 60, 'painted', 'X', .6), box('en', (-60, 40), (40, 120), (0, 70), 'cast_aluminium', 6), box('rad', (-64, 50), (196, 206), (6, 66), 'dark_steel', 1), box('bm', (-84, 62), (222, 236), (4, 34), 'cut_face', 4), box('rl', (-50, -40), (0, 222), (6, 20), 'forged', 1), box('rl', (30, 40), (0, 222), (6, 20), 'forged', 1)]); hood.location = (0, 172, -40)
join('tyre', [turn('t', [(30, -76), (44, -76), (46, -70), (46, -62), (44, -56), (30, -56), (30, -76)], 'rubber', 'X', 56), cyl('r', 30, -72, -60, 'cast_aluminium', 'X', c=(0, 0), n=40)]).location = (0, 270, -46)
join('chip', [box('p', (-20, 14), (96, 126), (-62, -59), 'grass', .5), box('i', (-10, 4), (104, 118), (-59, -53), 'silicon', .8), box('cv', (-24, -20), (94, 128), (-62, -46), 'machined', .5)])
pipe('wire', [(4, 104, -56), (4, 90, -40), (4, 92, 20), (4, 80, 62), (4, 62, 78)], 1.8, 'gold', 10)
join('wall', [box('w', (-130, 110), (0, 60), (-92, 150), 'concrete', 3)]).location = (0, 410, 0); box('road', (-400, 300), (-900, 900), (-100, -92), 'graphite')
out('airbag')

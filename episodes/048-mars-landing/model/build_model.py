"""A generic lander for Mars in its parts: heat shield, back shell, parachute, rocket stage and a six-wheeled rover, with a patch of ground. An original design, not a copy of a real one."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(7)
join('shield', [lathe('s', [(0, -52), (30, -46), (82, -18), (86, -8), (80, -8), (28, -40), (0, -45)], 'mud', 72)]); lathe('backshell', [(86, -7), (80, 20), (46, 62), (22, 74), (0, 76), (0, 72), (20, 70), (43, 59), (76, 18), (82, -7), (86, -7)], 'white', 72)
def cut_half(n): o = bpy.data.objects[n]; return cut_only(o, x=(0, 900))
cut_half('shield'); cut_half('backshell')
# rover, wheels at z = -30
wh = []
for s in (-1, 1):
    for y in (-30, 0, 30):
        wh += [cyl('w', 9.5, *sorted((s*24, s*33)), 'dark_steel', 'X', c=(y, -28), n=36, bevel=1), cyl('h', 3, *sorted((s*23, s*34)), 'cast_aluminium', 'X', c=(y, -28), n=20)]+[box('g', sorted((s*24.2, s*32.8)), (y-.5, y+.5), (-38.2, -36.6), 'steel')]
    wh += [pipe('a', [(s*21, -30, -28), (s*21, -14, -12), (s*21, 14, -10), (s*21, 30, -28)], 1.8, 'steel', 10), pipe('b', [(s*21, -14, -12), (s*21, 0, -28)], 1.8, 'steel', 10)]
join('rover', wh+[box('b', (-19, 19), (-32, 32), (-14, 6), 'white', 2.5), box('d', (-17, 17), (-30, 20), (6, 8), 'gold', 1), box('p', (-10, 10), (-46, -31), (-10, 4), 'painted', 2), cyl('m', 1.6, 7, 34, 'steel', c=(-10, 24), n=14), box('hd', (-17, -3), (20, 28), (33, 42), 'white', 1.5), cyl('e1', 2.2, 28, 29.5, 'glass_dark', 'Y', c=(-13, 37.5), n=20), cyl('e2', 2.2, 28, 29.5, 'glass_dark', 'Y', c=(-7, 37.5), n=20), pipe('arm', [(10, 32, -6), (12, 46, 2), (12, 54, -12)], 2, 'cast_aluminium', 12), cyl('an', 8, 12, 13.5, 'cast_aluminium', c=(9, -20), n=28), cyl('as', 1, 7, 13, 'steel', c=(9, -20), n=10)])
en = [(sx*30, sy*40) for sx in (-1, 1) for sy in (-1, 1)]
join('jetpack', [box('f', (-24, 24), (-34, 34), (18, 26), 'painted', 2), box('f2', (-34, 34), (-5, 5), (20, 26), 'cast_aluminium', 1), box('f3', (-5, 5), (-46, 46), (20, 26), 'cast_aluminium', 1)]+[shift(lathe('t', [(0, -11)]+[(11*math.cos(a), 11*math.sin(a)) for a in [math.radians(k) for k in range(-75, 90, 15)]]+[(0, 11)], 'gold', 28), x, y, 30) for x, y in ((-13, -18), (13, -18), (-13, 18), (13, 18))]+[pipe('s', [(x*.6, y*.7, 24), (x, y, 22)], 2, 'steel', 10) for x, y in en]+[shift(lathe('n', [(2, 4), (3.4, 0), (6.5, -10), (6, -10), (2.8, 0), (1.4, 4), (2, 4)], 'dark_steel', 24), x, y, 18) for x, y in en])
for i, (x, y) in enumerate(((-14, -24), (14, -24), (0, 24))): cyl(f'cable_{i}', .8, 0, 100, 'white', n=8)
R = 150; ch = lathe('chute', [(R*math.sin(a), R*.62*math.cos(a)) for a in [math.radians(k) for k in range(8, 86, 6)]]+[(R*math.sin(a)-1.5, R*.62*math.cos(a)-1.5) for a in [math.radians(k) for k in range(80, 7, -6)]]+[(R*math.sin(math.radians(8)), R*.62*math.cos(math.radians(8)))], 'white', 48)
me = ch.data; me.materials.append(mat('cut_face') if 'mat' in globals() else bpy.data.materials['cut_face']) if bpy.data.materials.get('cut_face') else None
for p in me.polygons:
    a = math.degrees(math.atan2(p.center.y, p.center.x)) % 45
    if a < 22.5 and len(me.materials) > 1: p.material_index = 1
join('chute', [ch]+[cyl('l', .6, 0, 1, 'steel', n=6)]+[pipe('ln', [(R*math.cos(a), R*math.sin(a), 8), (0, 0, -250)], .7, 'white', 6) for a in [math.radians(22.5*k) for k in range(16)]]); 
g = box('g', (-700, 500), (-900, 900), (-30, 0), 'sand', 2); rk = [shift(lathe('r', [(0, 0), (r, 0), (r*.8, r*.5), (r*.3, r*.75), (0, r*.78)], 'mud', 8), random.uniform(-620, 420), random.uniform(-820, 820), -1) for r in [random.uniform(5, 26) for _ in range(90)]]; rk = [o for o in rk if True]; hl = [shift(lathe('h', [(0, 0), (r, 0), (r*.7, r*.2), (r*.3, r*.32), (0, r*.35)], 'sand', 22), x, y, -2) for x, y, r in ((-560, -500, 260), (-600, 200, 320), (-520, 720, 240))]; join('ground', [g]+rk+hl); out('mars-landing')

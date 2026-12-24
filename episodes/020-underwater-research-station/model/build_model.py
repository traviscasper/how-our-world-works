"""CONCEPT: original uncrewed seabed station with docking robots. Not a real installation."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(6)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=90, y_subdivisions=110, size=1); o = bpy.context.object; o.name = o.data.name = 'seabed'; o.data.materials.append(bpy.data.materials['sand'])
for v in o.data.vertices: x, y = v.co.x*2300-50, v.co.y*3200; r = math.hypot(x+20, y); v.co = Vector((x, y, -96+min(1, max(0, (r-170)/260))*(16*math.sin(x*.011+1)*math.cos(y*.009)+9*math.sin(x*.031+y*.017))+max(0, (-x-420)*.24)))
o['smooth'] = 180
sp = hollow('hull', [(0, -74)]+[(74*math.cos(a), 74*math.sin(a)) for a in [math.pi*(i/36-.5) for i in range(1, 36)]]+[(0, 74)], [(0, -67)]+[(67*math.cos(a), 67*math.sin(a)) for a in [math.pi*(i/36-.5) for i in range(1, 36)]]+[(0, 67)], 'white', imat='insulation', n=96); section(sp, x=(0, 900))
join('bands', [turn('b', [(74.2, z-3), (76.5, z-3), (76.5, z+3), (74.2, z+3), (74.2, z-3)], 'accent', 'Z') for z in (0,)]+[cyl('cap', 24, 69, 82, 'accent', n=64, bevel=3), cyl('mast', 2, 82, 128, 'steel', n=16), shift(lathe('tr', [(0, -7), (6, -4), (7, 0), (6, 4), (0, 7)], 'gold', 32), z=132)]); boolean(bpy.data.objects['bands'], box('c', (0, 900), (-900, 900), (-30, 30), 'accent')); bpy.data.objects['bands'].name = 'bands'
join('racks', [box('fl', (-52, -1), (-60, 60), (-30, -27), 'steel'), box('fl2', (-56, -1), (-62, 62), (14, 16), 'steel')]+[box('r', (-30, -6), (y-9, y+9), (-27, 10), 'painted', 1) for y in (-42, -20, 22, 44)]+[box('l', (-6, -5.4), (y-6+4*k, y-4+4*k), (z, z+2), 'magnet_s' if (k+z) % 3 else 'gold') for y in (-42, -20, 22, 44) for k in range(3) for z in (-18, -8, 2)]+[box('b', (-34, -6), (-44+18*k, -30+18*k), (16, 34), 'gold', 1.5) for k in range(6)]+[box('lp', (-30, -4), (-9, 9), (-27, -6), 'white', 1)])
join('legs', [pipe('l', [(60*math.cos(a), 60*math.sin(a), -44), (78*math.cos(a), 78*math.sin(a), -70), (104*math.cos(a), 104*math.sin(a), -96)], 5, 'painted', 20, (0, 0, 1) if False else (math.sin(a), -math.cos(a), 0)) for a in [math.pi/4+math.pi/2*i for i in range(4)]]+[cyl('f', 17, -99, -93, 'painted', c=(104*math.cos(a), 104*math.sin(a)), n=40, bevel=1.5) for a in [math.pi/4+math.pi/2*i for i in range(4)]])
# dock: two open cradles on +Y side, tube axis Y
def dock(z):
    return [cyl('t', 25, 118, 206, 'white', 'Y', c=(-6, z), n=64), cyl('h', 21, 112, 214, 'white', 'Y', c=(-6, z), n=64), along_y('fn', [(21.5, 204), (38, 232), (41, 232), (25, 202), (21.5, 204)], 'accent', 64, (-6, z)), along_y('ring', [(21.2, 148), (24, 148), (24, 160), (21.2, 160), (21.2, 148)], 'copper', 64, (-6, z))]
for i, z in enumerate((-20, 44)): t, h, fn, rg = dock(z); boolean(t, h); [boolean(q, box('c', (-5.3, 900), (-900, 900), (-900, 900), 'cut_face')) for q in (t, fn)]; print([len(q.data.polygons) for q in (t, fn)]); d = join(f'dock_{i}', [t, fn]); rg.name = f'coil_{i}'
join('frame', [box('f', (-34, -28), (66, 206), (z, z+5), 'painted', 1) for z in (-48, 8, 70)]+[box('v', (-34, -28), (y-3, y+3), (-96, 74), 'painted', 1) for y in (110, 200)])
def auv(n):
    b = along_y('b', [(0, -44), (3, -43), (9, -30), (14, -10), (14.6, 20), (13, 36), (8, 46), (0, 50)], 'gold', 48); w = prism('w', [(-14, 0), (0, .9), (10, 0), (0, -.9)], -30, 30, 'painted'); shift(w, y=-2); f = [prism('f', [(-38, 0), (-28, 0), (-32, 15*s), (-39, 15*s)], -.8, .8, 'painted') for s in (-1, 1)]+[box('ff', sorted((0, s*15)), (-39, -31), (-.8, .8), 'painted') for s in (-1, 1)]
    join(n, [b, w]+f+[along_y('bd', [(14.7, 4), (15.2, 4), (15.2, 14), (14.7, 14), (14.7, 4)], 'copper', 48), shift(lathe('ey', [(0, -3), (3, 0), (0, 3)], 'glass_dark', 20), 0, 46, 3)]); q = [cyl('h', 2, -48, -43, 'dark_steel', 'Y', n=16)]
    for k in range(3): e = obj('e', twist_blade(1, 9, 4, 4, 0, 0, .14, 4), 'dark_steel'); rot(e, 35); rot(e, 120*k, 'Y'); q.append(shift(e, y=-46))
    join(n+'_prop', q)
auv('auv_0'); auv('auv_1')
join('cable', [pipe('c', [(-30, -60, -50)]+bezier([(-40, -90, -60), (-50, -130, -93), (-60, -200, -92), (-90, -300, -92)], 14)+bezier([(-100, -330, -92), (-200, -560, -88), (-120, -760, -84), (-200, -1080, -80)], 22), 4, 'rubber', 16, (0, 0, 1)), box('jb', (-104, -72), (-250, -222), (-97, -78), 'accent', 3)])
join('rocks', [shift(lathe('r', [(0, 0), (r*1.15, 0), (r, r*.5), (r*.5, r*.9), (0, r)], 'gravel', 8), x, y, -106) for x, y, r in ((-260, -160, 46), (-320, 260, 64), (-190, 420, 34), (90, 330, 26), (-420, 60, 80), (60, -240, 22), (-150, 640, 40))]); ch = []
for x, y, h in ((-330, 470, 150), (-300, 500, 110), (-365, 505, 90)): ch += [shift(lathe('v', [(0, 0), (26, 0), (19, h*.4), (15, h*.7), (11, h), (6, h), (6, h-14), (0, h-14)], 'mud', 11), x, y, -104)]
join('vents', ch); join('instruments', [cyl('p', 2, -96, -40, 'steel', c=(40, -150), n=14), box('b', (28, 52), (-162, -138), (-50, -34), 'gold', 2), cyl('d', 9, -34, -28, 'white', c=(40, -150), n=32)])
join('weeds', [pipe('w', bezier([(x, y, -98), (x+6, y, -80), (x-8, y+5, -66), (x+random.uniform(-9, 9), y+4, -98+h)], 8), 1.3, 'grass', 6, (0, 1, 0)) for x, y, h in [(random.uniform(-260, 120), random.uniform(-420, 480), random.uniform(26, 52)) for _ in range(70)] if math.hypot(x+10, y-40) > 215])
out('underwater-research-station')

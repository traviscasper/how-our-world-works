"""A port with a ship cut open, two cranes and a stack of boxes (z = 0), and one box corner with its twist lock cut open (z = 2000)."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(8); BX, BY, BZ = 62, 25, 26; PAL = ('cut_face', 'accent', 'gold', 'white', 'insulation', 'oxide', 'cable', 'painted')
def cont(n, m, big=False):
    if n == 't': return join(n, [box('b', (-BX/2, BX/2), (-BY/2+.5, BY/2-.5), (.5, BZ-.5), m)]+[box('r', (x-2, x+2), sorted((s*(BY/2-.6), s*BY/2)), (2, BZ-2), m) for x in range(-24, 25, 8) for s in (-1, 1)]+[box('e', (BX/2-.4, BX/2+.4), (-BY/2+2+k*6, -BY/2+5+k*6), (2, BZ-2), m) for k in range(4)]+[box('c', (BX/2-3, BX/2+.6), sorted((sy*(BY/2-3), sy*(BY/2+.3))), (z, z+3), 'steel') for sy in (-1, 1) for z in (0, BZ-3)])
    # long side along X
    a = [box('b', (-BX/2, BX/2), (-BY/2+.6, BY/2-.6), (.6, BZ-.6), m)]+[box('r', (x-1, x+1), sorted((s*(BY/2-.7), s*(BY/2))), (1.5, BZ-1.5), m) for x in range(-28, 29, 4) for s in (-1, 1)]+[box('e', sorted((s*(BX/2-.4), s*(BX/2+.4))), (-BY/2+2+k*4.4, -BY/2+4+k*4.4), (2, BZ-2), m) for s in (-1, 1) for k in range(5)]+[box('c', sorted((sx*(BX/2-3), sx*(BX/2+.6))), sorted((sy*(BY/2-3), sy*(BY/2+.4))), sorted((z, z+3)), 'steel') for sx in (-1, 1) for sy in (-1, 1) for z in (0, BZ-3)]; return join(n, a)
box('sea', (-430, 330), (-520, -96), (-60, -34), 'water'); join('quay', [box('q', (-430, 330), (-96, 470), (-60, 0), 'concrete', 2)]+[box('r', (-430, 330), (y-1.2, y+1.2), (0, 1.6), 'steel') for y in (-78, 26)]+[box('l', (-430, 330), (y-.6, y+.6), (0, .4), 'lamp') for y in (56, 96)])
hu = prism('hull', [(-404, 34), (-398, -20), (-376, -54), (-150, -54), (-128, -20), (-122, 34)], -420, 300, 'dark_steel', 'X', 2); boolean(hu, box('h', (-410, 330), (-394, -132), (-46, 60), 'dark_steel')); hu.name = 'hull'; cut_only(hu, x=(40, 900))
SY = [-376+28*i for i in range(9)]; XS = (-372, -300, -228, -156, -84, -12)
cs = []
for xi, x in enumerate(XS):
    for yi, y in enumerate(SY):
        top = 4 if (xi, yi) != (5, 6) else 3
        for k in range(top): cs.append((x, y, -44+k*BZ*1.02, random.choice(PAL)))
ob = [];
for x, y, z, m in cs: o = cont('t', m); shift(o, x, y, z); ob.append(o)
join('cargo', ob); st = []
for x in (-330, -250, -170, -90):
    for y in (300, 330, 360, 390, 420):
        for k in range(random.choice((2, 3, 3, 4))): o = cont('t', PAL[(int(y)//30+k//2) % 8]); shift(o, x, y, k*BZ*1.02); st.append(o)
join('yard', st)
def crane(n, x0): # legs at y = -78 and 26, boom over the ship
    w = 34; p = [box('l', sorted((x0+sx*w, x0+sx*(w-6))), (y-3.5, y+3.5), (3, 176), 'accent', .8) for sx in (-1, 1) for y in (-78, 26)]+[box('s', sorted((x0+sx*w, x0+sx*(w-6))), (-78, 26), (z, z+6), 'accent', .8) for sx in (-1, 1) for z in (64, 170)]+[box('c', (x0-w, x0+w), (y-3, y+3), (z, z+6), 'accent', .8) for y in (-78, 26) for z in (92, 170)]+[box('b', (x0+sx*12-2.5, x0+sx*12+2.5), (-410, 110), (176, 186), 'accent', .8) for sx in (-1, 1)]+[box('w', (x0-w, x0-w+6), (y-10, y+10), (0, 6), 'dark_steel', 1) for y in (-78, 26)]+[box('w', (x0+w-6, x0+w), (y-10, y+10), (0, 6), 'dark_steel', 1) for y in (-78, 26)]+[pipe('m', [(x0+sx*12, -78, 184), (x0+sx*5, -60, 268)], 3, 'accent', 12) for sx in (-1, 1)]+[pipe('t', [(x0+sx*5, -60, 266), (x0+sx*12, y, 186)], 1.4, 'steel', 10) for sx in (-1, 1) for y in (-380, -220, 100)]+[box('mh', (x0-16, x0+16), (56, 104), (186, 208), 'white', 2)]; return join(n, p)
crane('crane_a', -12); crane('crane_b', -228)
for n in 'ab': join(f'trolley_{n}', [box('t', (-15, 15), (-12, 12), (170, 178), 'dark_steel', 1), box('cab', (-13, -4), (12, 22), (160, 174), 'glass_dark', 1)]); join(f'spreader_{n}', [box('s', (-BX/2, BX/2), (-3, 3), (3, 7), 'lamp'), box('h', (-10, 10), (-7, 7), (6, 11), 'dark_steel', 1)]+[box('e', sorted((s*(BX/2-3), s*(BX/2))), (-BY/2, BY/2), (1, 6), 'lamp') for s in (-1, 1)]); [cyl(f'rope_{n}{i}', .5, 0, 100, 'dark_steel', n=8) for i in range(4)]
cont('load_a', 'cut_face'); cont('load_b', 'accent'); join('truck', [box('f', (-34, 36), (-6, 6), (7, 10), 'dark_steel'), box('cab', (38, 58), (-11, 11), (5, 30), 'white', 2), box('ws', (57.6, 58.6), (-9, 9), (17, 27), 'glass_dark')]+[cyl('w', 5, *sorted((s*7, s*12)), 'rubber', 'Y', c=(x, 5), n=22) for s in (-1, 1) for x in (-28, -17, 30, 50)])
Z = 2000; c = box('corner', (-90, 90), (-120, 90), (Z-110, Z), 'steel', 5); boolean(c, box('i', (-74, 100), (-104, 74), (Z-96, Z-18), 'steel')); boolean(c, box('slot', (-20, 20), (-42, 42), (Z-30, Z+10), 'steel', 8)); c.name = 'corner'; cut_only(c, x=(0, 900)); join('panel', [box('p', (-70, -60), (90, 420), (Z-300, Z-10), 'cut_face'), box('p2', (-90, -8), (-118, -60), (Z-420, Z-110), 'cut_face'), box('b', (-90, -4), (90, 420), (Z-60, Z-4), 'cut_face', 2)]+[box('r', (-62, -50), (120+k*60, 150+k*60), (Z-300, Z-60), 'cut_face') for k in range(5)])
f = box('frame', (-100, 100), (-140, 420), (0, 70), 'lamp', 5); boolean(f, box('i', (-80, 110), (-120, 440), (16, 54), 'lamp')); boolean(f, cyl('h', 19, -10, 30, 'lamp', c=(0, 0), n=40)); f.name = 'frame'; cut_only(f, x=(0, 900)); bpy.data.objects['frame'].location = (0, 0, Z+4)
join('pin', [cyl('s', 15, -26, 52, 'machined', c=(0, 0), n=48), prism('h', [(-17, -36), (17, -36), (17, 36), (-17, 36)], -50, -28, 'machined', 'Z', 4), prism('p', [(-13, -30), (13, -30), (13, 30), (-13, 30)], -62, -50, 'machined', 'Z', 5), box('a', (-8, 8), (0, 70), (40, 50), 'dark_steel', 2)]).location = (0, 0, Z+4); out('container-port')

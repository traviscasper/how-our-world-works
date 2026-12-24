"""Computer processor at four scales, side by side along +Y: package, one transistor, two in series (AND), and a half adder. Generic, simplified."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); random.seed(4)
# package at y = 0, lying flat
box('board', (-190, 190), (-190, 190), (-16, -8), 'grass', 3); join('substrate', [box('s', (-90, 90), (-90, 90), (-4, 3), 'painted', 1)]+[cyl('b', 2.4, -8, -4, 'gold', c=(-81+18*i, -81+18*j), n=12) for i in range(10) for j in range(10) if i in (0, 9) or j in (0, 9)])
join('passives', [box('c', (x-3, x+3), (y-5, y+5), (3, 7), 'gold', .5) for x, y in [(-72, -40+20*i) for i in range(5)]+[(72, -40+20*i) for i in range(5)]])
join('lid', [box('l', (-66, 66), (-66, 66), (14, 21), 'machined', 2), box('l2', (-78, 78), (-78, 78), (3, 7), 'machined', 1), box('l3', (-70, 70), (-70, 70), (6.5, 15), 'machined', 2)])
box('die', (-46, 46), (-46, 46), (3, 9.6), 'silicon', .4); cores = []
for i in range(2):
    for j in range(4): cores.append(box('c', (-42+44*i, -42+44*i+38), (-42+21.4*j, -42+21.4*j+18), (9.6, 10.1), 'oxide'))
join('cores', cores); fine = []
for i in range(2):
    for j in range(4):
        x0, y0 = -42+44*i, -42+21.4*j; x = x0+1
        while x < x0+36:
            w = random.choice((3, 4.5, 6)); y = y0+1
            while y < y0+16: h = random.choice((2.2, 3.4, 5)); fine.append(box('f', (x, min(x+w-.6, x0+37.4)), (y, min(y+h-.6, y0+17.4)), (10.1, 10.45), random.choice(('copper', 'painted', 'gold', 'accent', 'steel')))); y += h
            x += w
join('blocks', fine)
def transistor(n, y, s=1.0):
    B = lambda a, x, yy, z, m, b=0: box(a, tuple(v*s for v in x), tuple(y+v*s for v in yy), tuple(v*s for v in z), m, b)
    sub = B('sub', (-60, 24), (-100, 100), (-46, 0), 'silicon'); boolean(sub, B('w1', (-46, 90), (-84, -26), (-20, 9), 'accent')); boolean(sub, B('w2', (-46, 90), (26, 84), (-20, 9), 'accent')); sub.name = f'{n}_body'
    B('t', (-45.6, 24), (-83.6, -26.4), (-19.8, .2), 'accent').name = f'{n}_source'; B('t', (-45.6, 24), (26.4, 83.6), (-19.8, .2), 'accent').name = f'{n}_drain'; B('t', (-45.6, 24.3), (-26.2, 26.2), (-7, .1), 'gold').name = f'{n}_channel'
    join(f'{n}_ins', [B('o', (-46, 24), (-27, 27), (.2, 5), 'white')]); join(f'{n}_gate', [B('g', (-46, 24), (-25, 25), (5, 27), 'forged', 1.5)])
    join(f'{n}_metal', [B('m', (-34, 8), (-70, -44), (0, 52), 'copper', 1.5), B('m2', (-34, 8), (44, 70), (0, 52), 'copper', 1.5)])
transistor('t1', 600); join('t1_leads', [box('l', (-34, 8), (420, 556), (52, 60), 'copper', 1.5), box('l2', (-34, 8), (644, 780), (52, 60), 'copper', 1.5)]); box('t1_wire', (-30, 2), (588, 612), (27, 130), 'copper', 1.5)
def bulb(n, y, z, x=0): join(n+'_base', [cyl('b', 9, -13, 0, 'forged', bevel=1.5)]).location = (x, y, z); lathe(n, [(16*math.sin(a/12*2.62), 18+16*math.cos(a/12*2.62)) for a in range(13)]+[(7, 0), (0, 0)], 'lamp', 40).location = (x, y, z)
# AND: two switches in one line, power on the left, lamp on the right
transistor('a1', 930, .62); transistor('a2', 1080, .62); pipe_ = lambda n, y0, y1: box(n, (-20, 5), (y0, y1), (32.2, 38), 'copper', 1)
pipe_('and_w0', 850, 906); pipe_('and_w1', 954, 1056); pipe_('and_w2', 1104, 1170); bulb('and_lamp', 1160, 51); 
for n, y in (('and_a', 930), ('and_b', 1080)): box(n, (-16, 2), (y-7, y+7), (16.7, 92), 'copper', 1)
# half adder tiles
def tile(n, y, z, mat): box(n, (-10, 10), (y-38, y+38), (z-26, z+26), mat, 5)
tile('xor', 1490, 74, 'painted'); tile('and', 1490, -22, 'painted'); w = lambda n, P, r=3: sweep(n, P, circle(r, 14), 'copper', up=Vector((1, 0, 0)))
join('wa', [w('a', [(0, 1372, 98), (0, 1410, 98), (0, 1454, 98)]), w('b', bezier([(0, 1424, 98), (0, 1424, 60), (0, 1424, 40), (0, 1424, -4)], 8)+[(0, 1454, -4.01)])]); join('wb', [w('a', [(-14, 1372, -40), (-14, 1396, -40), (-14, 1410, -40)]), w('c', bezier([(-14, 1408, -40), (-10, 1420, -40), (0, 1430, -40), (0, 1454, -40)], 8)), w('b', [(-14, 1404, -40), (-14, 1404, 10), (-14, 1404, 50)]+bezier([(-14, 1404, 50), (-10, 1412, 50), (0, 1430, 50), (0, 1454, 50)], 8))])
w('ws', [(0, 1526, 74), (0, 1560, 74), (0, 1596, 74)]); w('wc', [(0, 1526, -22), (0, 1560, -22), (0, 1596, -22)])
for n, y, z in (('ia', 1362, 98), ('ib', 1362, -40), ('os', 1612, 74), ('oc', 1612, -22)): lathe(n, [(18*math.sin(a/16*math.pi), -18*math.cos(a/16*math.pi)) for a in range(17)], 'lamp', 40).location = (0 if n != 'ib' else -8, y, z)
export(os.path.join(R0, 'assets/models/computer-processor.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/computer-processor.glb'))//1024, 'KB')

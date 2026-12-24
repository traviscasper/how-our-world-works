"""Generic phone in layers with a grid of see-through sensing wires (9 rows along Y, 7 columns along X), a finger and a gloved finger."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
join('body', [box('b', (-168, 168), (-112, 112), (-26, -2), 'painted', 10), box('d', (-156, 156), (-104, 104), (-3, 1), 'dark_steel', 1)]); scr = [box('bg', (-150, 150), (-100, 100), (1, 2), 'graphite')]
import random; random.seed(3)
for i in range(4):
    for j in range(3): scr.append(box('ic', (-120+i*62, -78+i*62), (-80+j*58, -38+j*58), (2, 3), random.choice(('accent', 'gold', 'cut_face', 'white', 'grass')), .9))
scr.append(box('dock', (122, 142), (-84, 84), (2, 3), 'white', .9)); join('display', scr)
def strip(n, L, m, axis, k):   # bar with diamond pads between crossings
    o = [box('s', *(((-2.2, 2.2), (-L, L)) if axis == 'Y' else ((-L, L), (-2.2, 2.2))), (-.6, .6), m)]
    for i in range(k+1):
        c = -15*k+30*i; pts = [(0, c-11), (9, c), (0, c+11), (-9, c)] if axis == 'Y' else [(c-11, 0), (c, 9), (c+11, 0), (c, -9)]; o.append(prism('p', pts, -.6, .6, m, 'Z'))
    return join(n, o)
for i in range(9): strip(f'row_{i}', 104, 'gold', 'Y', 7).location = (-120+30*i, 0, 0)
for j in range(7): strip(f'col_{j}', 150, 'accent', 'X', 9).location = (0, -90+30*j, 0)
box('glass', (-164, 164), (-108, 108), (0, 5), 'glass', 2)
for i in range(9):
    for j in range(7): box(f'bar_{i}_{j}', (-8, 8), (-8, 8), (0, 100), 'accent', .6).location = (-120+30*i, -90+30*j, 0)
def finger(n, r, m, nail):
    f = lathe('f', [(0, -r*.92)]+[(r*math.cos(a), r*.92*math.sin(a)) for a in [-math.pi/2+math.pi/2*k/12 for k in range(1, 13)]]+[(r*1.02, 40), (r*.98, 70), (r*1.1, 110), (r*1.08, 170), (r*1.16, 230), (0, 232)], m, 48); p = [f]
    if nail: k = shift(lathe('nl', [(0, -20), (9, -17), (13, -6), (13, 14), (0, 16)], 'white', 28), 0, 0, 14); k.data.transform(Matrix.Translation((-r+4.5, 0, 0)) @ Matrix.Diagonal((.42, 1, 1, 1))); p.append(k)
    return shift(join(n, p), 0, 0, r*.92)
finger('finger', 21, 'sand', True); g = finger('glove', 36, 'rubber', False); boolean(g, box('c', (0, 200), (-200, 200), (-200, 400), 'cut_face')); boolean(g, shift(lathe('i', [(0, -21)]+[(23*math.cos(a), 21*math.sin(a)) for a in [-math.pi/2+math.pi/2*k/12 for k in range(1, 13)]]+[(24, 100), (27, 300), (0, 300)], 'cut_face', 40), 0, 0, 36)); g.name = 'glove'
pipe('ring', [(24*math.cos(a), 24*math.sin(a), 0) for a in [math.pi*2*i/48 for i in range(49)]], 2.2, 'cut_face', 10, up=(0, 0, 1)); join('chip', [box('c', (-14, 14), (-24, 24), (-3, 3), 'silicon', 1)]+[box('l', (14, 26), (y-1.4, y+1.4), (-1, 1), 'gold') for y in range(-18, 24, 6)]).location = (-150, 150, 8)
out('touchscreen')

"""Generic teleoperated surgical robot: surgeon console at y = -430, patient cart and an abstract, sectioned body at y = 0. Original design; not a real product and not anatomically detailed."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
box('floor', (-330, 200), (-640, 330), (-172, -164), 'machined', 2)
# table and draped body with a hollow cavity
join('table', [box('t', (-70, 60), (-260, 210), (-66, -52), 'painted', 4), cyl('c', 22, -150, -66, 'machined', c=(-10, -30)), box('b', (-60, 40), (-100, 40), (-164, -150), 'painted', 3)])
bd = lathe('b', [(0, -50)]+[(150*math.cos(a), -50+122*math.sin(a)) for a in [math.pi/2*i/20 for i in range(1, 20)]]+[(0, 72)], 'accent', 96) if False else None
def dome(n, ry, rx, h, z0, mat, N=22): o = lathe(n, [(1, z0) if False else (0, z0), (1, z0)]+[(math.cos(math.pi/2*i/N)**.72, z0+h*math.sin(math.pi/2*i/N)) for i in range(1, N)]+[(0, z0+h)], mat, 80); o.data.transform(Matrix.Diagonal((rx, ry, 1, 1))); return o
body = dome('body', 170, 78, 116, -52, 'sand'); boolean(body, dome('i', 156, 66, 104, -46, 'mud')); cut_only(body, x=(0, 900)); drape = dome('drape', 186, 84, 121, -52, 'magnet_s'); boolean(drape, [dome('i', 170.4, 78.4, 116.4, -56, 'magnet_s'), cyl('win', 74, 0, 200, 'magnet_s'), box('c', (0, 900), (-900, 900), (-900, 900), 'magnet_s')]); drape.name = 'drape'
join('cavity', [dome('g', 120, 60, 30, -46, 'magnet_n'), shift(dome('g2', 40, 40, 34, -46, 'magnet_n'), 0, 62), shift(dome('g3', 34, 40, 40, -46, 'mud'), 0, -76)]); boolean(bpy.data.objects['cavity'], box('c', (0, 900), (-900, 900), (-900, 900), 'magnet_n'))
# target: ring standing on the tissue
ring = turn('ring', [(9 if False else 8+1.5*math.cos(a), 1.5*math.sin(a)) for a in [2*math.pi*i/16 for i in range(17)]], 'gold', 'X', 48); ring.location = (4, 0, -3)
# instruments: origin at the fixed point in the skin, shaft down -Z
for k in 'ab':
    join(f'shaft_{k}', [cyl('s', 2.5, -62, 92, 'steel', n=28), cyl('w', 3, -66, -60, 'dark_steel', n=28, bevel=.6)]); join(f'holder_{k}', [cyl('can', 4.6, -9, 34, 'machined', n=32), cyl('cf', 8, 30, 38, 'machined', n=32, bevel=1.5), box('rail', (-14, -6), (-5, 5), (30, 150), 'white', 2), box('hd', (-7, 7), (-7, 7), (34, 44), 'accent', 2)]); join(f'motor_{k}', [box('m', (-12, 9), (-8, 8), (92, 118), 'white', 3), cyl('mc', 5, 118, 124, 'accent', bevel=1)])
    join(f'wrist_{k}', [cyl('p', 3, -2.6, 2.6, 'machined', 'Y', n=24), box('y', (-1.8, 1.8), (-2.2, 2.2), (-8, 0), 'machined', .5)])
    for j in (0, 1): join(f'jaw_{k}{j}', [prism('j', [(-1.9, 0), (1.9, 0), (1.5, -7), (.4, -15), (-.4, -15), (-1.5, -7)], *((0, 1.3) if j else (-1.3, 0)), 'steel', 'X' if False else 'Y')])
join('scope', [cyl('s', 3.4, -36, 96, 'dark_steel', n=28), cyl('l', 2.6, -37, -35.5, 'glass_dark', n=24), cyl('can', 5.4, -8, 30, 'machined', n=32), box('m', (-14, 12), (-10, 10), (96, 122), 'white', 3), box('rl', (-16, -8), (-5, 5), (28, 124), 'white', 2)])
# cart: column, boom, and unit rods for the arm links
join('cart', [box('b', (-250, -150), (-70, 70), (-164, -140), 'painted', 6), cyl('c', 20, -140, 250, 'white', c=(-200, 0), bevel=3), box('bm', (-216, -110), (-88, 88), (244, 268), 'white', 6)]+[cyl('sh', 13, 226, 246, 'accent', c=(-124, y), bevel=2) for y in (-70, 0, 70)])
for k in 'abc':
    for j in (1, 2): join(f'link_{k}{j}', [cyl('l', 8.5 if j == 1 else 7, 0, 100, 'white', n=36)])
    for j in (0, 1): shift(lathe(f'joint_{k}{j}', [(0, -11), (7, -9), (11, 0), (7, 9), (0, 11)], 'accent', 36))
# console
cx, cy = -20, -430
join('console', [box('b', (cx-60, cx+40), (cy-62, cy+62), (-164, -148), 'painted', 6), box('p', (cx-58, cx-34), (cy-40, cy+40), (-150, 40), 'white', 8), box('hood', (cx-52, cx+24), (cy-36, cy+36), (40, 86), 'white', 10), box('eye', (cx+22, cx+30), (cy-20, cy+20), (52, 70), 'dark_steel', 3), box('arm', (cx+18, cx+34), (cy-60, cy+60), (-34, -26), 'painted', 3), box('r1', (cx-36, cx+30), (cy-60, cy-50), (-40, -24), 'white', 3), box('r2', (cx-36, cx+30), (cy+50, cy+60), (-40, -24), 'white', 3)])
join('screen', [box('s', (cx+30.2, cx+30.8), (cy-17, cy+17), (54, 68), 'magnet_s')])
for k in 'ab':
    s = -1 if k == 'a' else 1
    join(f'hand_{k}', [box('pm', (6, 34), (-8, 8), (-7, 7), 'white', 5), cyl('ar', 9, 32, 88, 'accent', 'X', bevel=2)]+[pipe('fi', [(10, 5, z), (0, 6, z), (-9, 3, z*.7)], 2.7, 'white', 12, (0, 0, 1)) for z in (5, 0)]+[pipe('th', [(12, -7, 2), (2, -8, 2), (-8, -3, 1)], 3, 'white', 12, (0, 0, 1))])
    join(f'grip_{k}', [cyl('g', 2.6, -12, 12, 'dark_steel', n=24, bevel=1), box('l1', (-10, 0), (1.8, 3.6), (-7, 7), 'gold', .8), box('l2', (-10, 0), (-3.6, -1.8), (-7, 7), 'gold', .8), shift(lathe('bl', [(0, -5), (4, -3.4), (5, 0), (4, 3.4), (0, 5)], 'accent', 24), -13)]); join(f'glink_{k}', [cyl('l', 2.4, 0, 100, 'machined', n=20)])
out('surgical-robot')

"""A parking lot of 24 cars (z = 0) and a car key cut open (z = 1000) with its battery, radio chip and the tiny start chip beside the blade."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(5); cols = ['white', 'concrete', 'graphite', 'accent', 'insulation', 'cast_aluminium', 'oxide']
box('lot', (-260, 170), (-300, 300), (-8, 0), 'gravel', 2); join('lines', [box('l', (x-26, x+26), (y-1, y+1), (0, .5), 'white') for x in (-180, -100, 20, 100) for y in range(-210, 211, 60)])
k = 0
for r, x in enumerate((-180, -100, 20, 100)):
    for c in range(6):
        nm = f'car_{k}'; o = mini_car(nm, 'cut_face' if k == 14 else cols[(k*5+r) % 7]); o.data.transform(Matrix.Scale(1.05, 4)); rot(o, -90 if r % 2 else 90, 'Z'); o.location = (x, -180+60*c, 0); k += 1
hx = 20; hy = -180+60*2; join('glow', [box('g', (x-2.5, x+1), (hy+s*6.8-2.6, hy+s*6.8+2.6), (7.6, 11.6), 'lamp') for x in (hx+23.6, hx-22) for s in (-1, 1)])
join('recorder', [box('b', (150, 164), (150, 186), (0, 22), 'dark_steel', 2), cyl('a', 1, 22, 58, 'steel', c=(157, 180), n=12), cyl('l', 3, 164, 165.5, 'cut_face', 'X', c=(160, 14), n=20)])
Z = 1000; pf = [(-70, -34), (20, -44), (52, -30), (62, 0), (52, 30), (20, 44), (-70, 34), (-84, 0)]
sh = prism('shell', [(y, Z+z) for y, z in pf], -18, 18, 'graphite', 'X', 6); boolean(sh, prism('i', [(y*.88-1, Z+z*.86) for y, z in pf], -13, 40, 'graphite', 'X')); sh.name = 'shell'
box('pcb', (-10, -7), (-66, 48), (Z-27, Z+27), 'grass', 1); cyl('battery', 21, -7, 0, 'steel', 'X', c=(-34, Z), n=56, bevel=1)
join('chip', [box('c', (-7, -2), (0, 22), (Z-9, Z+9), 'graphite', .8)]+[box('p', (-7, -6), (y, y+2), sorted((Z+s*9, Z+s*13)), 'gold') for s in (-1, 1) for y in (2, 7, 12, 17)]); join('antenna', [pipe('a', [(-6, 30, Z-22), (-6, 44, Z-20), (-6, 44, Z+20), (-6, 30, Z+22), (-6, 6, Z+22), (-6, 6, Z+18), (-6, 38, Z+15)], 1.2, 'copper', 10)])
join('button', [cyl('b', 10, 0, 8, 'cut_face', 'X', c=(0, 0), n=40, bevel=1.5)]).location = (6, 11, Z+0); join('blade', [box('b', (-3, 3), (56, 176), (Z-9, Z+9), 'steel', 1)]+[prism('t', [(176, Z-9), (186, Z-2), (186, Z+3), (176, Z+9)], -3, 3, 'steel', 'X')]+[box('n', (-3.3, 3.3), (90+17*i, 98+17*i), (Z+5, Z+9.4), 'dark_steel') for i in range(5)])
bpy.data.objects['button'].location = (2, 11, Z); box('tag', (-5, 3), (42, 56), (Z-5, Z+5), 'accent', 1.5)
rg = along_y('ring', [(24, 96), (31, 96), (31, 118), (24, 118), (24, 96)], 'copper', 72); shift(rg, 0, 0, Z); rg.name = 'ring'; join('lock', [box('l', (-60, 60), (130, 210), (Z-60, Z-36), 'painted', 4), box('l2', (-60, -36), (130, 210), (Z-60, Z+60), 'painted', 4)]); out('car-key-code')

"""A generic flight recorder cut open (z = 0) and the tail of a plane with the recorder inside (z = 1500)."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
b = box('case', (-52, 52), (-120, 30), (-34, 40), 'cable', 4); boolean(b, box('i', (-46, 46), (-114, 24), (-28, 34), 'cable', 2)); b.name = 'case'; cut_only(b, x=(0, 900)); join('boards', [box('p', (-42, -2), (-108, 16), (z, z+2), 'grass') for z in (-16, 4)]+[box('c', (-36+22*i, -20+22*i), (-98+26*j, -80+26*j), (z+2, z+6), 'graphite', .6) for z in (-16, 4) for i in range(2) for j in range(4) if i == 0]); box('plate', (-60, 60), (-130, 150), (-42, -34), 'cable', 2)
def tub(n, r0, r1, z0, z1, m): return m
cy = 92; sh = cyl('shell', 50, -32, 58, 'cable', c=(0, cy), n=96, bevel=4); boolean(sh, cyl('i', 41, -23, 49, 'cable', c=(0, cy), n=96)); sh.name = 'shell'; cut_only(sh, x=(0, 900))
ins = cyl('wool', 40.4, -22.4, 48.4, 'separator', c=(0, cy), n=96); boolean(ins, box('i', (-19, 19), (cy-19, cy+19), (-1, 27), 'separator', 2)); ins.name = 'wool'; cut_only(ins, x=(0, 900), face='separator')
join('memory', [box('b', (-17, -1), (cy-17, cy+17), (3+7*k, 4.4+7*k), 'grass') for k in range(3)]+[box('c', (-15, -.6), (cy-15+16*j, cy-2+16*j), (4.4+7*k, 7.4+7*k), 'accent', .5) for k in range(3) for j in range(2)])
join('beacon', [cyl('b', 9, -44, 30, 'steel', 'X', c=(158, 8), n=40, bevel=1.5), cyl('w', 3, 30, 33, 'gold', 'X', c=(158, 8), n=24)]); box('bracket', (-46, 26), (140, 152), (-34, 12), 'cable', 2)
box('hammer', (-60, 60), (30, 154), (0, 70), 'dark_steel', 3).location = (0, 0, 60); box('bench', (-160, 160), (-220, 260), (-60, -42), 'concrete', 3); box('seafloor', (-400, 300), (-600, 600), (-70, -42), 'sand', 3)
Z = 1500; f = lathe('fus', [(0, -330), (8, -326), (26, -270), (52, -170), (66, -60), (70, 60), (70, 240), (67, 240), (67, 60), (63, -58), (49, -166), (24, -262), (0, -300)], 'white', 64); rot(f, -90, 'X'); shift(f, 0, 0, Z); f.name = 'fuselage'; cut_only(f, x=(4, 900), z=(Z-60, Z+58)) if False else None
fu = bpy.data.objects['fuselage']; boolean(fu, box('hole', (0, 200), (-150, 120), (Z-46, Z+46), 'cut_face')); fu.name = 'fuselage'
join('fins', [prism('v', [(-190, Z+44), (-300, Z+24), (-352, Z+190), (-300, Z+196)], -5, 5, 'accent', 'X', 1.5)]+[prism('h', [(s*20, -210), (s*20, -290), (s*170, -340), (s*170, -300)][::(1 if s > 0 else -1)], Z+6, Z+14, 'white', 'Z', 1.5) for s in (-1, 1)]+[box('wn', (68, 71), (y, y+12), (Z+8, Z+28), 'glass_dark', 1) for y in range(140, 236, 26)])
join('mini', [box('b', (-10, 22), (-70, -8), (Z-24, Z+8), 'cable', 2), cyl('c', 17, Z-24, Z+14, 'cable', c=(6, 14), n=40, bevel=2), box('f', (-60, 50), (-140, 110), (Z-30, Z-25), 'cast_aluminium')]); out('black-box')

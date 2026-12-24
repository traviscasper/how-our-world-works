"""A street corner cut open. Pipes run away from the viewer under the road; the sewer also has a branch that leans downhill. Colors follow the common US marking code."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
g = box('ground', (-420, 0), (-330, 330), (-330, 0), 'mud'); PI = dict(power=(-196, -52, 0), phone=(-160, -44, 0), water=(-92, -110, 22), gas=(112, -92, 14), sewer=(10, -236, 40), storm=(196, -150, 34))
for k, (y, z, r) in PI.items():
    if r: boolean(g, cyl('h', r+5, -430, 40, 'mud', 'X', c=(y, z), n=48))
boolean(g, box('d', (-430, 40), (-216, -140), (-68, -30), 'mud')); g.name = 'ground'; cut_only(g, x=(-.5, 900), face='mud')
join('road', [box('r', (-420, .4), (-230, 230), (-12, 4), 'graphite'), box('b', (-420, .2), (-230, 230), (-30, -12), 'gravel')]+[box('w', (-420, .4), sorted((s*230, s*330)), (-10, 12), 'concrete', 1) for s in (-1, 1)]+[box('l', (-400+k*64, -366+k*64), (-3, 3), (4, 4.6), 'white') for k in range(7)])
box('duct', (-420, 1), (-214, -142), (-66, -32), 'concrete'); E_ = 46
join('power', [cyl('c', 7, -420, E_, 'cut_face', 'X', c=(y, z), n=24) for y, z in ((-204, -40), (-204, -57), (-187, -40), (-187, -57))]); join('phone', [cyl('c', 5.4, -420, E_+10, 'cable', 'X', c=(y, z), n=20) for y, z in ((-167, -40), (-152, -40), (-167, -56), (-152, -56))])
def hollow_x(n, y, z, r, w, m, x1): o = turn(n, [(r-w, -420), (r, -420), (r, x1), (r-w, x1), (r-w, -420)], m, 'X', 56); shift(o, 0, y, z); o.name = n; return o
hollow_x('water', *PI['water'], 5, 'accent', E_); hollow_x('gas', *PI['gas'], 3, 'gold', E_); hollow_x('sewer', *PI['sewer'], 6, 'grass', E_+8); hollow_x('storm', *PI['storm'], 5, 'oxide', E_)
cyl('water_in', 17, -420, 34, 'water', 'X', c=(-92, -110), n=40); s = cyl('sewer_in', 33.5, -420, 40, 'water', 'X', c=(10, -236), n=40); boolean(s, box('t', (-430, 60), (-60, 80), (-246, -190), 'water')); s.name = 'sewer_in'
join('branches', [pipe('s', [(12, -300, 8), (12, -300, -140), (12, -24, -212)], 11, 'grass', 24), pipe('s2', [(12, 300, 8), (12, 300, -140), (12, 44, -212)], 11, 'grass', 24)]); join('service', [pipe('w', [(-130, -92, -96), (-130, -92, -70), (-130, -262, -70), (-130, -262, 12)], 5, 'accent', 18)]); join('hydrant', [cyl('h', 8, 10, 40, 'cut_face', c=(-130, -262), n=28, bevel=2), cyl('c', 5, 40, 47, 'cut_face', c=(-130, -262), n=24, bevel=2), cyl('a', 4, -276, -248, 'gold', 'Y', c=(-130, 27), n=20)])
join('drain', [pipe('d', [(-60, 222, 0), (-60, 222, -90), (-60, 200, -140)], 10, 'oxide', 20), box('g', (-76, -44), (214, 230), (4, 5), 'dark_steel')]); join('manhole', [cyl('m', 22, 3.6, 5, 'dark_steel', c=(-26, 10), n=40), shift(turn('s', [(24, -200), (28, -200), (28, 4), (24, 4), (24, -200)], 'concrete', 'Z', 40), -26, 10, 0)]); cut_only(bpy.data.objects['manhole'], x=(-1, 900), face='concrete')
join('houses', [box('h', (x, x+110), (y, y+66), (12, 12+h), 'white', 2) for x, y, h in ((-400, -326, 150), (-270, 264, 190), (-400, 264, 120))]+[box('w', (x+110, x+111), (y+9+k*18, y+19+k*18), (30+j*32, 50+j*32), 'glass_dark') for x, y, n in ((-400, -326, 4), (-270, 264, 5)) for k in range(3) for j in range(n)]+[shift(tree('t', -36, y, 1.6), 0, 0, 12) for y in (-300, 290)]); mini_car('car', 'gold').location = (-60, 90, 4)
for k, m, y in (('power', 'cut_face', -196), ('phone', 'cable', -160), ('water', 'accent', -92), ('gas', 'lamp', 112), ('sewer', 'grass', 10), ('storm', 'oxide', 196)): join(f'mark_{k}', [box('p', (-400+j*44, -370+j*44), (y-3.4, y+3.4), (4, 5.2), m) for j in range(9)])
out('under-the-street')

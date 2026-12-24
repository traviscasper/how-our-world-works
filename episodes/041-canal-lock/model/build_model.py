"""Two-step gravity lock, sectioned lengthwise: sea on the left, lake on the right. Generic. Ship travels toward +Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
# levels: sea 0, middle 70, lake 140. chamber 1: y -150..150, chamber 2: 150..450
X0, XW = -110, -86; con = prism('lock', [(-190, -120), (640, -120), (640, 90), (450, 90), (450, 0), (450, 20), (170, 20), (170, -50), (-190, -50)], X0, 40, 'concrete'); 
wall = [prism('w', [(-190, -60), (640, -60), (640, 160), (150, 160), (150, 92), (-190, 92)], X0-24, XW, 'concrete'), prism('w2', [(450, -60), (640, -60), (640, 90), (450, 90)], XW, 40, 'concrete')]
# tunnels under the floors
for a, b, z in (((620, 78), (330, -8), 0), ((300, -8), (20, -78), 0)): pass
T1 = [(-20, 660, 104), (-20, 600, 60), (-20, 540, 0), (-20, 480, -22), (-20, 400, -26), (-20, 200, -26)]; T0 = [(-20, 230, -26), (-20, 160, -60), (-20, 120, -84), (-20, 20, -88), (-20, -120, -88)]
def smooth(P, n=8): V = [Vector(p) for p in P]; return [tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3)) for a, b, c, d in zip([V[0]]+V[:-2], V[:-1], V[1:], V[2:]+[V[-1]]) for t in [k/n for k in range(n)]]+[P[-1]]
for P in (T1, T0): boolean(con, sweep('t', smooth(P), circle(13, 28), 'forged', up=Vector((1, 0, 0))))
for y in (210, 270, 330, 390): boolean(con, cyl('p', 6, -34, 30, 'forged', c=(-20, y), n=24))
for y in (-100, -40, 20, 80): boolean(con, cyl('p', 6, -92, -40, 'forged', c=(-20, y), n=24))
con.name = 'lock'; cut_only(con, x=(-20, 900)); w = join('walls', wall); cut_only(w, x=(-20, 900))
# gates: leaves that swing about Z
def leaf(n, y, z0, z1): o = join(n, [box('g', (0, 66), (-4, 4), (z0, z1), 'accent', 1)]+[box('r', (2, 64), (-7, 7), (z, z+5), 'accent', 1) for z in range(int(z0)+6, int(z1)-6, 22)]+[cyl('h', 6, z0, z1+4, 'steel', n=24)]); o.location = (XW, y, 0)
leaf('gate_a', -150, -50, 86); leaf('gate_b', 160, 20, 86+68) if False else leaf('gate_b', 160, -50, 156); leaf('gate_c', 456, 20, 156)
for i, (y, z) in enumerate(((560, 18), (190, -36))): join(f'valve_{i}', [box('v', (-34, -6), (-3, 3), (-15, 15), 'gold', 1), cyl('s', 2, 15, 150, 'steel', c=(-20, 0), n=16)]).location = (0, y, z)
W = lambda n, y0, y1, z0: setattr(box(n, (XW+.5, -21), (y0, y1), (0, 100), 'water'), 'location', (0, 0, z0))
W('sea', -900, -150, -100); W('water_1', -150, 160, -49.5); W('water_2', 170, 450, 20.5); W('lake', 456, 1200, 90.5)
box('seabed', (X0-24, -20), (-900, -190), (-130, -100), 'sand'); box('hill', (X0-24, -20), (640, 1200), (-130, 90), 'mud'); box('land', (-420, X0-24), (-900, 150), (-130, 92), 'grass'); box('land2', (-420, X0-24), (150, 1200), (-130, 160), 'grass')
join('trees', [tree('t', x, y, 2.2) for x, y in ()]+[shift(tree('t', x, y, 2.4), z=z) for x, y, z in ((-200, -600, 92), (-260, -380, 92), (-190, -60, 92), (-250, 90, 92), (-200, 330, 160), (-270, 480, 160), (-190, 700, 160), (-240, 900, 160))]+[shift(building('b', (-230, -170), (170, 230), 50, 'white', 2), z=160)])
# ship: bow toward +Y, waterline at z = 0, 230 long
S = [(-115, 0, 4, 20, 26, 5), (-105, 0, 2, 25, 28, 5), (-60, 0, 0, 27, 30, 6), (50, 0, 0, 27, 30, 6), (85, 0, 2, 20, 28, 4), (108, 0, 6, 7, 24, 2.4), (117, 0, 9, 1.5, 21, 2)]
h = loft('ship', S, 'cut_face', 40); h.data.transform(Matrix.Rotation(math.pi/2, 4, 'Z')); boolean(h, box('t', (-90, 90), (-200, 200), (22, 90), 'machined')); up = copy(h, 'up'); boolean(up, box('l', (-90, 90), (-200, 200), (-90, 1), 'painted')); boolean(h, box('u', (-90, 90), (-200, 200), (1, 90), 'cut_face'))
for s in up.material_slots: s.material = bpy.data.materials['painted'] if s.material.name == 'cut_face' else s.material
import random; random.seed(3); cb = [box('c', (-23+11.6*i, -23+11.6*i+11), (y, y+23.4), (22+10.6*k, 32+10.6*k), random.choice(('accent', 'gold', 'cut_face', 'white', 'magnet_s', 'grass')), .4) for y in (-58, -33, -8, 17, 42) for i in range(4) for k in range(3 if y < 40 else 2)]
sh = join('ship', [h, up]+cb+[box('br', (-20, 20), (-98, -74), (22, 78), 'white', 1.5), box('bw', (-24, 24), (-94, -73.4), (70, 76), 'glass_dark'), cyl('f', 6, 78, 96, 'accent', c=(0, -90), n=30), cyl('m', 1.4, 22, 66, 'steel', c=(0, 92), n=12)]); sh.name = 'ship'; sh.location = (-54, 0, 0)
out('canal-lock')

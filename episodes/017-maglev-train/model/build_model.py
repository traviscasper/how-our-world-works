"""Generic superconducting maglev: car, two magnet trucks and a U-shaped guideway. Track runs along X, nose at +X. Sectioned at x = 60. Not to scale: the air gaps are enlarged."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
CX = 60
st = [(-420, 0, 78, 62, 58, 5), (-300, 0, 78, 62, 58, 5), (120, 0, 78, 62, 58, 5), (190, 0, 74, 60, 54, 4.4), (260, 0, 63, 54, 43, 3.6), (330, 0, 48, 43, 28, 3), (385, 0, 36, 28, 16, 2.6), (410, 0, 30, 10, 6, 2.2)]
body = loft('body', st, 'white', 64, glass=lambda x, a: (abs(((a+90) % 180)-90) < 9 and a not in () and (a < 9 or a > 351 or abs(a-180) < 9) and x < 150) or (x > 214 and x < 262 and 48 < a < 132)); inner = loft('i', [(-416, 0, 80, 57, 52, 5), (-300, 0, 80, 57, 52, 5), (120, 0, 80, 57, 52, 5), (180, 0, 77, 54, 47, 4.4), (240, 0, 68, 46, 34, 3.6)], 'insulation', 64, gmat='insulation')
boolean(body, inner); body.name = 'body'; section(body, x=(CX, 900))
stripe = loft('s', [(x, y, z-1, w+.7, .01, 5) if False else (x, y, z, w+.6, h+.6, e) for x, y, z, w, h, e in st], 'accent', 64); boolean(stripe, loft('i', [(x, y, z, w-1, h-1, e) for x, y, z, w, h, e in st], 'accent', 64, gmat='accent')); boolean(stripe, [box('c', (-900, 900), (-90, 90), (52, 300), 'accent'), box('c', (-900, 900), (-90, 90), (-90, 44), 'accent')]); stripe.name = 'stripe'; section(stripe, x=(CX, 900), face='accent')
seat = [];
for x in range(-380, 50, 34):
    for y in (-42, -24, 18, 36): seat += [box('s', (x, x+17), (y-7.5, y+7.5), (48, 55), 'painted', 1.5), box('b', (x-3, x+3), (y-7.5, y+7.5), (52, 84), 'painted', 1.5), box('h', (x-2, x+3), (y-5, y+5), (84, 91), 'accent', 1)]
join('seats', seat+[box('fl', (-412, CX), (-56, 56), (41, 45), 'steel')])
for i, x in enumerate((-330, -60)):
    t = [box('f', (x-88, x+88), (-34, 34), (4, 15), 'forged', 2)]
    for s in (-1, 1):
        t.append(box('cr', (x-90, x+90), sorted((s*48, s*60)), (-8, 30), 'cast_aluminium', 3))
        for k in range(3): t.append(prism('m', [(x-60+60*k+24*math.copysign(abs(math.cos(a))**.5, math.cos(a)), 11+15*math.copysign(abs(math.sin(a))**.5, math.sin(a))) for a in [2*math.pi*j/36 for j in range(36)]], *sorted((s*60, s*62.5)), 'magnet_n' if k % 2 == 0 else 'magnet_s', 'Y'))
    for y in (-26, 26): t += [cyl('sp', 8, 15, 24, 'rubber', c=(x+dx, y), n=24) for dx in (-50, 50)]
    join(f'truck_{i}', t)
    for j, (dx, s) in enumerate(((-66, -1), (-66, 1), (66, -1), (66, 1))): w = join(f'wheel_{i}{j}', [turn('w', [(7, -6), (15, -7), (17, -5), (17, 5), (15, 7), (7, 6), (7, -6)], 'rubber', 'Z', 40), cyl('h', 7.4, -5, 5, 'machined', n=30), box('k', (-6, 6), (-1.5, 1.5), (-5.6, 5.6), 'dark_steel')]); rot(w, 90, 'X'); w.location = (x+dx, s*30, -1)
L0, L1 = -420, 460
for s, n in ((1, 'near'), (-1, 'far')):
    q = box(f'wall_{n}', (L0, L1), sorted((s*80, s*112)), (-34, 44), 'concrete', 1.5); section(q, x=(CX, 900))
section(box('track', (L0, L1), (-112, 112), (-52, -34), 'concrete', 1.5), x=(CX, 900)); section(join('runway', [box('r', (L0, L1), sorted((s*20, s*40)), (-34, -18), 'concrete', 1) for s in (-1, 1)]), x=(CX, 900)); 
def ring(rx, rz, w, t, z=0): 
    P = lambda a, k: (k*rx*math.copysign(abs(math.cos(a))**.55, math.cos(a)), z+k*rz*math.copysign(abs(math.sin(a))**.55, math.sin(a))); A = [2*math.pi*j/36 for j in range(36)]; o = prism('r', [P(a, 1) for a in A], -t, t, 'copper', 'Y'); boolean(o, prism('i', [P(a, 1-w) for a in A], -t-2, t+2, 'copper', 'Y')); return o
src = join('src', [ring(16, 20, .34, 1.8, 11)]); fig = join('fig', [ring(14, 9, .42, 1.2, 21), ring(14, 9, .42, 1.2, 1)])
for s, n in ((1, 'n'), (-1, 'f')):
    for i in range(22):
        x = L0+20+40*i; a = bpy.data.objects.new(f'push_{n}{i}', src.data); bpy.context.collection.objects.link(a); a.location = (x, s*76, 0); b = bpy.data.objects.new(f'lift_{n}{i}', fig.data); bpy.context.collection.objects.link(b); b.location = (x, s*72.4, 0)
for o in (src, fig): bpy.data.objects.remove(o)
for i in range(4): join(f'post_{i}', [cyl('p', 15, -190, -52, 'concrete', n=40), box('c', (-22, 22), (-70, 70), (-68, -52), 'concrete', 3)]).location = (-320+240*i, 0, 0)
out('maglev-train')

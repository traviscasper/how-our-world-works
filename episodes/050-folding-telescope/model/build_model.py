"""A folding telescope with 18 six-sided mirrors, a five-layer sunshade and a rocket nose. It follows the way NASA's Webb telescope folds, in a simplified form of our own."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
R = 25; HX = [(q, r) for q in range(-2, 3) for r in range(-2, 3) if 0 < max(abs(q), abs(r), abs(q+r)) <= 2]; HX.sort(); print(len(HX)); s3 = math.sqrt(3)
for i, (q, r) in enumerate(HX):
    y, z = 1.5*R*q, s3*R*(r+q/2)+40; a = [math.pi/3*k for k in range(6)]
    join(f'tile_{i}', [prism('t', [((R-.9)*math.cos(k), (R-.9)*math.sin(k)) for k in a], 0, 3, 'gold', 'X', .5), cyl('m', 5, -8, 0, 'dark_steel', 'X', c=(0, 0), n=20)]+[cyl('ac', 1.3, -8, 0, 'copper', 'X', c=(14*math.cos(k), 14*math.sin(k)), n=10) for k in (.5, 2.6, 4.7)]).location = (0, y, z)
def frame(n, y0, y1, h0, h1): join(n, [box('b', (-13, -8), (y0, y1), (z-2, z+2), 'steel', .6) for z in (h0, (h0+h1)/2, h1)]+[box('c', (-13, -8), (y-2, y+2), (h0, h1), 'steel', .6) for y in (y0+2, y1-2)])
frame('back', -52, 52, -46, 126); w = 1.5*R
for s, n in ((-1, 'wing_l'), (1, 'wing_r')): frame(n, *sorted((s*2, s*46)), -22, 102); bpy.data.objects[n].location = (0, s*56, 0)
join('second', [cyl('m', 9, -2, 2, 'gold', 'X', c=(0, 0), n=36), cyl('b', 10, 2, 8, 'dark_steel', 'X', c=(0, 0), n=36)]).location = (150, 0, 40)
for i in range(3): cyl(f'boom_{i}', 1.5, 0, 100, 'graphite', n=12)
join('hub', [cyl('h', 10, -12, 14, 'graphite', 'X', c=(0, 40), n=36, bevel=1)]); join('body', [box('b', (-34, 34), (-30, 30), (-122, -88), 'painted', 3), cyl('n', 7, -88, -46, 'graphite', c=(-8, 0), n=24), box('p', (-150, -36), (-22, 22), (-112, -110), 'accent', .5)])
for i in range(5):
    k = 1-.05*i; join(f'shade_{i}', [prism('s', [(170*k, 0), (70*k, 118*k), (-90*k, 118*k), (-150*k, 0), (-90*k, -118*k), (70*k, -118*k)], -.5, .5, ('white', 'separator', 'insulation', 'insulation', 'magnet_n')[4-i], 'Z')]).location = (0, 0, -84+5.5*(i))
def shell(n, sx): 
    P = [(88, -150), (88, 130), (76, 190), (46, 250), (14, 282), (0, 286), (0, 281), (12, 277), (42, 246), (71, 187), (83, 129), (83, -150), (88, -150)]; P[5] = (.5, 286); P[6] = (.5, 281); o = turn(n, P, 'white', 'Z', 72); boolean(o, box('c', (-200, 200), sorted((sx*.6, -sx*400)), (-200, 400), 'cut_face')); boolean(o, box('d', (3, 400), (-200, 200), (-200, 400), 'cut_face')); o.name = n; return o
shell('fair_l', -1); shell('fair_r', 1); out('folding-telescope')

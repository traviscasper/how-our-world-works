"""A storm radar in its dome on a tower, a thundercloud 7 units away and a small town. The dome is cut open so the dish shows."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
RY = -300; box('ground', (-420, 420), (-480, 480), (-18, 0), 'grass', 6)
leg = [pipe('l', [(a*34, RY+b*34, 0), (a*25, RY+b*25, 112)], 3.4, 'steel', 12) for a in (-1, 1) for b in (-1, 1)]; br = []
for z0, z1 in ((4, 56), (58, 110)):
    w0, w1 = 34-9*z0/112, 34-9*z1/112
    for s in (-1, 1): br += [pipe('b', [(s*w0, RY-w0, z0), (s*w1, RY+w1, z1)], 1.6, 'steel', 8), pipe('b', [(s*w0, RY+w0, z0), (s*w1, RY-w1, z1)], 1.6, 'steel', 8), pipe('b', [(-w0, RY+s*w0, z0), (w1, RY+s*w1, z1)], 1.6, 'steel', 8), pipe('b', [(w0, RY+s*w0, z0), (-w1, RY+s*w1, z1)], 1.6, 'steel', 8)]
join('tower', leg+br+[cyl('d', 44, 112, 119, 'concrete', c=(0, RY), n=64)])
A = [math.radians(a) for a in range(-48, 91, 6)]; A[-1] = math.radians(89.5); pf = [(58*math.cos(a), 58*math.sin(a)) for a in A]+[(55*math.cos(a), 55*math.sin(a)) for a in A[::-1]]; dome = turn('dome', pf+pf[:1], 'white', 'Z', 72); shift(dome, 0, RY, 162); boolean(dome, box('k', (4, 200), (RY-200, RY+200), (0, 400), 'cut_face')); dome.name = 'dome'
cyl('pedestal', 9, 119, 156, 'dark_steel', c=(0, RY), n=32, bevel=1)
R = 40; pr = [(r, 14*(r/R)**2) for r in range(0, 41, 4)]; d = turn('d', [(r, z) for r, z in pr]+[(r, z-2.5) for r, z in pr[::-1]], 'gold', 'X', 72); rot(d, 90, 'Z')
join('dish', [d, box('k', (-6, 6), (-10, 2), (-8, 8), 'painted', 2), cyl('h', 5, 26, 34, 'cut_face', 'Y', c=(0, 0), n=24, bevel=1)]+[pipe('s', [(R*.86*math.cos(a), 11, R*.86*math.sin(a)), (0, 29, 0)], 1, 'steel', 8) for a in (.5, 2.6, 4.71)]).location = (0, RY, 166)
random.seed(9); puff = lambda x, y, z, r, m='white': shift(lathe('p', [(r*math.cos(a), r*math.sin(a)*.86) for a in [math.radians(k) for k in range(-90, 91, 15)]], m, 24), x, y, z)
join('cloud', [puff(-10+random.uniform(-70, 50), 210+y, z+random.uniform(-8, 8), r) for y, z, r in ((-110, 285, 50), (-60, 300, 66), (0, 315, 78), (60, 305, 70), (116, 288, 52), (-40, 365, 62), (24, 385, 70), (70, 360, 54), (0, 430, 54), (-90, 340, 44), (100, 335, 46))]); join('cloud_low', [puff(random.uniform(-60, 50), 210+y, 252, r, 'concrete') for y, r in ((-100, 34), (-50, 44), (0, 48), (50, 46), (100, 36))])
join('town', [box('b', (x-15, x+15), (y-15, y+15), (0, h), 'white', 1) for x, y, h in ((60, 130, 22), (110, 170, 34), (50, 210, 26), (120, 240, 20), (70, 290, 30), (-60, 160, 28), (-90, 250, 24), (0, 330, 20))]+[tree('t', x, y) for x, y in ((150, 60), (120, -60), (-120, 20), (140, 330), (60, -140), (-200, 200), (150, -240))]); out('weather-radar')

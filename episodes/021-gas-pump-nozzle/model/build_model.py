"""Automatic shut-off fuel nozzle, sectioned, over a filler neck and tank. Teaching layout: parts are rearranged into one plane."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
CX = dict(x=(0, 900)); ax = [190, 175, 150, 120, 100, 80, 62, 50, 40, 30, 18, 0]; path = [(0, y, 0) for y in ax]+[tuple(p) for p in bezier([(0, -10, 0), (0, -70, 0), (0, -95, -40), (0, -95, -90)], 16)]+[(0, -95, -110), (0, -95, -135), (0, -95, -150)]
N = len(path)-1; at = {y: i/N for i, y in enumerate(ax)}
def tab(T): return lambda u: circle(next(a[1]+(b[1]-a[1])*(u-a[0])/(b[0]-a[0]) for a, b in zip(T, T[1:]) if a[0]-1e-6 <= u <= b[0]+1e-6), 48)
o = sweep('nozzle', path, tab([(0, 27), (at[18], 27), (at[0], 21), (18/N, 13.5), (1, 12.5)]), 'machined'); inn = sweep('i', [(0, 195, 0)]+path[1:-1]+[(0, -95, -156)], tab([(0, 14), (at[80], 14), (at[50], 7), (at[40], 7), (at[18], 11), (at[0], 11), (1, 10)]), 'forged')
bon = cyl('bonnet', 22, 0, 66, 'machined', c=(0, 100), n=64, bevel=2); boolean(bon, cyl('b', 14.6, -2, 58, 'forged', c=(0, 100), n=64)); boolean(bon, cyl('i2', 14, 60, 140, 'forged', 'Y', c=(0, 0), n=48))
boolean(o, inn); boolean(o, cyl('vb', 14.6, -16, 60, 'forged', c=(0, 100), n=64)); boolean(o, cyl('gl', 3.4, -60, 0, 'forged', c=(0, 100), n=24)); cut_only(o, **CX); cut_only(bon, **CX)
hs = cyl('housing', 34, 28, 74, 'cast_aluminium', c=(0, 32), n=80, bevel=3); boolean(hs, cyl('u', 29, 52, 69, 'dark_steel', c=(0, 32), n=80)); boolean(hs, cyl('d', 29, 33, 50.5, 'dark_steel', c=(0, 32), n=80)); boolean(hs, cyl('m', 27, 48, 54, 'dark_steel', c=(0, 32), n=80)); cut_only(hs, **CX)
cut_only(lathe('diaphragm', [(0, -1.2), (12, -1.2), (18, .6), (24, -.6), (28.6, -.6), (28.6, .8), (24, .8), (18, 2), (12, 1.2), (0, 1.2)], 'rubber', 64), **CX); bpy.data.objects['diaphragm'].location = (0, 32, 51)
join('pin', [cyl('p', 2.6, -88, 0, 'gold', c=(5, 0), n=20), cyl('h', 5, -4, 0, 'gold', c=(5, 0), n=24), box('ft', (1, 9), (-6, 6), (-92, -86), 'gold', 1)]).location = (0, 32, 50)
join('suction_tubes', [pipe('t', [(1, 38, 6), (1, 38, 20)]+bezier([(1, 38, 24), (1, 38, 30), (1, 68, 34), (1, 68, 56)], 10)+[(1, 62, 62)], 2.3, 'copper', 14), pipe('s', [(1, 2, 62), (1, -6, 62)]+bezier([(1, -14, 62), (1, -40, 60), (1, -30, 6), (1, -50, -6)], 12)+[tuple(p) for p in bezier([(1, -58, -10), (1, -80, -22), (1, -88, -50), (1, -88, -90)], 10)]+[(1, -88, -120), (1, -88, -140)], 2.3, 'copper', 14)])
join('valve', [cyl('pl', 14, -14.5, 15, 'accent', n=56, bevel=1), cyl('st', 3, -46, -14, 'steel', n=24)]).location = (0, 100, 0)
sweep('spring', [(11*math.cos(t), 11*math.sin(t), 100*t/(2*math.pi*6)) for t in [2*math.pi*6*i/160 for i in range(161)]], circle(1.5, 8), 'gold', up=Vector((0, 0, 1))).location = (0, 100, 15)
prism('lever', [(-10, -5), (60, -6), (130, -10), (162, -16), (164, -9), (132, -2), (60, 2), (-10, 3)], -7, 9, 'painted', 'X', 1.5).location = (0, 32, -47)
shift(sweep('guard', [(0, 176, -20)]+bezier([(0, 186, -60), (0, 180, -110), (0, 120, -112), (0, 60, -112)], 14)+bezier([(0, 30, -112), (0, 10, -108), (0, 8, -70), (0, 10, -26)], 10), circle(6, 20), 'rubber'), x=-12)
pipe('hose', [(0, 186, 0), (0, 210, 0)]+bezier([(0, 230, 0), (0, 300, 0), (0, 320, -60), (0, 320, -160)], 18), 22, 'rubber', 36)
nk = cyl('neck', 32, -190, -112, 'painted', c=(0, -95), n=64); boolean(nk, cyl('i', 27, -200, -100, 'dark_steel', c=(0, -95), n=64)); tk = box('tank', (-90, 90), (-250, 60), (-360, -186), 'painted', 14); boolean(tk, box('i', (-84, 84), (-244, 54), (-354, -192), 'dark_steel', 10)); boolean(tk, cyl('h', 27, -230, -150, 'dark_steel', c=(0, -95), n=64)); cut_only(nk, **CX); cut_only(tk, **CX)
box('fuel_tank', (-83, -1), (-243, 53), (0, 100), 'water').location = (0, 0, -353); n2 = cyl('fuel_neck', 26.6, 0, 100, 'water', n=48); boolean(n2, box('c', (-1, 90), (-90, 90), (-10, 200), 'water')); n2.name = 'fuel_neck'; n2.location = (0, -95, -196)
out('gas-pump-nozzle')

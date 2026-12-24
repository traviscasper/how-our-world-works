"""Contactless card in layers over a payment reader with its coil. The card is about 5 times too thick and the coil has fewer turns than a real one. Generic, no brand or numbers."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
def rr(w, h, r, n=8, z=None): return [(sx*(w-r)+r*math.cos(a), sy*(h-r)+r*math.sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, math.pi/2), (-1, -1, math.pi), (1, -1, 3*math.pi/2)) for a in [a0+math.pi/2*k/n for k in range(n+1)]]
# card: long side along Y, lies flat, layers are separate parts with origins at the card centre
CW, CH = 54, 86
f = prism('front', rr(CW, CH, 7), 0, 1.6, 'accent', 'Z', .5); boolean(f, prism('win', [(x*.98, y-46) for x, y in rr(13, 12, 3)], -3, 6, 'accent', 'Z')); f.name = 'front'
deco = [prism('s', [(x-30, y+30) for x, y in rr(3, 40, 2)], 1.6, 1.9, 'white', 'Z'), prism('s2', [(x-18, y+18) for x, y in rr(3, 28, 2)], 1.6, 1.9, 'white', 'Z')]+[shift(turn('w', [(7+7*k, 0), (9.4+7*k, 0), (9.4+7*k, .3), (7+7*k, .3), (7+7*k, 0)], 'white', 'Z', 48), 32, 58, 1.6) for k in range(2)]; join('print', deco)
prism('inlay', rr(CW, CH, 7), 0, 1.2, 'white', 'Z', .3); prism('back', rr(CW, CH, 7), 0, 1.6, 'painted', 'Z', .5)
def coil(n, turns, w0, h0, gap, r, mat, z=0):
    P = [];
    for k in range(turns):
        a, b = w0-gap*k, h0-gap*k; ring = rr(a, b, 9, 6); P += [(x*(1-0), y, z) for x, y in ring]
    return sweep(n, P, circle(r, 8), mat, up=Vector((0, 0, 1)))
cl = coil('card_coil', 4, 49, 81, 3.6, .9, 'copper', 1.6); lead = pipe('ld', [(0, -72, 1.7), (0, -64, 1.7), (0, -55, 1.7)], .9, 'copper', 8, (1, 0, 0)); lead2 = pipe('l2', [(37, -46, 1.7), (24, -46, 1.7), (9, -46, 1.7)], .9, 'copper', 8, (0, 0, 1)); join('card_coil', [cl, lead, lead2])
c = [prism('b', [(x, y) for x, y in rr(12.5, 11.5, 3)], 0, 1.8, 'gold', 'Z', .3)]; join('contacts', c); join('chip', [box('d', (-6, 6), (-6, 6), (-1.6, .2), 'silicon', .3)]+[box('p', (x-1, x+1), (y-1, y+1), (-.2, .4), 'gold') for x in (-8, 8) for y in (-6, 0, 6)])
for n in ('contacts', 'chip'): bpy.data.objects[n].location = (0, -46, 0)
# reader: case sectioned at x = 0, coil just under its top, board and battery inside
cs = prism('case', rr(70, 112, 14), -52, -4, 'painted', 'Z', 4); boolean(cs, prism('i', rr(64, 106, 10), -46, -9, 'dark_steel', 'Z')); cs.name = 'case'; section(cs, x=(0, 900))
coil('reader_coil', 5, 56, 92, 4.6, 1.5, 'copper', -14); join('board', [box('b', (-60, -1), (-100, 100), (-34, -31), 'grass', .5)]+[box('i', (-44, -20), (y-12, y+12), (-31, -25), 'dark_steel', .8) for y in (-60, 0, 58)]+[box('c', (-16, -8), (y-3, y+3), (-31, -27), 'gold', .4) for y in range(-84, 90, 21)]+[box('m', (-14, -3), (-22, 22), (-31, -20), 'silicon', 1)]); join('legs', [cyl('l', 1.4, -31, -14, 'copper', c=(-20, y), n=10) for y in (-90, 90)])
prism('screen', [(x, y+150) for x, y in rr(46, 26, 6)], -20, -12, 'glass_dark', 'Z', 1) if False else None
join('stand', [prism('b', rr(82, 128, 18), -60, -52, 'machined', 'Z', 2)]); prism('lamp', [(x+0, y+100) for x, y in rr(20, 3, 2.6)], -4, -2.6, 'lamp', 'Z')
out('contactless-card')

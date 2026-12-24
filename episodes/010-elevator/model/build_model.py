"""Traction elevator in a cut-open shaft. 1 unit = 1.25 cm. +X is the open front. Moving parts have their origin where the animation needs it."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); FL = 230
sh = box('shaft', (-120, 120), (-155, 155), (-60, 960), 'concrete'); boolean(sh, box('i', (-104, 140), (-139, 139), (-40, 790), 'concrete')); boolean(sh, box('i2', (-104, 140), (-139, 139), (812, 944), 'white'))
boolean(sh, [box('s', (-60, 60), (y-14, y+14), (780, 820), 'concrete') for y in (-30, 95)]+[box('s3', (-12, 40), (-131, -109), (780, 820), 'concrete')]); section(sh, x=(70, 400)); bpy.data.objects.remove(bpy.data.objects['shaft_full']); bpy.data.objects['shaft_cut'].name = 'shaft'
join('floors', [box('f', (-104, -98), (-139, 139), (FL*i-6, FL*i), 'painted') for i in range(4)]+[box('dr', (-104, -100), (-62, 2), (FL*i, FL*i+165), 'machined', 1) for i in range(3)]+[box('dg', (-100.2, -99.4), (-30.6, -29.4), (FL*i, FL*i+165), 'dark_steel') for i in range(3)]+[box('nb', (-102, -99), (14, 26), (FL*i+70, FL*i+92), 'dark_steel', 1) for i in range(3)])
def rail(y, x0=-104, h=775): return [box('rb', (x0, x0+4), (y-9, y+9), (-40, h), 'steel'), box('rw', (x0+4, x0+26), (y-2.4, y+2.4), (-40, h), 'steel')]
join('rails', rail(-88)+rail(28)+rail(72, -104)+rail(118, -104))
# car: origin at floor level
w = [box('fl', (-52, 62), (-92, 32), (-8, 0), 'dark_steel', 1), box('rf', (-52, 62), (-92, 32), (170, 178), 'dark_steel', 1), box('bk', (-52, -48), (-92, 32), (0, 170), 'machined'), box('sl', (-48, 62), (-92, -88), (0, 170), 'machined'), box('sr', (-48, 62), (28, 32), (0, 170), 'machined'), box('hr', (-46, -43), (-84, 24), (72, 77), 'steel', 1), box('lt', (-30, 44), (-62, 2), (166, 170.4), 'white')]
w += [box('xh', (-20, 20), (-98, 38), (184, 198), 'painted', 2), box('u1', (-14, 14), (-98, -93), (-26, 190), 'painted'), box('u2', (-14, 14), (33, 38), (-26, 190), 'painted'), box('pl', (-70, 40), (-100, 40), (-26, -12), 'painted', 2)]
for y in (-88, 28): w += [prism('hs', [(y+s*20, -62), (y+s*20, -26), (y+s*9, -26), (y+s*15, -62)], -98, -72, 'painted') for s in (-1, 1)]+[box('hb', (-98, -60), (y-20, y+20), (-26, -18), 'painted')]
join('car', w)
for i, y in enumerate((-88, 28)):
    for s, n in ((-1, 'a'), (1, 'b')): prism(f'wedge_{i}{n}', [(y+s*4, -60), (y+s*12.6, -60), (y+s*8, -30), (y+s*4, -30)], -97, -73, 'copper')
link = box('linkage', (-90, -70), (-86, 26), (-70, -64), 'forged', 1); box('lever', (-88, 30), (-124, -117), (-68, -62), 'forged', 1)
def person(n, x, y, m): return join(n, [lathe('b', [(0, 0), (10, 0), (12, 30), (15, 72), (17, 96), (13, 108), (5, 112), (0, 112)], m, 32), lathe('h', [(0, 113), (6, 115), (9.5, 123), (8.5, 132), (4, 138), (0, 139)], 'separator', 32)])
person('person_a', 0, 0, 'accent').location = (0, -58, 0); person('person_b', 0, 0, 'painted').location = (10, -8, 0)
cw = [box('c', (-24, 24), (74, 116), (12*i, 12*i+11), 'cast_iron', 1) for i in range(11)]+[box('t', (-28, 28), (70, 120), (134, 142), 'painted', 1), box('b', (-28, 28), (70, 120), (-8, -1), 'painted', 1), box('l', (-6, 6), (70, 74), (-1, 135), 'painted'), box('r', (-6, 6), (116, 120), (-1, 135), 'painted')]; join('counterweight', cw)
for i in range(5):  # ropes hang from z=0 downward, 100 long; the animation scales them
    x = -16+8*i
    for n, y in (('rope_car', -30), ('rope_cw', 95)): cyl(f'{n}_{i}', 1.9, -100, 0, 'forged', c=(0, 0), n=10).location = (x, y, 880)
join('rope_top', [sweep('r', [(-16+8*i, 32.5-62.5*math.cos(a), 880+62.5*math.sin(a)) for a in [math.pi*k/40 for k in range(41)]], circle(1.9, 10), 'forged') for i in range(5)])
R = 62.5; sv = turn('sv', [(R-1.5, -22), (R+2, -22), (R+2, -20), (R-1.5, -18), (R-1.5, 18), (R+2, 20), (R+2, 22), (R-1.5, 22), (R-10, 22), (R-10, -22), (R-1.5, -22)], 'forged'); sp = [prism('s', [(12, -5), (R-8, -4), (R-8, 4), (12, 5)], -8, 8, 'forged') for _ in range(6)]
for i, o in enumerate(sp): o.data.transform(Matrix.Rotation(math.pi*i/3, 4, 'X'))
sheave = join('sheave', [sv, cyl('hub', 15, -24, 26, 'steel', 'X', bevel=2)]+sp); sheave.location = (0, 32.5, 880)
mo = [cyl('m', 46, -92, -32, 'painted', 'X', c=(32.5, 880), bevel=4), box('st', (-96, -28), (-18, 83), (812, 822), 'dark_steel', 2), box('leg', (-88, -36), (0, 65), (820, 850), 'painted', 2)]+[box('fin', (-88, -36), (32.5-48, 32.5+48), (880-1, 880+1), 'painted')]; join('motor', mo)
gv = turn('g', [(16, -4), (19, -4), (17.5, 0), (19, 4), (16, 4), (13, 4), (13, -4), (16, -4)], 'copper', n=64); join('governor', [gv, cyl('gh', 4, -8, 8, 'steel', 'X')]+[box('a', (-2, 2), (-14, 14), (-2, 2), 'steel')]).location = (14, -120.5, 850)
for i, s in enumerate((-1, 1)): b = join(f'flyweight_{i}', [cyl('f', 4.5, 5, 10, 'steel', 'X', bevel=1)]); b.location = (14, -120.5, 850)
box('gov_stand', (-6, 2), (-134, -107), (812, 852), 'painted', 1); join('gov_rope', [cyl('g1', 1.1, 0, 850, 'steel', c=(14, -120.5-17.5), n=10), cyl('g2', 1.1, 0, 850, 'steel', c=(14, -120.5+17.5), n=10)]); turn('gov_tension', [(12, -3), (18, -3), (18, 3), (12, 3), (12, -3)], 'copper', n=48).location = (14, -120.5, 0)
def spring(n, y, r): return join(n, [sweep('s', [(r*math.cos(a), y+r*math.sin(a), -40+6.5*a/6.283) for a in [2*math.pi*8*i/220 for i in range(221)]], circle(2.6, 10), 'steel', up=Vector((0, 0, 1))), cyl('p', r+4, 12, 16, 'painted', c=(0, y), n=40)])
spring('buffer_car', -30, 16); spring('buffer_cw', 95, 13)
for i in range(4): pass
export(os.path.join(R0, 'assets/models/elevator.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/elevator.glb'))//1024, 'KB')

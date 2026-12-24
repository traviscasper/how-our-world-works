"""One liquid-cooled rack hall, sectioned: power room, racks, one server tray and chip, cooling plant. Generic, along +Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
# hall shell
sh = box('hall', (-330, 60), (-190, 250), (-14, 190), 'white', 2); boolean(sh, box('i', (-320, 90), (-180, 240), (0, 180), 'white')); cut_only(sh, x=(20, 900)); box('ground', (-420, 160), (-560, 560), (-40, -14), 'grass', 2)
# racks: three rows of four; the front one is hollow so a tray can slide out
def rack(n, x, y, hollow=False):
    o = [box('f', (x-36, x+36), (y-22, y-20), (0, 150), 'dark_steel'), box('f', (x-36, x+36), (y+20, y+22), (0, 150), 'dark_steel'), box('t', (x-36, x+36), (y-22, y+22), (148, 152), 'dark_steel', 1), box('b', (x-36, x+36), (y-22, y+22), (0, 5), 'dark_steel')]
    for k in range(11):
        z = 12+12.2*k
        if hollow and k == 5: continue
        o += [box('s', (x-33, x+33), (y-19.6, y+19.6), (z, z+10.6), 'painted', .6)]+[box('l', (x+33, x+33.6), (y-16+5*q, y-13+5*q), (z+7, z+8.4), 'magnet_s' if (k*3+q) % 4 else 'gold') for q in range(4)]+[box('v', (x+33, x+33.4), (y-17, y+16), (z+2, z+5), 'dark_steel')]
    return join(n, o)
rack('rack_main', -30, 0, True); others = [rack('r', -30-128*i, y) for i in range(3) for y in (-96, -48, 0, 48, 96) if (i, y) != (0, 0)]; join('racks', others)
# the tray, origin at its closed position
tz = 73.4; ps = [box('p', (-33, 33), (-19.4, 19.4), (0, 1.4), 'painted'), box('e', (32, 34), (-19.4, 19.4), (0, 10), 'painted', .5), box('w1', (-33, 33), (-19.4, -18.6), (0, 6), 'dark_steel'), box('w2', (-33, 33), (18.6, 19.4), (0, 6), 'dark_steel'), box('h', (34, 36.5), (-14, 14), (4.4, 6), 'machined', .6)]
CH = [(16, -9.4), (16, 9.4), (-9, -9.4), (-9, 9.4)]
for x, y in CH: ps += [box('b', (x-8, x+8), (y-7.4, y+7.4), (1.4, 2.4), 'grass', .3)]+[box('m', (x-7, x+7), sorted((y+s*5.2, y+s*7)), (2.4, 3.4), 'dark_steel', .2) for s in (-1, 1)]
join('tray', ps).location = (-30, 0, tz)
join('chips', [box('c', (x-4.4, x+4.4), (y-4.4, y+4.4), (2.4, 3.6), 'silicon', .2) for x, y in CH]).location = (-30, 0, tz)
pl = []
for x, y in CH:
    b = box('cp', (x-6, x+6), (y-5, y+5), (3.7, 6.8), 'copper', .5); boolean(b, [box('g', (x-4.6, x+4.6), (y-3.7+q*1.55, y-2.8+q*1.55), (4.5, 6), 'copper') for q in range(5)]); boolean(b, box('cc', (x+2, x+20), (y-20, y+20), (0, 20), 'cut_face') if (x, y) == CH[0] else box('n', (900, 901), (0, 1), (0, 1), 'copper')); pl.append(b)
join('cold_plates', pl).location = (-30, 0, tz)
join('hoses', [pipe('h', bezier([(-33, y+s*2.6, 8.2), (-20, y+s*2.6, 8.8), (x-14, y+s*2.6, 8.8), (x-3, y+s*2.6, 7)], 12), .85, 'magnet_s' if s < 0 else 'cut_face', 12, (0, 1, 0)) for x, y in CH for s in (-1, 1)]).location = (-30, 0, tz)
# manifolds behind the racks, then out to the plant
pipe('cold_main', [(-74, -120, 20), (-74, 0, 20), (-74, 120, 20)]+bezier([(-74, 130, 20), (-74, 190, 20), (-40, 180, 20), (-40, 226, 20)], 10)+[(-40, 260, 20), (-40, 300, 20)], 5, 'magnet_s'); pipe('hot_main', [(-74, -120, 164), (-74, 0, 164), (-74, 120, 164)]+bezier([(-74, 130, 164), (-74, 200, 164), (-40, 170, 100), (-40, 226, 100)], 12)+[(-40, 260, 100), (-40, 300, 100)], 5, 'cut_face')
join('risers', [cyl('r', 2.2, 18, 166, 'magnet_s' if s < 0 else 'cut_face', c=(-72, y+s*7), n=16) for y in (-96, -48, 0, 48, 96) for s in (-1, 1)])
# plant: heat exchanger and roof-style fan coolers standing outside
join('exchanger', [box('b', (-70, -8), (300, 330), (0, 124), 'painted', 2)]+[box('p', (-66, -7), (303+5*i, 305+5*i), (8, 116), 'machined') for i in range(6)]); cl = [box('b', (-110, 40), (380, 520), (0, 12), 'painted', 2)]
for y in (384, 516): cl += [box('c', (-104, 34), (y-2, y+2), (12, 110), 'machined')]+[box('f', (-104, 34), (y-3, y+3), (14+6*i, 15+6*i), 'copper') for i in range(16)]
cl += [box('t', (-110, 40), (380, 520), (110, 118), 'painted', 1), turn('r', [(52, 118), (56, 118), (56, 132), (52, 132), (52, 118)], 'painted', 'Z')]; shift(cl[-1], -35, 450); cl.append(cyl('hub', 6, 118, 128, 'painted', c=(-35, 450)))
cb = join('cooler', cl); boolean(cb, cyl('hole', 51, 100, 117.9, 'painted', c=(-35, 450))) if False else None
join('fan', [(lambda q: (q.data.transform(Matrix.Rotation(2*math.pi*k/6, 4, 'Z')), q)[1])(prism('b', [(6, -4), (49, -13), (49, 11), (6, 5)], 0, 2, 'white', 'Z', .6)) for k in range(6)]+[cyl('h', 9, -1, 5, 'dark_steel')]).location = (-35, 450, 122)
pipe('to_cooler', bezier([(-40, 330, 96), (-40, 355, 96), (-40, 350, 60), (-40, 382, 60)], 12), 5, 'cut_face'); pipe('from_cooler', bezier([(-40, 382, 22), (-40, 355, 22), (-40, 355, 22), (-40, 330, 22)], 8), 5, 'magnet_s')
# power: pylon, transformer, switchgear, busbar over the racks
def tw(x, y, h): o = [pipe('l', [(x+a*18, y+b*18, -14), (x+a*9, y+b*9, h/2), (x+a*2, y+b*2, h)], 1.5, 'steel', 8, (.3, .2, .1)) for a in (-1, 1) for b in (-1, 1)]; return o+[box('a', (x-w, x+w), (y-1.4, y+1.4), (z, z+3), 'steel') for z, w in ((h-6, 24), (h-40, 32))]
join('pylon', tw(-60, -500, 250)); join('transformer', [box('b', (-105, -15), (-370, -290), (-6, 70), 'painted', 3)]+[box('f', (-15, -6), (-364+10*i, -361+10*i), (4, 60), 'painted') for i in range(8)]+[cyl('i', 4, 70, 96, 'ceramic', c=(-60, y), n=20, bevel=1) for y in (-350, -330, -310)])
join('wires', [pipe('w', bezier([(-60+s*28, -500, 208), (-60+s*24, -440, 170), (-60, -380-10*s, 130), (-60, -330+20*s, 96)], 14), .9, 'copper', 8) for s in (-1, 1)]); join('bus', [box('b', (-34, -26), (-180, 120), (166, 172), 'gold', 1), box('d', (-32, -28), (-184, -178), (60, 172), 'gold', 1), box('c', (-60, 0), (-290, -184), (28, 40), 'copper', 1)]+[box('t', (-32, -28), (y-2, y+2), (152, 166), 'gold') for y in (-96, -48, 0, 48, 96)]); join('switchgear', [box('s', (-70, 4), (-178, -128), (0, 120), 'machined', 2), box('sc', (4, 4.8), (-168, -140), (84, 104), 'glass_dark')])
out('ai-data-center')

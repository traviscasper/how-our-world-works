"""Drinking water plant as five cut-open stages in a row along +Y. Not to scale: tank sizes are compressed so each fits a phone screen."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset()
basin('tank_mix', -110, 110); water('water_mix', [(-101, 0), (101, 0), (101, 122), (-101, 122)])
pipe('inlet', [(-20, -230, 118), (-20, -150, 118), (-20, -104, 118)], 11); pipe('dose', bezier([(-20, -70, 250), (-20, -70, 220), (-20, -70, 190), (-20, -70, 150)], 8), 4, 'gold')
join('dose_tank', [cyl('d', 20, 205, 262, 'white', c=(-20, -70), bevel=4), box('dl', (-60, 20), (-96, -44), (198, 205), 'painted', 1), box('dp', (-60, -52), (-74, -66), (150, 200), 'painted')])
for i, y in enumerate((-38, 42)):
    p = [cyl('s', 3, 18, 172, 'steel')]+[box('p', (-3, 3), sorted((s*9, s*30)), (z, z+30), 'forged', .6) for s in (-1, 1) for z in (28, 72)]+[box('a', (-1.6, 1.6), (-30, 30), (z, z+4), 'forged') for z in (40, 84)]; join(f'paddle_{i}', p).location = (-24, y, 0)
join('mixer_top', [cyl('m', 11, 172, 198, 'painted', c=(-24, y), bevel=3) for y in (-38, 42)]+[box('br', (-84, -10), (-105, 105), (160, 168), 'painted', 1)])
for y0, n in ((104, 'a'), (344, 'b'), (524, 'c')): pipe('link_'+n, [(-30, y0, 112), (-30, y0+16, 112), (-30, y0+34, 112)], 8)
hop = [(129, 6), (165, -26), (200, 0), (341, 22)]; basin('tank_settle', 120, 350, floor=hop); water('water_settle', hop+[(341, 122), (129, 122)]); water('sludge', [(133, 3), (165, -25.6), (200, .4), (300, 15.6), (230, 14), (190, 20), (150, 18)], mat='mud')
join('weir', [box('w', (-81, 26), (318, 324), (100, 126), 'machined', 1), box('b', (-81, 26), (150, 154), (40, 140), 'machined', 1)])
basin('tank_filter', 360, 530); water('water_filter', [(369, 88), (521, 88), (521, 128), (369, 128)])
water('layer_coal', [(369, 64), (521, 64), (521, 88), (369, 88)], mat='graphite'); water('layer_sand', [(369, 32), (521, 32), (521, 64), (369, 64)], mat='sand'); water('layer_gravel', [(369, 0), (521, 0), (521, 32), (369, 32)], mat='gravel')
join('drains', [cyl('dr', 4.5, -78, 31, 'machined', 'X', c=(y, 7), n=24) for y in range(384, 520, 24)])
basin('tank_disinfect', 540, 710); water('water_disinfect', [(549, 0), (701, 0), (701, 116), (549, 116)]); join('baffles', [box('b', (-81, 28), (y, y+5), (0, 104) if i % 2 else (14, 132), 'concrete', 1) for i, y in enumerate((585, 623, 661))]); join('chlorine', [cyl('c', 13, 176, 236, 'gold', c=(-20, 566), bevel=5), pipe('cp', bezier([(-20, 566, 178), (-20, 566, 165), (-20, 566, 150), (-20, 566, 134)], 6), 3, 'gold'), box('cs', (-44, 4), (544, 588), (168, 175), 'painted', 1)])
join('pump', [turn('v', [(6, -10), (24, -9), (24, 9), (6, 10), (6, -10)], 'painted'), cyl('pm', 13, -60, -10, 'accent', 'X', bevel=3)]).location = (-10, 742, 20); pipe('rising', bezier([(-10, 700, 20), (-10, 730, 20), (-10, 735, 20), (-10, 742, 20)], 6)+bezier([(-10, 742, 44), (-10, 742, 130), (-10, 800, 60), (-10, 850, 60)], 14)+bezier([(-10, 858, 60), (-10, 900, 60), (-10, 900, 90), (-10, 900, 285)], 14), 7)
tw = [lathe('t', [(0, 280), (30, 284), (62, 306), (66, 330), (66, 392), (0, 392)], 'white', 72), lathe('r', [(0, 432), (20, 428), (69, 394), (69, 390), (0, 390)], 'painted', 72)]
for a in range(6): x, y = 52*math.cos(math.pi*a/3+.5), 52*math.sin(math.pi*a/3+.5); tw.append(pipe('l', [(x*1.25, y*1.25, -10), (x, y, 300)], 4, 'painted', 12, (0, 1, 0)))
for z in (100, 200): tw.append(turn('hr', [(z2, 0) for z2 in ()], 'painted') if False else sweep('hr', [((52*1.25-(13*z/300))*math.cos(2*math.pi*i/48), (52*1.25-(13*z/300))*math.sin(2*math.pi*i/48), z) for i in range(48)], circle(1.6, 8), 'painted', closed=True, up=Vector((0, 0, 1))))
tower = join('tower', tw); tower.location = (-10, 900, 0); section(tower, x=(10, 900), z=(278, 500)); water('tower_water', [(850, 318), (950, 318), (956, 332), (956, 376), (844, 376), (844, 332)], -40, 9)
def house(y): return [box('h', (-60, 20), (y-36, y+36), (-10, 52), 'white', 1), prism('rf', [(y-44, 52), (y+44, 52), (y, 88)], -66, 26, 'cut_face' if False else 'painted'), box('dr', (19, 21), (y-8, y+8), (-10, 24), 'dark_steel'), box('wi', (19, 21), (y+14, y+30), (16, 34), 'glass_dark'), box('wi2', (19, 21), (y-30, y-14), (16, 34), 'glass_dark')]
join('houses', house(1040)+house(1140)); pipe('main', bezier([(-4, 900, 280), (-4, 900, 60), (-4, 905, -26), (-4, 960, -26)], 20)+[(-4, 1000, -26), (-4, 1140, -26)], 6)
export(os.path.join(R0, 'assets/models/water-treatment.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/water-treatment.glb'))//1024, 'KB')

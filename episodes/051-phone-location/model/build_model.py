"""Four navigation satellites with clocks, a patch of ground, a phone, and one range ring per satellite. Ring sizes are worked out from the satellite positions, so they really do cross at the phone."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
SAT = [(-190, -230, 470), (-60, 250, 500), (210, -90, 440), (-300, 60, 520)]
box('ground', (-420, 420), (-420, 420), (-16, 0), 'grass', 6)
rd = [box('r', (-420, 420), (y-11, y+11), (0, .8), 'graphite') for y in (-210, 60, 290)]+[box('r', (x-11, x+11), (-420, 420), (0, .8), 'graphite') for x in (-250, 70, 300)]+[prism('rv', [(-420, -330), (-420, -390), (420, -300), (420, -250)], .2, 1.2, 'water', 'Z')]; join('roads', rd)
random.seed(4); bl = []
for x in range(-390, 400, 52):
    for y in range(-370, 400, 52):
        if min(abs(x-v) for v in (-250, 70, 300)) < 34 or min(abs(y-v) for v in (-210, 60, 290)) < 34 or y < -230 or math.hypot(x, y) < 74 or random.random() < .3: continue
        h = random.choice((14, 20, 28, 40)); bl.append(box('b', (x-17, x+17), (y-17, y+17), (0, h), random.choice(('white', 'concrete')), 1))
join('town', bl)
ph = [box('p', (-4, 4), (-21, 21), (0, 86), 'dark_steel', 3), box('s', (3.8, 5), (-17.5, 17.5), (6, 80), 'accent', 1)]; join('phone', ph).location = (0, 0, 2)
def dial(n, r): join(n, [cyl('d', r, 0, 3, 'white', 'X', c=(0, 0), n=56), turn('b', [(r-1, -2), (r+r*.12, -2), (r+r*.12, 5), (r-1, 5), (r-1, -2)], 'dark_steel', 'X', 56)]+[rot(box('t', (3, 4), (-r*.03, r*.03), (r*.74, r*.92), 'graphite'), 30*k, 'X') for k in range(12)])
def hand(n, r): join(n, [box('h', (4.4, 6), (-r*.055, r*.055), (-r*.16, r*.8), 'cut_face'), cyl('c', r*.1, 4, 7, 'cut_face', 'X', c=(0, 0), n=20)])
dial('pdial', 13); bpy.data.objects['pdial'].location = (6, 0, 60); hand('phand', 13); bpy.data.objects['phand'].location = (6, 0, 60)
for i, (x, y, z) in enumerate(SAT):
    w = [box('p', (-2, 0), sorted((s*34, s*118)), (-20, 20), 'accent', 1) for s in (-1, 1)]+[box('g', (0, .6), sorted((s*(34+28*k)-.5*s, s*(34+28*k)+.5*s)), (-20, 20), 'white') for s in (-1, 1) for k in (1, 2)]+[box('a', (-3, 1), sorted((s*20, s*36)), (-2, 2), 'steel') for s in (-1, 1)]
    join(f'sat_{i}', [box('b', (-26, 14), (-23, 23), (-26, 26), 'gold', 3), lathe('d', [(0, -34), (4, -34), (17, -46), (18, -46), (18, -44), (5, -31), (0, -31)], 'white', 40), cyl('f', 1.5, -48, -34, 'steel', n=10)]+w).location = (x, y, z); dial(f'dial_{i}', 18); bpy.data.objects[f'dial_{i}'].location = (x+14, y, z); hand(f'hand_{i}', 18); bpy.data.objects[f'hand_{i}'].location = (x+14, y, z)
    r = math.hypot(x, y); t = turn('ring', [(r-3.2, 0), (r+3.2, 0), (r+3.2, 6), (r-3.2, 6), (r-3.2, 0)], ('cut_face', 'accent', 'gold', 'magnet_s')[i], 'Z', 160); t.name = f'ring_{i}'; t.location = (x, y, 1.5+i*.6)
out('phone-location')

"""Generic tower with a pendulum mass damper in its open top floors, and a few neighbours. Every storey is its own part so the tower can bend. Sway runs along Y."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(2); W, D, HF, N = 62, 52, 24, 40
def storey(n, open_=False):
    s = box('sl', (-D, D), (-W, W), (0, 3), 'concrete', .6)
    if open_ and n != 'floor_33': boolean(s, box('h', (-38, 38), (-55, 55), (-5, 9), 'concrete', 6))
    o = [s]+[box('c', (x-3, x+3), (y-3, y+3), (3, HF), 'white') for x in ((-D+4,) if open_ else (-D+4, D-4)) for y in (-W+4, -W/3, W/3, W-4)]
    if open_: o += [box('g', (-D-.4, -D+.6), (-W+2, W-2), (6, HF-3), 'glass_dark'), box('e', (D-5, D+.4), (-W, W), (0, 3.2), 'cut_face')]+[box('c2', (D-6, D), sorted((s*W, s*(W-6))), (3, HF), 'cut_face') for s in (-1, 1)]
    else: o += [box('g', (-D-.4, D+.4), (-W-.4, W+.4), (5, HF-1), 'glass_dark')]+[box('m', (-D-1.2, D+1.2), (y-1, y+1), (3, HF), 'white') for y in [-W+124*k/10 for k in range(1, 10)]]+[box('m2', (x-1, x+1), (-W-1.2, W+1.2), (3, HF), 'white') for x in [-D+104*k/8 for k in range(1, 8)]]
    return join(n, o)
src = storey('src')
for i in range(N):
    if 33 <= i < 38: o = storey(f'floor_{i}', True)
    else: o = bpy.data.objects.new(f'floor_{i}', src.data); bpy.context.collection.objects.link(o)
    o.location = (0, 0, HF*i)
bpy.data.objects.remove(src); join('crown', [box('c', (-D+8, D-8), (-W+8, W-8), (0, 26), 'white', 2), cyl('m', 3, 26, 120, 'steel', n=20), cyl('m2', 1.4, 120, 180, 'steel', n=12)]).location = (0, 0, HF*N)
join('ball', [lathe('b', [(0, -30)]+[(30*math.cos(a), 30*math.sin(a)) for a in [math.pi*(k/30-.5) for k in range(1, 30)]]+[(0, 30)], 'gold', 72), turn('r', [(29.8, -1.6), (31.6, -1.6), (31.6, 1.6), (29.8, 1.6), (29.8, -1.6)], 'forged', 'Z'), cyl('ft', 12, -36, -28, 'forged', n=40, bevel=1.5)])
for i in range(4): cyl(f'cable_{i}', 1.3, 0, 100, 'steel', n=14); cyl(f'cyl_{i}', 4.4, 0, 46, 'accent', n=28, bevel=1); cyl(f'rod_{i}', 2.2, 0, 100, 'steel', n=20)
box('ground', (-900, 700), (-1100, 1100), (-20, 0), 'concrete'); nb = []
for x in (-620, -460, -300, 160, 330):
    for y in range(-900, 900, 170):
        if abs(y) < 130 and x > -200: continue
        h = random.choice((120, 180, 240, 300, 380)) if x < 0 else random.choice((50, 80, 110)); nb.append(building('b', (x, x+120), (y, y+128), h, random.choice(('white', 'sand', 'concrete')), max(2, h//32)))
join('city', nb); out('skyscraper-damper')

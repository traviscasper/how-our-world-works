"""Generic icebreaker (bow toward +Y) and an ice sheet cut open along the near side of the channel. Waterline at z = 0."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import random; random.seed(3)
def lerp(a, b, u): return a+(b-a)*u
ST = [(-330, 58, -52, 62), (-300, 66, -74, 58), (-220, 70, -84, 56), (0, 72, -86, 56), (80, 71, -85, 60), (130, 64, -72, 66), (175, 50, -46, 74), (215, 31, -18, 82), (245, 14, 10, 88), (262, 2, 34, 92)]   # y, half width, keel z, deck z: the bow rakes up at a shallow angle
def hullsec(w, k, d, n=15):
    p = []
    for i in range(n+1): u = i/n; z = lerp(k, d, u); p.append((w*min(1, (.42+u*1.5)**.8 if u < .36 else 1)*(1+.05*u), z))
    return [(-z, x) for x, z in p]+[(-z, -x) for x, z in p[::-1]]
def hull(name, mat, f=lambda s: s):
    yy = [ST[0][0]+i*(ST[-1][0]-ST[0][0])/60 for i in range(61)]
    def at(y):
        for a, b in zip(ST, ST[1:]):
            if a[0] <= y <= b[0]+1e-6: u = (y-a[0])/(b[0]-a[0]); return [lerp(a[i], b[i], u) for i in (1, 2, 3)]
    return sweep(name, [(0, y, 0) for y in yy], lambda u: hullsec(*at(min(ST[-1][0], ST[0][0]+u*(ST[-1][0]-ST[0][0])))), mat)
h = hull('h', 'cut_face'); h['smooth'] = 50; dk = [box('dk', (-60, 60), (-300, 100), (55, 60), 'grass', 1), box('s1', (-52, 52), (-120, 70), (60, 92), 'white', 2), box('s2', (-46, 46), (-90, 56), (92, 122), 'white', 2), box('s3', (-40, 40), (-60, 44), (122, 150), 'white', 2), box('br', (-62, 62), (0, 48), (150, 174), 'white', 2), box('w', (-60, 62.6), (6, 48.6), (158, 169), 'glass_dark'), box('fn', (-20, 20), (-112, -72), (122, 176), 'accent', 3), cyl('ms', 3, 174, 236, 'steel', c=(0, 20), n=14), box('rd', (-22, 22), (18, 22), (214, 220), 'steel'), box('hp', (-50, 50), (-292, -170), (60, 64), 'graphite', 1), prism('wn', [(40, 60), (66, 60), (66, 74), (40, 74)], -40, 40, 'dark_steel', 'X', 1)]+[box('wn', (52, 52.8), (y, y+16), (z, z+12), 'glass_dark') for y in range(-110, 60, 28) for z in (70,)]+[box('wn', (46, 46.8), (y, y+14), (100, 112), 'glass_dark') for y in range(-80, 46, 26)]+[pipe('cr', [(0, -150, 60), (0, -150, 110), (0, -220, 150)], 4, 'gold', 12)]
join('ship', [h]+dk+[box('rud', (-3, 3), (-352, -326), (-78, -10), 'dark_steel', 2)]); pr = [cyl('hb', 9, -10, 10, 'gold', 'Y', c=(0, 0), n=28, bevel=2)]+[rot(sweep('bl', [(0, 0, 6), (0, 0, 20), (0, 0, 32)], lambda u: [(-(9*math.cos(a)*.6+2*math.sin(a)), 9*math.cos(a)*.7) for a in [2*math.pi*i/14 for i in range(14)]], 'gold'), 90*k, 'Y') for k in range(4)]; join('prop', pr).location = (0, -336, -52)
# channel ice in slabs, 40 long, three across. The near faces show the cut
T = 26; far = box('ice_far', (-520, -78), (-900, 1400), (-T, 0), 'white', .5); box('snow', (-520, -78), (-900, 1400), (0, 3), 'white')
for i in range(26):
    for j, (x0, x1) in enumerate(((-77, -27), (-26, 24), (25, 76))):
        r = lambda v=5: random.uniform(-v, v); pts = [(x0+.6, 0+r(3)), (x1-.6, 0+r(3)), (x1-.6, 39.4+r(1)), (x0+.6, 39.4+r(1))]; p = prism(f'ice_{i}_{j}', [(a, b-20) for a, b in pts], -T/2, T/2, 'white', 'Z', .8); p.location = (0, 40*i+20, -T/2)
box('sea', (-520, 78), (-900, 1400), (-240, -7), 'water'); box('deep', (-524, -520), (-900, 1400), (-240, -26), 'painted'); out('icebreaker')

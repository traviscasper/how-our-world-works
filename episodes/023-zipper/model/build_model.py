"""Generic zipper, front view in the Y-Z plane. Teeth are separate parts so each can tilt. The slider channel follows the same curve the teeth ride on."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
N = 26; D = lambda z: 55*(1-math.exp(-(max(0, z+25)/70)**2))   # half gap between the rows at height z above the slider centre
arc = lambda cx, cz, r, a0, a1, n=10: [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)), cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def tooth(name, s, mat):   # u points to the middle; bump at u=+4 on top, hollow at u=-4 underneath
    p = [(-15, -4.4)]+arc(-4, -4.4, 3.3, 180, 0)+[(7.5, -4.4), (9.2, -2.5), (9.2, 2.5), (7.8, 4.4)]+arc(4, 4.4, 2.9, 0, 180)+[(-15, 4.4)]
    if s > 0: p = [(-a, b) for a, b in p][::-1]
    t = prism('t', p, -6, 6, mat, 'X', .5); K = Matrix.Identity(4); K[0][2] = .035; tp = box('tape', (-1.2, 1.2), sorted((s*13, s*46)), (-17, 17), 'painted'); tp.data.transform(K); return join(name, [t, tp, cyl('cd', 3, -12, 12, 'painted', c=(0, s*17), n=14)])
a, b = tooth('sa', -1, 'gold'), tooth('sb', 1, 'machined')
for i in range(N):
    for n, src in (('l', a), ('r', b)): o = bpy.data.objects.new(f't{n}_{i}', src.data); bpy.context.collection.objects.link(o)
[bpy.data.objects.remove(o) for o in (a, b)]
zs = [-34+3*i for i in range(21)]; w = lambda z, k: D(z)+k; side = lambda k: [(w(z, k), z) for z in zs]; plate = side(27)+[(20, 34), (0, 36), (-20, 34)]+[(-y, z) for y, z in side(27)[::-1]]
back = prism('back', plate, -14, -9.5, 'steel', 'X', 1); fl = []
for s in (-1, 1): q = [(s*y, z) for y, z in side(18.5)]+[(s*y, z) for y, z in side(26)[::-1]]; fl += [prism('fl', q, -9.6, -2.6, 'steel', 'X', .4), prism('fl2', q, 2.6, 9.6, 'steel', 'X', .4)]
dz = [8+2*i for i in range(12)]; wd = [(max(.6, D(z)-11.5), z) for z in dz]; wedge = prism('wedge', wd+[(-y, z) for y, z in wd[::-1]], -9.6, 9.6, 'cut_face', 'X', .4); join('slider', [back]+fl); wedge.name = 'wedge'
prism('front', plate, 9.5, 14, 'steel', 'X', 1); join('crown', [box('c', (13.5, 26), (-4, 4), (14, 18), 'steel', 1), box('c', (13.5, 26), (-4, 4), (-6, -2), 'steel', 1), box('c', (23, 27), (-4, 4), (-6, 18), 'steel', 1)])
tab = prism('tab', [(-6, 4), (6, 4), (9, -12), (12, -74), (8, -82), (-8, -82), (-12, -74), (-9, -12)], -2, 2, 'accent', 'X', .8); boolean(tab, box('h', (-9, 9), (-5, 5), (-9, 0), 'accent')); boolean(tab, box('h2', (-9, 9), (-5, 5), (-72, -40), 'accent', 3))
join('tab', [tab, box('pin', (-20, -1.5), (-1.6, 1.6), (-25, -21), 'cut_face', .6)]).location = (19, 0, 5)
out('zipper')

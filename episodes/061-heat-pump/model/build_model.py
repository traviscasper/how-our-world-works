"""Air-source heat pump laid out flat: outdoor coil (left), scroll compressor (top), indoor coil (right), expansion valve (bottom), across a house wall."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import json; wl = box('wall', (-90, 46), (-9, 9), (-190, 250), 'white', 1); [boolean(wl, cyl('h', 9, -40, 40, 'white', 'Y', c=(0, z), n=28)) for z in (170, -120)]; cut_only(wl, x=(20, 900))
prism('roof', [(-46, 240), (-46, 254), (150, 372), (420, 206), (420, 188), (150, 354)], -90, 20, 'dark_steel', 'X', 1); box('ceil', (-90, 20), (9, 400), (236, 246), 'white'); box('rwall', (-90, 20), (392, 402), (-190, 246), 'white'); box('back', (-96, -90), (0, 402), (-190, 246), 'sand')
box('floor', (-90, 60), (9, 402), (-200, -190), 'sand', 1); box('snow', (-160, 80), (-420, -9), (-206, -190), 'white', 4)
def coil(y0, y1, z0, z1, k):
    p = []; h = (z1-z0)/k
    for i in range(k+1):
        z = z0+h*i; a, b = (y0, y1) if i % 2 == 0 else (y1, y0); p += [(0, a, z), (0, b, z)]
        if i < k: s = 1 if b == y1 else -1; p += [(0, b+s*h/2*math.sin(math.pi*j/8), z+h/2*(1-math.cos(math.pi*j/8))) for j in range(1, 8)]
    return p
C1 = coil(-290, -170, -90, 110, 6); C2 = coil(290, 170, -90, 110, 6)
for n, C in (('coil_out', C1), ('coil_in', C2)): pipe(n, C, 7, 'glass', 20)
F = lambda n, y0, y1: join(n, [box('f', (-26, -8), (y-.7, y+.7), (-108, 128), 'machined') for y in range(y0, y1, 9)]); F('fins_out', -282, -174); F('fins_in', 178, 288)
TOP = [(0, -170, 110), (0, -150, 110), (0, -138, 122), (0, -134, 158), (0, -122, 170), (0, -100, 170)]; HOT = [(0, -40, 170), (0, 40, 170), (0, 130, 170), (0, 146, 162), (0, 148, 122), (0, 156, 110), (0, 170, 110)]
LOW = [(0, 290, -90), (0, 306, -96), (0, 306, -114), (0, 290, -120), (0, 22, -120)]; COLD = [(0, -22, -120), (0, -296, -120), (0, -310, -112), (0, -310, -98), (0, -302, -90), (0, -290, -90)]
for n, p in (('pipe_suck', TOP), ('pipe_hot', HOT), ('pipe_liq', LOW), ('pipe_cold', COLD)): pipe(n, p, 7, 'glass', 20)
json.dump(dict(C1=C1, C2=C2, TOP=TOP, HOT=HOT, LOW=LOW, COLD=COLD), open(os.path.join(H, '../film/path.json'), 'w'))
v = cyl('valve', 20, -24, 24, 'gold', 'Y', c=(0, -120), n=48, bevel=2); boolean(v, prism('v', [(-40, -127), (-6, -127), (-2, -122), (2, -122), (6, -127), (40, -127), (40, -113), (6, -113), (2, -118), (-2, -118), (-6, -113), (-40, -113)], -8, 40, 'forged', 'X')); cut_only(v, x=(0, 900))
cyl('valve_head', 11, -100, -76, 'accent', n=36, bevel=2)
cp = cyl('shell', 62, -40, 24, 'painted', 'X', c=(-70, 170), n=96, bevel=3); boolean(cp, cyl('i', 54, -14, 60, 'dark_steel', 'X', c=(-70, 170), n=96)); cp.name = 'shell'
a, T, t0, t1 = 3.0, 2.6, math.pi*.9, math.pi*4.9   # two matching spirals; the moving one circles at pi*a - wall
def scroll(name, m, ph, x0, x1):
    def inv(off): return [(a*(math.cos(q+ph)+(q+off)*math.sin(q+ph)), a*(math.sin(q+ph)-(q+off)*math.cos(q+ph))) for q in [t0+(t1-t0)*i/170 for i in range(171)]]
    h = T/a/2; return prism(name, inv(h)+inv(-h)[::-1], x0, x1, m, 'X')
scroll('scroll_fixed', 'machined', 0, -13, 20).location = (0, -70, 170); scroll('scroll_orbit', 'cut_face', math.pi, -13, 19).location = (0, -70, 170); print('orbit radius', math.pi*a-T)
def fan(n, x, y, z, r): join(n, [cyl('h', r*.2, x-6, x+6, 'dark_steel', 'X', c=(0, 0), n=32, bevel=1)]+[rot(prism('b', [(-r*.16, r*.15), (r*.2, r*.15), (r*.34, r*.9), (r*.05, r*.98), (-r*.22, r*.8)], x-1.2, x+1.2, 'accent', 'X', .5), 72*k, 'X') for k in range(5)]).location = (0, y, z)
fan('fan_out', -60, -230, 10, 88); fan('fan_in', -60, 230, 10, 74)
join('case_out', [box('b', (-86, -78), (-330, -160), (-150, 134), 'cast_aluminium', 3), box('t', (-86, 24), (-330, -160), (-158, -148), 'cast_aluminium', 2)]+[box('l', (-80, -60), (y, y+14), (-190, -158), 'dark_steel') for y in (-320, -184)])
join('sofa', [box('s', (-70, 6), (40, 130), (-176, -152), 'accent', 7), box('b', (-84, -62), (40, 130), (-176, -140), 'accent', 7)]); bpy.data.objects.remove(bpy.data.objects['sofa'])
out('heat-pump')

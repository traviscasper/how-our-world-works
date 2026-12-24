"""Generic escalator seen from the side with the near panel removed. Steps are separate parts carried around a closed chain path; rise 254, slope 30 degrees."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import json, bisect
S3, C3 = .5, math.sqrt(3)/2; R = 34; P = []   # chain path: right-hand going up on top
def arc(cy, cz, r, a0, a1, n=24): return [(cy+r*math.cos(math.radians(a0+(a1-a0)*i/n)), cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
RB = 140; h = RB*(1-C3); L_ = RB*S3; y0, y1 = -230, -230+2*L_+(254-2*h)/math.tan(math.radians(30))
P = [(-350, 0), (y0, 0)]+arc(y0, RB, RB, -90, -60)+arc(y1, 254-RB, RB, 120, 90)+[(y1+110, 254)]+arc(y1+110, 254-R, R, 90, -90)[1:]+[(y1, 254-2*R)]+arc(y1, 254-2*R-RB, RB, 90, 120)+arc(y0, RB-2*R, RB, -60, -90)+[(-350, -2*R)]+arc(-350, -R, R, 270, 90)[1:-1]
ye = y1+110; Q = [P[0]]
for p in P[1:]:
    if math.dist(p, Q[-1]) > .01: Q.append(p)
Q.append(Q[0]); acc = [0]
for a, b in zip(Q, Q[1:]): acc.append(acc[-1]+math.dist(a, b))
TOT = acc[-1]
def at(s): s %= TOT; i = min(len(Q)-2, bisect.bisect_right(acc, s)-1); u = (s-acc[i])/(acc[i+1]-acc[i]); return tuple(Q[i][k]+(Q[i+1][k]-Q[i][k])*u for k in (0, 1))

M = 480; pts = [at(TOT*i/M) for i in range(M)]; TOP = lambda p: p[1] > (max(0, min(254, (p[0]-y0-L_)*math.tan(math.radians(30))+h))-R)
A = []
for p in pts:
    if p[0] > ye: a = math.degrees(math.atan2(p[1]-(254-R), p[0]-ye))-90
    elif p[0] < -350: th = (math.degrees(math.atan2(p[1]+R, p[0]+350))+360) % 360; a = -180-(270-th)
    else: a = 0 if TOP(p) else -180
    A.append(a)
BW = (-13, -19); B_ = [(p[0]+BW[0]*math.cos(math.radians(a))-BW[1]*math.sin(math.radians(a)), p[1]+BW[0]*math.sin(math.radians(a))+BW[1]*math.cos(math.radians(a))) for p, a in zip(pts, A)]
NS = round(TOT/40); json.dump(dict(total=TOT, n=NS, pts=[(round(p[0], 2), round(p[1], 2), round(a, 2)) for p, a in zip(pts, A)], ye=ye, y1=y1), open(os.path.join(H, '../film/path.json'), 'w')); print('loop', TOT, 'steps', NS, 'ye', ye)
st = [(-20, 9), (20, 9), (20, 5), (-14, 5), (-15.5, -4), (-14.5, -14), (-11, -22), (-14, -22), (-18, -14), (-20, -2)]
def step(n, m, m2): return join(n, [prism('s', st, -60, 60, m, 'X', .6), prism('sd', [(-15, 5), (14, 5), (-11, -20)], 50, 54, m2, 'X', .4), prism('sd', [(-15, 5), (14, 5), (-11, -20)], -54, -50, m2, 'X', .4)]+[box('gr', (x-1, x+1), (-19.5, 19.5), (9, 10.2), m2) for x in range(-56, 60, 8)]+[cyl('ax', 2.2, -72, 72, 'steel', 'X', c=(0, 0), n=14)]+[cyl('w', 6.5, *sorted((k*66, k*72)), 'dark_steel', 'X', c=(0, 0), n=24) for k in (-1, 1)]+[cyl('w', 5.5, *sorted((k*54.5, k*59)), 'cut_face', 'X', c=BW, n=24) for k in (-1, 1)])
s0 = step('src', 'cast_aluminium', 'steel')
for i in range(1, NS): o = bpy.data.objects.new(f'step_{i}', s0.data); bpy.context.collection.objects.link(o)
bpy.data.objects.remove(s0); step('step_0', 'gold', 'steel'); V = lambda P_, x: [(x, a, b) for a, b in P_]
join('chain', [sweep('c', V(pts, x), [(2.4*math.cos(a), 2.4*math.sin(a)) for a in [math.pi*2*i/8 for i in range(8)]], 'dark_steel', closed=True) for x in (-75, 75)])
off = lambda P_, d: [(p[0]+d*n[0], p[1]+d*n[1]) for p, n in zip(P_, [(lambda t: (t[1]/math.hypot(*t), -t[0]/math.hypot(*t)))((P_[(i+1) % len(P_)][0]-P_[i-1][0], P_[(i+1) % len(P_)][1]-P_[i-1][1])) for i in range(len(P_))])]
run = [i for i in range(M) if -350 <= pts[i][0] <= ye]; up = [i for i in run if A[i] == 0]; lo = [i for i in run if A[i] != 0]
def rail(n, src, d, xs, m, r): join(n, [sweep('t', V([src[i] for i in idx], x), [(r, -1.1), (r, 1.1), (-r, 1.1), (-r, -1.1)], m) for idx in (up, lo) for x in xs])
rail('track_a', off(pts, 7.6), 0, (-69, 69), 'steel', 3); rail('track_b', off(B_, 6.4), 0, (-57, 57), 'cut_face', 3)
def sprocket(n, y, z):
    T = []; k = 12
    for i in range(k*4): a = 2*math.pi*(i+.5)/(k*4); T.append(((R+(2.5 if i % 4 in (1, 2) else -4))*math.cos(a), (R+(2.5 if i % 4 in (1, 2) else -4))*math.sin(a)))
    join(n, [prism('g', T, *sorted((x, x+4)), 'forged', 'X', .4) for x in (-80, 76)]+[cyl('ax', 6, -84, 84, 'machined', 'X', c=(0, 0), n=28)]+[box('sp', (x+.5, x+3.5), (-3, 3), (-26, 26), 'accent') for x in (-81, 77.5)]).location = (0, y, z)
sprocket('drive', ye, 254-R); sprocket('idler', -350, -R)
join('motor', [cyl('m', 22, -60, 10, 'accent', 'X', c=(ye-70, 254-2*R-62), n=48, bevel=3), cyl('p', 11, 10, 86, 'forged', 'X', c=(ye-70, 254-2*R-62), n=32), box('b', (-60, 10), (ye-96, ye-44), (254-2*R-88, 254-2*R-82), 'dark_steel', 1)])
c1, c2 = (ye-70, 254-2*R-62), (ye, 254-R); d = (c2[0]-c1[0], c2[1]-c1[1]); l = math.hypot(*d); nx = (-d[1]/l, d[0]/l); r1, r2 = 11, 20
join('belt', [sweep('b', V([(c1[0]+s*nx[0]*r1, c1[1]+s*nx[1]*r1), (c2[0]+s*nx[0]*r2, c2[1]+s*nx[1]*r2)], 83.5), [(2.2, -1), (2.2, 1), (-2.2, 1), (-2.2, -1)], 'dark_steel') for s in (-1, 1)]+[cyl('pp', 20, 81, 87, 'forged', 'X', c=c2, n=40), cyl('pp2', 11.5, 81, 87, 'forged', 'X', c=c1, n=30)])
fl_ = 11; join('floors', [box('f', (-120, 110), (ye-26, ye+330), (fl_+247, fl_+255), 'white', 1), box('g', (-120, 110), (-700, -324), (fl_-7, fl_+1), 'white', 1), box('gg', (-120, 110), (-700, 620), (-140, -132), 'concrete')]+[box('cm', (-60, 60), sorted((y, y+k*14)), (z, z+2), 'gold', .5) for y, k, z in ((ye-28, 1, fl_+255), (-322, -1, fl_+1))])
def bal(o): return [(p[0], p[1]+o) for p in (pts[i] for i in up)]
bt, tp = bal(16), bal(92); glass = prism('panel', bt+tp[::-1], -92, -88, 'glass', 'X'); hr = tp+[(ye+16, 340), (ye+26, 326), (ye+22, 306), (ye, 296)]; hr = [(-376, 78), (-366, 88)]+tp+[(ye+18, 340), (ye+28, 326), (ye+24, 306)]
join('handrail', [sweep('h', V(hr, -90), [(6*math.cos(a), 4*math.sin(a)) for a in [math.pi*2*i/16 for i in range(16)]], 'rubber')]); box('back', (-125, -120), (-700, 620), (-132, 420), 'concrete')
join('rider', [shift(lathe('b', [(0, 28), (9, 30), (12, 56), (15, 76), (11, 88), (4, 91), (4, 95), (0, 95)], 'accent', 28), 0, 0, 0), lathe('hd', [(0, 94)]+[(8.6*math.cos(a), 104+10*math.sin(a)) for a in [math.pi*(k/14-.5) for k in range(1, 14)]]+[(0, 114)], 'sand', 24)]+[cyl('l', 4.6, 0, 32, 'dark_steel', c=(x, 0), n=16) for x in (-5.5, 5.5)]+[pipe('a', [(-13, 0, 80), (-20, 6, 62), (-30, 14, 58)], 3, 'accent', 10, up=(0, 0, 1))])
out('escalator')

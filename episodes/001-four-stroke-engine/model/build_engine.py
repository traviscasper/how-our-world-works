"""Procedural inline-four, built from engine.json. Run: python3 build_engine.py
Axes (Blender): X = crankshaft, +X is the FRONT (belt end, cylinder 1). Z up. -Y intake, +Y exhaust.
Every static casting is exported three ways: _full, _front (cut through cylinder 1) and _side (cut down the bank)."""
import sys, json, math, os
H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
S = json.load(open(os.path.join(H, '../engine.json'))); reset()
r = S['stroke']/2; B = S['bore']/2; L = S['rod']; DECK = r+L+S['compHeight']; HD = DECK+S['gasket']
VA = math.radians(S['valveAngle']); APEX = HD+B*math.tan(VA); X = S['cylX']; x1 = X[0]
def axis(side, d):  # side -1 intake, +1 exhaust -> (y,z) a distance d up the valve axis
    return side*(S['valveY']+d*math.sin(VA)), APEX-S['valveY']*math.tan(VA)+d*math.cos(VA)
def port_path(side):
    return [(0,)+axis(side, d) if z is None else (0, side*d, z) for d, z in S['port']]
def inclined(o, side, x, d=0):  # stand a Z-aligned object on the valve axis
    y, z = axis(side, d); o.location = (x, y, z); o.rotation_euler = (-side*VA, 0, 0); return o
def baked(o): bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world = Matrix(); return o

# ---------- castings
blk = prism('block', [(-92,-55),(92,-55),(92,66),(74,92),(74,DECK),(-74,DECK),(-74,92),(-92,66)], -204, 204, 'cast_aluminium', bevel=4)
ribs = [box('rib', (x-4, x+4), (-82, 82), (96, 206), 'cast_aluminium', 2) for x in (-192,-96,0,96,192)]
boolean(blk, ribs, 'UNION')
jo = cyl('jo', 57, 118, 204, 'painted', c=(X[0], 0)); boolean(jo, [cyl('j', 57, 118, 204, 'painted', c=(x, 0)) for x in X[1:]], 'UNION')
boolean(jo, [cyl('j', 50, 100, 220, 'painted', c=(x, 0)) for x in X]); boolean(blk, jo)
for x in X:
    boolean(blk, [cyl('b', B, 78, 260, 'machined', c=(x, 0), n=96), box('bay', (x-36, x+36), (-82, 82), (-90, 84), 'cast_aluminium', 6)])
boolean(blk, cyl('mb', 28, -260, 260, 'machined', 'X'))

head = box('head', (-204, 204), (-90, 90), (HD, 345), 'cast_aluminium', 4)
boolean(head, box('cambox', (-194, 194), (-81, 81), (300, 380), 'cast_aluminium', 3))
tw = [box('tw', (x-8, x+8), (s*54-22, s*54+22), (296, 338), 'cast_aluminium', 2) for x in (-186,-96,0,96,186) for s in (-1, 1)]
boolean(head, tw, 'UNION'); boolean(head, [cyl('pt', 15.5, 280, 372, 'cast_aluminium', c=(x, 0)) for x in X], 'UNION')
hw = lambda t: [(31*abs(math.cos(a))**.6*math.copysign(1, math.cos(a)), 13*abs(math.sin(a))**.8*math.copysign(1, math.sin(a))) for a in [2*math.pi*(i+.5)/40 for i in range(40)]]
for x in X:
    ch = prism('ch', [(-B, HD-5), (B, HD-5), (B, HD), (0, APEX), (-B, HD)], x-50, x+50, 'machined'); boolean(ch, cyl('c', B, 200, 260, 'machined', c=(x, 0), n=96), 'INTERSECT')
    t = [ch, cyl('w', 11, 246, 400, 'machined', c=(x, 0), n=48), cyl('w2', 7, 220, 260, 'machined', c=(x, 0), n=48)]
    for s in (-1, 1):
        t.append(sweep('port', [(x, p.y, p.z) for p in bezier(port_path(s))], hw(0), 'machined'))
        dia = S['intakeDia'] if s < 0 else S['exhaustDia']
        for dx in (-S['valveX'], S['valveX']):
            t.append(baked(inclined(cyl('throat', dia/2-2.2, -3, 22, 'machined', n=48), s, x+dx)))
            t.append(baked(inclined(cyl('guide', 3.2, 10, 90, 'machined', n=24), s, x+dx)))
            t.append(baked(inclined(cyl('bk', 15.6, 58, 130, 'machined', n=48), s, x+dx)))
    boolean(head, t)
boolean(head, [cyl('cj', 14, -250, 250, 'machined', 'X', c=axis(s, S['camDist'])) for s in (-1, 1)])
jk = [cyl('cool', 7, -190, 190, 'painted', 'X', c=(s*70, 236), n=32) for s in (-1, 1)]; boolean(head, jk)

cover = box('cover', (-204, 204), (-90, 90), (345.5, 392), 'painted', 14)
boolean(cover, box('ci', (-198, 198), (-84, 84), (330, 386), 'dark_steel', 10)); boolean(cover, [cyl('h', 16, 340, 400, 'painted', c=(x, 0), n=48) for x in X])
sump = prism('sump', [(-90,-55.5),(90,-55.5),(90,-80),(70,-150),(-70,-150),(-90,-80)], -204, 204, 'dark_steel', bevel=8)
boolean(sump, prism('si', [(-86,-40),(86,-40),(86,-80),(67,-146),(-67,-146),(-86,-80)], -200, 200, 'dark_steel', bevel=6))
oil = prism('oil', [(-76.5,-110),(76.5,-110),(66,-145),(-66,-145)], -199, 199, 'oil')

for o in (blk, head, cover, sump, oil):
    n = o.name
    for suf, cut in (('front', ((x1, 400), (-300, 300))), ('side', ((-400, 400), (0, 300)))):
        c = copy(o, f'{n}_{suf}'); boolean(c, box('cut', *cut, (-400, 600), 'oil' if n == 'oil' else 'cut_face'))
    o.name = n+'_full'

# ---------- crank train
def web(x0, x1_, throw):
    s = 1 if throw == 0 else -1
    P = hull(circle(31, 40, (0, s*r))+circle(34, 40))
    a = box('n', (x0, x1_), (-1, 1), (-1, 1), 'forged'); bpy.data.objects.remove(a)
    arm = prism('web', P, x0, x1_, 'forged', bevel=1.5)
    cw = prism('cw', [(66*math.sin(t)*1, -s*66*math.cos(t)) for t in [math.radians(-62+124*i/30) for i in range(31)]]+[(30, s*4), (-30, s*4)], x0, x1_, 'forged', bevel=1.5)
    return boolean(arm, cw, 'UNION')
parts, front = [], []
for i, x in enumerate(X):
    th = S['firingOffset'][i] % 360; s = 1 if th == 0 else -1
    parts.append(cyl('pin', 24, x-14, x+14, 'steel', 'X', c=(0, s*r)))
    parts.append(web(x-31, x-13, th)); (front if i == 0 else parts).append(web(x+13, x+31, th))
for a, b in zip([X[0]]+X[1:], X[1:]): parts.append(cyl('mj', 27, b+31, a-31, 'steel', 'X'))
parts.append(cyl('mj', 27, -212, X[3]-31, 'steel', 'X')); parts += [cyl('fw', 135, -238, -214, 'cast_iron', 'X', n=128, bevel=2), cyl('ringgear', 139, -234, -224, 'dark_steel', 'X', n=140), cyl('hub', 40, -244, -236, 'steel', 'X', bevel=2)]
front.append(cyl('nose', 27, x1+31, 206, 'steel', 'X')); front.append(cyl('nose2', 15, 204, 232, 'steel', 'X'))
def gear(R, x0, x1_, teeth, c=(0, 0)):
    pts = []
    for i in range(teeth):
        for k, rr in ((0, R-2.2), (.25, R-2.2), (.4, R), (.85, R)): a = 2*math.pi*(i+k)/teeth; pts.append((c[0]+rr*math.cos(a), c[1]+rr*math.sin(a)))
    g = prism('gear', pts, x0, x1_, 'dark_steel')
    if R > 40: boolean(g, [cyl('h', 10, x0-9, x1_+9, 'dark_steel', 'X', c=(c[0]+30*math.cos(a), c[1]+30*math.sin(a)), n=32) for a in [i*2*math.pi/5 for i in range(5)]])
    return g
bx = S['beltX']; front.append(gear(S['crankSprocketR'], bx-12, bx+12, 20)); front.append(cyl('bolt', 11, 230, 240, 'steel', 'X', n=6, bevel=1))
join('crank_rear', parts); join('crank_front', front)

rod = prism('rod', hull(circle(16.5, 40, (0, L))+[(-9, L-20), (9, L-20)]+[(-13, 30), (13, 30)]), -8, 8, 'forged', bevel=1.5)
boolean(rod, [prism('be', circle(34, 72), -11, 11, 'forged', bevel=1.5), box('lug', (-10, 10), (-39, 39), (-14, 14), 'forged', 3), cyl('se', 17, -10.5, 10.5, 'forged', 'X', c=(0, L), bevel=1)], 'UNION')
for sx in (-1, 1): boolean(rod, prism('rec', [(-7, 42), (7, 42), (4.8, L-24), (-4.8, L-24)], *sorted((sx*3.5, sx*12)), 'forged', bevel=0))
boolean(rod, [cyl('b1', 24.2, -20, 20, 'copper', 'X'), cyl('b2', 11.1, -20, 20, 'copper', 'X', c=(0, L)), box('split', (-20, 20), (-60, 60), (-.4, .4), 'dark_steel')])
bolts = [cyl('rb', 4.5, -21, 18, 'steel', c=(0, sy*33), n=6) for sy in (-1, 1)]
rod = join('rod_1', [rod]+bolts)

ch = S['compHeight']; pr = B-.35
prof = [(0, ch-S['dishDepth']), (S['dishRadius']-1, ch-S['dishDepth']), (S['dishRadius'], ch), (pr-.8, ch), (pr, ch-.8)]
for g in (6, 11.5, 17): prof += [(pr, ch-g+1.0), (pr-3.4, ch-g+1.0), (pr-3.4, ch-g-1.0), (pr, ch-g-1.0)]
prof += [(pr, -22), (pr-3.5, -22), (pr-4.5, 8), (pr-9, ch-9), (0, ch-8)]
pis = lathe('piston', prof, 'machined', 96)
boolean(pis, [box('sl', sorted((sx*28, sx*60)), (-60, 60), (-40, 8), 'machined', 5) for sx in (-1, 1)])
boolean(pis, [cyl('boss', 17, *sorted((sx*13, sx*33)), 'machined', 'X', bevel=1) for sx in (-1, 1)], 'UNION'); boolean(pis, cyl('ph', 11, -60, 60, 'steel', 'X'))
rings = []
for g in (6, 11.5, 17):
    z = ch-g; rings.append(lathe('ring', [(pr-3, z-.85), (B-.02, z-.85), (B-.02, z+.85), (pr-3, z+.85), (pr-3, z-.85)], 'dark_steel', 96))
pis = join('piston_1', [pis, cyl('gp', 10.9, -32, 32, 'steel', 'X', bevel=1)]+rings)
def inst(o, name): c = bpy.data.objects.new(name, o.data); bpy.context.collection.objects.link(c); return c
P_ = [pis]+[inst(pis, f'piston_{i}') for i in (2, 3, 4)]; R_ = [rod]+[inst(rod, f'rod_{i}') for i in (2, 3, 4)]
for i, x in enumerate(X):
    s = 1 if S['firingOffset'][i] % 360 == 0 else -1; P_[i].location = (x, 0, s*r+L); R_[i].location = (x, 0, s*r)

# ---------- valve train
def valve(d, mat):
    R = d/2; return lathe('v', [(0, 0), (R-.5, 0), (R, .6), (R, 1.6), (R-2, 3.6), (R*.55, 6.5), (5, 13), (3, 24), (3, 90), (2.4, 90.5), (2.4, 92), (3, 92.5), (3, 95.5), (0, 96)], mat, 40)
spring_path = [(9.6*math.cos(t), 9.6*math.sin(t), 0.6+31*t/(2*math.pi*5.5)) for t in [2*math.pi*5.5*i/150 for i in range(151)]]
spring = sweep('spring', spring_path, circle(1.5, 8), 'steel', up=Vector((0, 0, 1))); bucket = lathe('bucket', [(0, 24), (14.6, 24), (15.4, 23.2), (15.4, 0), (13.6, 0), (13.6, 20), (0, 20)], 'steel', 48)
src = {-1: valve(S['intakeDia'], 'steel'), 1: valve(S['exhaustDia'], 'forged')}
for i, x in enumerate(X):
    for s, nm in ((-1, 'in'), (1, 'ex')):
        for k, dx in enumerate((S['valveX'], -S['valveX'])):  # k=0 is the front valve of the pair
            for kind, o, d in (('valve', src[s], 0), ('spring', spring, 59), ('bucket', bucket, S['bucketTop']-24)):
                inclined(inst(o, f'{kind}_{nm}_{i+1}_{k}'), s, x+dx, d)
for o in (spring, bucket, *src.values()): bpy.data.objects.remove(o)

def lift(phi):  # cam degrees from the nose
    u = phi/(S['camDuration']/4*1.0); return 0 if abs(u) >= 1 else S['maxLift']*(1-u*u)**S['liftExponent']
def lobe(nose):  # true flat-follower envelope, so the lobe really touches the bucket at every angle
    pts = []
    for i in range(180):
        p = i*2-180; s = lift(p); ds = (lift(p+.05)-lift(p-.05))/math.radians(.1); a = math.radians(nose+p); Rr = S['camBase']+s
        pts.append((Rr*math.sin(a)+ds*math.cos(a), Rr*math.cos(a)-ds*math.sin(a)))
    return pts
for s, nm, cen, contact in ((-1, 'in', S['intakeCentre'], 180-S['valveAngle']), (1, 'ex', S['exhaustCentre'], 180+S['valveAngle'])):
    rear, frt = [cyl('sh', 12, -200, x1, 'steel', 'X')], [cyl('sh', 12, x1, 228, 'steel', 'X'), gear(S['camSprocketR'], bx-12, bx+12, 40), cyl('cb', 10, 226, 236, 'steel', 'X', n=6)]
    for i, x in enumerate(X):
        for k, dx in enumerate((S['valveX'], -S['valveX'])):
            (frt if i == 0 and k == 0 else rear).append(prism('lobe', lobe(contact-(cen+S['firingOffset'][i])/2), x+dx-7, x+dx+7, 'machined'))
    for suf, l in (('rear', rear), ('front', frt)): o = join(f'cam_{nm}_{suf}', l); o.location = (0, *axis(s, S['camDist']))
cy, cz = axis(1, S['camDist'])
loop = hull(circle(S['crankSprocketR']+1.5, 60)+circle(S['camSprocketR']+1.5, 90, (cy, cz))+circle(S['camSprocketR']+1.5, 90, (-cy, cz)))
sweep('belt', [(bx, a, b) for a, b in loop], [(-10, -1.4), (10, -1.4), (10, 1.4), (-10, 1.4)], 'rubber', closed=True)

# ---------- ignition, manifolds, dressing
pl = lathe('plug', [(0, APEX-1.5), (2.4, APEX-1.5), (2.4, APEX+1), (6.6, APEX+1), (6.6, 247), (10.3, 247), (10.3, 256), (6, 257), (5, 290), (3, 291), (3, 296), (0, 296)], 'ceramic', 36)
for p in pl.data.polygons:
    pass
pl.data.materials.append(bpy.data.materials['steel'])
for p in pl.data.polygons:
    if p.center.z < 256.5 or p.center.z > 290.5: p.material_index = 1
ge = sweep('ge', [(0, 6, APEX+1), (0, 6, APEX-3), (0, 5, APEX-4.2), (0, -1.5, APEX-4.2)], [(-1.4, -.7), (1.4, -.7), (1.4, .7), (-1.4, .7)], 'steel'); pl = join('plug_1', [pl, ge])
coil = join('coil_1', [cyl('ct', 7.5, 288, 372, 'rubber', n=32), box('cc', (-17, 17), (-21, 27), (393, 416), 'rubber', 4), cyl('cr', 15.2, 368, 394, 'rubber', n=40)])
for i, x in enumerate(X):
    for o in ('plug', 'coil'):
        q = {'plug': pl, 'coil': coil}[o]; q = q if i == 0 else inst(q, f'{o}_{i+1}'); q.location.x = x
man = []
for x in X:
    p = bezier([(x, -88, 262), (x, -150, 268), (x, -205, 300), (x, -190, 372)]); man.append(sweep('run', p, circle(21, 28), 'painted')); man.append(box('fl', (x-38, x+38), (-98, -90), (240, 284), 'painted', 4))
pln = cyl('plen', 44, -190, 190, 'painted', 'X', c=(-180, 385), bevel=14); man.append(pln); man.append(cyl('thr', 34, 186, 232, 'cast_aluminium', 'X', c=(-180, 385), bevel=3)); join('manifold_in', man)
ex = []
for i, x in enumerate(X):
    tx = x*.28; p = bezier([(x, 88, 262), (x, 170, 268), (tx, 185, 200), (tx, 160, 60)]); ex.append(sweep('hd', p, circle(18, 28), 'cast_iron')); ex.append(box('fl', (x-36, x+36), (90, 98), (242, 282), 'cast_iron', 4))
ex.append(cyl('coll', 40, 20, 66, 'cast_iron', c=(0, 160), n=48, bevel=8)); ex.append(cyl('dp', 26, -170, 24, 'cast_iron', c=(0, 160), n=48)); join('manifold_ex', ex)
dr = [cyl('of', 36, 74, 160, 'painted', 'Y', c=(-120, 20), bevel=6)]
dr += [cyl('cbolt', 6, 390, 398, 'steel', c=(x, sy*74), n=6, bevel=.8) for x in (-184,-96,0,96,184) for sy in (-1, 1)]
join('dressing', dr)
out = os.path.join(R0, 'assets/models/four-stroke-engine.glb'); export(out)
json.dump({'belt': loop}, open(os.path.join(H, 'belt.json'), 'w'))
print('GLB', os.path.getsize(out)//1024, 'KB', len(bpy.data.objects), 'objects', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'), 'polys')
bad = [o.name for o in bpy.data.objects if o.type == 'MESH' and len(o.data.polygons) < 12 and o.name != 'oil_full']; print('suspicious:', bad)

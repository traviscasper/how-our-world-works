"""Three-phase interior-magnet traction motor with reduction gear, built from spec.json. Axes (Blender): X = shaft, +X front. Z up.
Angles are clockwise from the top seen from the front. Castings are exported _full, _front (face-on, housing sliced) and _side (cut lengthwise)."""
import sys, os, json, math
H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
S = json.load(open(H+'/../spec.json')); G = S['gears']; reset()
rb, ro, ry = S['bore']/2, S['statorOD']/2, S['statorOD']/2-S['yokeT']; h = S['stack']/2; tw = S['toothW']/2; XF = h+1; RH = S['housingR']; rr = rb-S['gap']
def pol(r, deg): a = math.radians(90-deg); return r*math.cos(a), r*math.sin(a)
def arc(r, a, b, n): return [pol(r, a+(b-a)*i/(n-1)) for i in range(n)]
# ---------- stator
yoke = prism('yoke', circle(ro, 144), -h, h, 'lamination'); boolean(yoke, cyl('yi', ry, -80, 80, 'lamination', 'X', n=144))
hs = 180/S['slots']-math.degrees(math.asin(S['slotOpen']/2/rb)); rs = rb+S['shoeT']
tooth = prism('tooth_0', arc(rb, -hs, hs, 13)+[pol(rs, hs), (tw, rs+4), (tw, math.sqrt((ry+.4)**2-tw*tw)), (-tw, math.sqrt((ry+.4)**2-tw*tw)), (-tw, rs+4), pol(rs, -hs)], -h, h, 'lamination')
wires, d = [], 4.1
for lay in range(2):
    for i in range(5):
        hw, hl, z = tw+1.6+d/2+lay*(d+.15), h+2+d/2+lay*(d+.15), rs+7.4+i*(d+.12); R = 4+lay*d; P = []
        for cx, cy, a0 in ((hl-R, hw-R, 0), (-hl+R, hw-R, 90), (-hl+R, -hw+R, 180), (hl-R, -hw+R, 270)): P += [(cx+R*math.cos(math.radians(a0+t)), cy+R*math.sin(math.radians(a0+t)), z) for t in (0, 22.5, 45, 67.5, 90)]
        wires.append(sweep('w', P, circle(d/2, 10), 'copper', closed=True, up=Vector((0, 0, 1))))
former = box('former', (-h-1.6, h+1.6), (-tw-1.4, tw+1.4), (rs+4.6, rs+5.6), 'insulation'); coil = join('coil_0', wires); boolean(former, box('t', (-h-.2, h+.2), (-tw-.1, tw+.1), (0, 200), 'insulation')); coil = join('coil_0', [coil, former])
def inst(o, name, deg): c = bpy.data.objects.new(name, o.data); bpy.context.collection.objects.link(c); c.rotation_euler = (-math.radians(deg), 0, 0); return c
for j in range(1, S['slots']): inst(tooth, f'tooth_{j}', 30*j); inst(coil, f'coil_{j}', 30*j)
def turned(o, deg): c = copy(o, 'tmp'); c.data.transform(Matrix.Rotation(-math.radians(deg), 4, 'X')); return c
cutter = lambda: box('cut', (-400, 400), (0, 400), (-400, 400), 'cut_face')
hy = boolean(copy(yoke, 'y'), cutter()); half = [hy]
for j in (0, 6): half += [boolean(turned(tooth, 30*j), cutter())]
for j in range(7, 12): half += [turned(tooth, 30*j)]
join('core_side', half); wc = []
for j in (0, 6):
    for w in range(10):  # cut each wire on its own so every strand gets a clean red end
        lay, i = divmod(w, 5); hw, hl, z = tw+1.6+d/2+lay*(d+.15), h+2+d/2+lay*(d+.15), rs+7.4+i*(d+.12); s = 1 if j == 0 else -1
        for e in (-1, 1): wc.append(sweep('e', [(e*hl, -.01, s*z), (e*hl, -hw+4+lay*d, s*z), (e*(hl-1.2-lay), -hw+1.5+lay, s*z), (e*(hl-4-lay*d), -hw, s*z), (0, -hw, s*z)], circle(d/2, 10), 'copper', up=Vector((0, 0, 1))))
wc += [turned(coil, 30*j) for j in range(7, 12)]; join('coils_side', wc)
yoke.name = 'yoke_full'
# ---------- rotor
rot = prism('rotor', circle(rr, 144), -h, h, 'lamination'); boolean(rot, cyl('sb', S['shaftR'], -80, 80, 'lamination', 'X')); mn, ms = [], []; mw, mt, mr = S['magnetW']/2, S['magnetT'], S['magnetR']
for k in range(8):
    M = Matrix.Rotation(-math.radians(45*k), 4, 'X'); q = prism('pk', [(-mw-3.5, mr+3), (-mw-.1, mr-.1), (mw+.1, mr-.1), (mw+3.5, mr+3), (mw+2, mr+mt+1), (mw+.1, mr+mt+.1), (-mw-.1, mr+mt+.1), (-mw-2, mr+mt+1)], -80, 80, 'lamination'); q.data.transform(M); boolean(rot, q)
    g = box('mg', (-h, h+.6), (-mw, mw), (mr, mr+mt), 'magnet_n' if k % 2 == 0 else 'magnet_s'); g.data.transform(M); (mn if k % 2 == 0 else ms).append(g)
    y, z = pol(38, 45*k+22.5); boolean(rot, cyl('lh', 8, -80, 80, 'lamination', 'X', c=(y, z), n=32))
r0 = S['shaftR']; x1, x2 = G['x1'], G['x2']; pa = math.pi/2; mid, out_ = G['mid'], G['out']
pm = mesh_phase((0, 0), mid, G['z1'], G['z2'], pa); po = mesh_phase(mid, out_, G['z3'], G['z4'], 0)
join('rotor', [rot, cyl('sh', r0-.05, -78, XF, 'steel', 'X'), cyl('sh2', 15, -128, -78, 'steel', 'X'), cyl('ep', 66, -h-4, -h, 'machined', 'X', bevel=1, n=96), spur('pin', G['m1'], G['z1'], x1-14, x1+14, 'steel', phase=pa)])
join('magnets_n', mn); join('magnets_s', ms)
join('rotor_front', [cyl('ep', 66, h+.8, h+5, 'machined', 'X', bevel=1, n=96), cyl('sf', r0-.05, XF, 80, 'steel', 'X'), cyl('sf2', 15, 80, 108, 'steel', 'X'), cyl('res', 24, 98, 104, 'dark_steel', 'X', n=8)])
def bearing(name, x, ri, ro_, w=14):
    def ring(a, b): return lathe('rg', [(a, -w/2), (b, -w/2), (b, w/2), (a, w/2), (a, -w/2)], 'steel', 64)
    m = (ri+ro_)/2; br = (ro_-ri)*.27; o = [ring(ri, m-br*.7), ring(m+br*.7, ro_)]
    for r in o: r.data.transform(Matrix.Rotation(math.pi/2, 4, 'Y'))
    n = int(2*math.pi*m/(br*2.5))
    for i in range(n):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=br); a = 2*math.pi*i/n; bmesh.ops.translate(bm, verts=bm.verts, vec=(0, m*math.cos(a), m*math.sin(a))); o.append(obj('ball', bm, 'machined'))
    o = join(name, o); o.data.transform(Matrix.Translation((x, 0, 0))); return o
bearing('bearing_front', 88, 15, 34); bearing('bearing_rear', -84, 15, 34)
# ---------- gears (own origins, so the page can spin them)
cs = join('gear_mid', [spur('g2', G['m1'], G['z2'], x1-12, x1+12, 'forged', phase=pm, bore=14, holes=6), spur('g3', G['m2'], G['z3'], x2-17, x2+15, 'steel', phase=0), cyl('ms', 14, -166, -80, 'steel', 'X')]); cs.location = (0, *mid)
fg = join('gear_out', [spur('g4', G['m2'], G['z4'], x2-14, x2+14, 'forged', phase=po, bore=20, holes=6), cyl('os', 20, -184, -66, 'steel', 'X'), cyl('of', 38, -66, -58, 'machined', 'X', bevel=2), cyl('of2', 38, -192, -184, 'machined', 'X', bevel=2)]); fg.location = (0, *out_)
# ---------- castings
hs_ = cyl('housing', RH, -75, 75, 'cast_aluminium', 'X', n=144, bevel=2); ribs = []
for i in range(24):
    if i not in (0, 1, 23): b = box('rib', (-68, 68), (-2.5, 2.5), (RH-3, RH+6), 'cast_aluminium', 1.5); b.data.transform(Matrix.Rotation(-math.radians(15*i), 4, 'X')); ribs.append(b)
boolean(hs_, ribs+[box('pad', (-74, 74), (-72, 72), (90, 138), 'cast_aluminium', 2)], 'UNION'); boolean(hs_, cyl('hi', ro+.05, -90, 90, 'machined', 'X', n=144))
for i in range(6):
    x = -60+24*i; c = lathe('ch', [(119, x-8), (125, x-8), (125, x+8), (119, x+8), (119, x-8)], 'coolant', 144) if False else None
    ring = cyl('c1', 125.2, x-8, x+8, 'painted', 'X', n=144); boolean(ring, cyl('c2', 119, x-9, x+9, 'painted', 'X', n=144)); boolean(hs_, ring)
inv = box('inverter', (-74, 74), (-72, 72), (138.5, 200), 'painted', 6); boolean(inv, box('ii', (-69, 69), (-67, 67), (142, 195), 'dark_steel', 3)); boolean(inv, [box('fin', (-60, 60), (y-2, y+2), (198, 206), 'painted', 1) for y in range(-60, 61, 12)], 'UNION')
cov = cyl('cover', RH, 75.3, 92, 'cast_aluminium', 'X', n=144, bevel=3); boolean(cov, [cyl('hubb', 46, 80, 112, 'cast_aluminium', 'X', bevel=4)]+[prism('rb', [(-3, 30), (3, 30), (3, 124), (-3, 124)], 90, 98, 'cast_aluminium', bevel=1) for _ in ()], 'UNION')
rbs = []
for i in range(8): b = box('rb', (90, 97), (-3, 3), (40, 122), 'cast_aluminium', 1.5); b.data.transform(Matrix.Rotation(-math.radians(45*i+22.5), 4, 'X')); rbs.append(b)
boolean(cov, rbs, 'UNION'); boolean(cov, [cyl('ci', ro, 60, 80.5, 'machined', 'X', n=144), cyl('bs', 34.1, 60, 95.2, 'machined', 'X'), cyl('rs', 28, 90, 108, 'machined', 'X')])
hub = hull(circle(108, 48)+circle(108, 48, mid)+circle(112, 48, out_)); inn = hull(circle(100, 48)+circle(101, 48, mid)+circle(104, 48, out_))
gc = prism('gearcase', hub, -172, -76, 'cast_aluminium', bevel=5); boolean(gc, cyl('gd', RH, -90, -75.5, 'cast_aluminium', 'X', n=144), 'UNION'); boolean(gc, prism('gi', inn, -164, -92, 'machined', bevel=3)); boolean(gc, [cyl('gb', 34.1, -95, -70, 'machined', 'X'), cyl('gm', 14.2, -168, -76.5, 'machined', 'X', c=mid), cyl('go', 21, -200, -60, 'machined', 'X', c=out_), cyl('gs', ro-14, -84, -70, 'machined', 'X', n=144)])
for o, sides in ((hs_, 'fs'), (inv, 'fs'), (cov, 's'), (gc, 's')):
    n = o.name
    for suf, c, k in (('front', ((XF, 500), (-500, 500)), 'f'), ('side', ((-500, 500), (0, 500)), 's')):
        if k in sides: q = copy(o, f'{n}_{suf}'); boolean(q, box('cut', *c, (-500, 500), 'cut_face'))
    o.name = n+'_full'
# ---------- inside the inverter: three switch modules, capacitor, busbars down to the coils
el = [box('mod', (x-17, x+17), (-45, 5), (142, 154), 'dark_steel', 2) for x in (-44, 0, 44)]+[box('cap', (-62, 62), (14, 60), (142, 178), 'insulation', 4), box('pcb', (-64, 64), (-60, 8), (166, 168), 'ceramic')]
join('electronics', el); bb = []
for i, x in enumerate((-44, 0, 44)): bb.append(sweep('bb', [(x, -48, 156), (x, -58, 156), (x, -60, 153), (x, -60, 118)], [(-6, -1.2), (6, -1.2), (6, 1.2), (-6, 1.2)], 'copper'))
join('busbars', bb)
join('dressing', [cyl('cb', 5, 91, 97, 'steel', 'X', c=pol(RH-9, 15+30*i), n=6, bevel=.6) for i in range(12)]+[sweep('hv', [(74, y, 168), (100, y, 168), (130, y*1.1, 160), (150, y*1.3, 130)], circle(8, 16), 'cable', up=Vector((0, 1, 0))) for y in (-22, 22)]) if False else join('dressing', [cyl('cb', 5, 91, 97, 'steel', 'X', c=pol(RH-9, 15+30*i), n=6, bevel=.6) for i in range(12)])
hv = []
for y in (-24, 24): hv.append(sweep('hv', bezier([(-74, y, 170), (-110, y, 172), (-150, y-20, 160), (-165, y-60, 105)], 18), circle(7.5, 16), 'cable', up=Vector((0, 1, 0)))); hv.append(cyl('gl', 12, -84, -73, 'dark_steel', 'X', c=(y, 170), n=24, bevel=1))
join('hv_cables', hv); pk = [cyl('pp', 9, 0, 1, 'cast_aluminium')]; bpy.data.objects.remove(pk[0])
box('battery', (-620, 620), (-2300, -520), (-250, -130), 'painted', 18)
out = os.path.join(R0, 'assets/models/electric-motor.glb'); export(out); print('GLB', os.path.getsize(out)//1024, 'KB', sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH'), 'polys;', len(bpy.data.objects), 'objects'); print('sorted', sorted(o.name for o in bpy.data.objects))

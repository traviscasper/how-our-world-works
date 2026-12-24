"""A real QR code (version 2, level H) with torn pieces. Every square comes from research/code.json, where each square is also marked as finder, message or repair. The code still scans with the first piece gone."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
import json; from shapely.geometry import Polygon, box as rect; from shapely.ops import unary_union
J = json.load(open(os.path.join(H, '../research/code.json'))); M, F, CW, n, S = J['M'], J['F'], J['cw'], 25, 12
hole, big = Polygon(J['hole']), Polygon(J['big']); polys = lambda g: [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > .02]
Y = lambda c: (c-12.5)*S
Zz = lambda r: (12.5-r)*S+20
def slab(nm, q, x0, x1, m): # shapely shape in (column, row) -> upright sheet facing +X
    pts = [(Y(c), Zz(r)) for c, r in list(q.exterior.coords)[:-1]]; pts = pts if Polygon(pts).exterior.is_ccw else pts[::-1]; return prism(nm, pts, x0, x1, m, 'X')
sheet = rect(-4, -4, 29, 29); paper = sheet.difference(unary_union([hole, big])); fin = lambda r, c: (r < 7 and c < 7) or (r < 7 and c > 17) or (r > 17 and c < 7)
def group(nm, shape, keep): # one strip per run of dark squares in a row, so light squares inside dark areas stay light
    out_ = []
    for r in range(n):
        c = 0
        while c < n:
            if M[r][c] and keep(r, c):
                a = c
                while c < n and M[r][c] and keep(r, c): c += 1
                out_ += polys(rect(a, r-.004, c, r+1.004).intersection(shape))
            else: c += 1
    if out_: join(nm, [slab('q', p, 0, 1.2, 'graphite') for p in out_ if not len(p.interiors)])
parts = polys(paper); pw = []
for p in parts: # paper has a hole: cut it into two simple pieces through the hole
    if len(p.interiors): cx = hole.centroid.x; x0, y0, x1, y1 = p.bounds; pw += [z for h in (rect(x0-1, y0-1, cx, y1+1), rect(cx, y0-1, x1+1, y1+1)) for z in polys(p.intersection(h))]
    else: pw.append(p)
join('paper', [slab('p', p, -2.5, 0, 'white') for p in pw]); shape = paper
for i, k in enumerate((lambda r, c: r < 8 and c < 8, lambda r, c: r < 8 and c > 16, lambda r, c: r > 16 and c < 8)): group(f'finder_{i}', shape, lambda r, c, k=k: fin(r, c) and k(r, c))
group('squares', shape, lambda r, c: not fin(r, c))
cen = hole.centroid; bc = big.centroid
for nm, hh, ce in (('scrap', hole, cen), ('rip', big, bc)):
    slabs = [slab('p', hh, -2.5, 0, 'white')]; group('tmpg', hh, lambda r, c: not fin(r, c)); o = join(nm, slabs+[bpy.data.objects['tmpg']]); shift(o, 0, -Y(ce.x), -Zz(ce.y)); o.location = (0, Y(ce.x), Zz(ce.y))
free = [(r, c) for r in range(n) for c in range(n) if 0 <= CW[r][c] < 99]
for nm, m, t in (('t_message', 'gold', lambda w: w < 16), ('t_repair', 'accent', lambda w: w >= 16)): join(nm, [box('t', (1.3, 2.2), (Y(c)+.7, Y(c+1)-.7), (Zz(r+1)+.7, Zz(r)-.7), m) for r, c in free if t(CW[r][c]) and not hole.intersects(rect(c, r, c+1, r+1).buffer(-.2))])
lost = sorted({CW[r][c] for r, c in free if hole.intersection(rect(c, r, c+1, r+1)).area > .5}); print('lost', lost)
for i, w in enumerate(lost): # one rebuilt piece = up to eight squares
    ps = [q for r, c in free if CW[r][c] == w for q in polys(rect(c, r, c+1, r+1).intersection(hole)) if M[r][c]]; join(f'fix_{i}', [slab('x', q, 0, 1.2, 'cut_face') for q in ps])
slab('fixpaper', hole.buffer(-.02), -2.5, -.2, 'separator').name = 'fixpaper'
W, T = 212, 262; join('phone', [box('a', (120, 132), sorted((s*W, s*(W-16))), (20-T, 20+T), 'dark_steel', 5) for s in (-1, 1)]+[box('b', (120, 132), (-W, W), sorted((20+s*T, 20+s*(T-16))), 'dark_steel', 5) for s in (-1, 1)])
join('corners', [b for sy in (-1, 1) for sz in (-1, 1) for b in (box('c', (124, 128), sorted((sy*180, sy*140)), sorted((20+sz*180, 20+sz*174)), 'gold'), box('d', (124, 128), sorted((sy*180, sy*174)), sorted((20+sz*180, 20+sz*140)), 'gold'))]); box('scan', (124, 126), (-180, 180), (-2, 2), 'lamp').location = (0, 0, 20); out('torn-qr-code')

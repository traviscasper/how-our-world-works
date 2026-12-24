"""Generic small sailboat, bow toward +Y, with keel, one curved mainsail and a jib, plus force arrows and a buoy. Waterline at z = 0."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
def lerp(a, b, u): return a+(b-a)*u
ST = [(-120, 30, -6, 24), (-90, 36, -14, 23), (-20, 42, -20, 22), (40, 36, -18, 24), (90, 20, -9, 27), (125, 1.5, 6, 31)]
def at(y):
    for a, b in zip(ST, ST[1:]):
        if a[0] <= y <= b[0]+1e-6: u = (y-a[0])/(b[0]-a[0]); u = u*u*(3-2*u)*.4+u*.6; return [lerp(a[i], b[i], u) for i in (1, 2, 3)]
def sec(w, k, d, n=14): p = [(w*math.sin(math.pi/2*(i/n)**.62)*(1+.04*i/n), lerp(k, d, i/n)) for i in range(n+1)]; return [(-z, x) for x, z in p]+[(-z, -x) for x, z in p[::-1]]
h = sweep('h', [(0, -120+245*i/60, 0) for i in range(61)], lambda u: sec(*at(min(125, -120+245*u))), 'painted'); h['smooth'] = 50
join('hull', [h, box('ck', (-20, 20), (-88, -24), (22, 27), 'sand', 2), box('cb', (-20, 20), (-18, 44), (22, 38), 'white', 4), box('cw', (-20.6, 20.6), (-8, 34), (29, 34), 'glass_dark'), cyl('m', 2.4, 20, 330, 'steel', c=(0, 48), n=20), box('rd', (-1.5, 1.5), (-124, -108), (-46, 6), 'forged', 1), pipe('st', [(0, 124, 30), (0, 48, 318)], .8, 'steel', 8), pipe('bs', [(0, -118, 26), (0, 48, 328)], .8, 'steel', 8)])
kl = prism('k', [(-34, -14), (30, -14), (18, -92), (-22, -92)], -3.4, 3.4, 'cut_face', 'X', 2); join('keel', [kl, along_y('b', [(0, -34), (6, -26), (8, -4), (6, 18), (0, 26)], 'forged', 28, c=(0, -96))])
def sail(n, luff, head, clew, belly, m, N=16, K=12):   # curved sheet: chord from the luff (front) to the leech (back), bulging toward +X
    import bmesh as BM; b = BM.new(); V = []
    for i in range(N+1):
        v = i/N; a = [lerp(luff[k], head[k], v) for k in (0, 1, 2)]; c = [lerp(clew[k], head[k], v*.985) for k in (0, 1, 2)]; row = []
        for j in range(K+1): u = j/K; bl = belly*(1-v*.75)*4.6*u*(1-u)*(1-.55*u); row.append([lerp(a[k], c[k], u) for k in (0, 1, 2)]); row[-1][0] += bl
        V.append(row)
    F = [[b.verts.new((p[0]+d, p[1], p[2])) for p in r] for d in (0, 1.2) for r in V]; n1 = N+1
    for i in range(N):
        for j in range(K):
            b.faces.new((F[i][j], F[i][j+1], F[i+1][j+1], F[i+1][j])); q = i+n1; b.faces.new((F[q][j], F[q+1][j], F[q+1][j+1], F[q][j+1]))
    for i in range(N): q = i+n1; b.faces.new((F[i][0], F[i+1][0], F[q+1][0], F[q][0])); b.faces.new((F[i][K], F[q][K], F[q+1][K], F[i+1][K]))
    for j in range(K): b.faces.new((F[0][j], F[n1][j], F[n1][j+1], F[0][j+1])); b.faces.new((F[N][j], F[N][j+1], F[N+n1][j+1], F[N+n1][j]))
    o = obj(n, b, m, 60); return o
mn = join('main', [sail('m', (0, 0, 50), (0, 0, 316), (0, -140, 50), 26, 'white'), pipe('bm', [(0, 0, 47), (0, -144, 47)], 2.6, 'steel', 14)]); mn.location = (0, 46, 0)
jb = sail('jib', (0, 0, 0), (0, -72, 262), (0, -74, 6), 15, 'white'); jb.location = (0, 122, 40)
def arrow(n, m): return along_y(n, [(0, 0), (3.6, 0), (3.6, 72), (10, 72), (0, 100)], m, 28)
arrow('arrow_pull', 'gold'); arrow('arrow_side', 'cut_face'); arrow('arrow_keel', 'accent'); arrow('arrow_go', 'grass')
box('sea', (-3200, 3200), (-3200, 3200), (-200, -1), 'water'); box('seabed', (-3200, 3200), (-3200, 3200), (-206, -200), 'painted')
join('buoy', [lathe('b', [(0, -14), (22, -10), (26, 4), (10, 40), (0, 42)], 'cut_face', 40), cyl('p', 1.6, 40, 92, 'steel', n=12), prism('f', [(0, 92), (0, 70), (30, 81)], -.6, .6, 'gold')]); out('sailboat')

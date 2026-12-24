"""Generic can lid, sectioned on its centre line. The tab lies along Y with its nose at -Y; the rivet is at the origin and the lid surface is at z = 0."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
CX = dict(x=(0, 900)); DY = (-66, -5)
def door(r=0, z0=-9, z1=9, m='machined'):   # rounded opening between the rivet and the rim
    c, w, h = sum(DY)/2, 24-r, (DY[1]-DY[0])/2-r; return prism('d', [(w*math.copysign(abs(math.cos(a))**.8, math.cos(a)), c+h*math.copysign(abs(math.sin(a))**.8, math.sin(a))) for a in [2*math.pi*i/56 for i in range(56)]], z0, z1, m, 'Z')
lid = lathe('lid', [(0, -1.5), (84, -1.5), (87, -12), (91, -12), (97, 10), (103, 13), (107, 8), (105, 5), (102, 9), (99, 7), (93.5, -14.5), (85, -14.5), (82, -3.4), (0, -3.4)][::-1], 'cast_aluminium', 128); boolean(lid, door(0)); cut_only(lid, **CX)
w = lathe('wall', [(107, 8), (108.5, 5), (108.5, -30), (118, -62), (118, -330), (116.8, -330), (116.8, -62), (107, -29.5), (107, 8)], 'cut_face', 128); w.data.materials[0] = bpy.data.materials['accent']; cut_only(w, **CX)
d = door(.7, -3.4, -1.5, 'cast_aluminium'); shift(d, 0, -DY[0], 2.4); d.name = 'door'; cut_only(d, **CX); bpy.data.objects['door'].location = (0, DY[0], -2.4)
sweep('groove', [(24.4*math.copysign(abs(math.cos(a))**.8, math.cos(a)), sum(DY)/2+31*math.copysign(abs(math.sin(a))**.8, math.sin(a)), -1.3) for a in [math.radians(-125-290*i/60) for i in range(61)]], circle(.8, 8), 'dark_steel', up=Vector((0, 0, 1)))
join('rivet', [cyl('r', 5.6, -3, 5.4, 'gold', n=40, bevel=1), cyl('h', 8.4, 4.2, 6.6, 'gold', n=40, bevel=.8)])
out_ = [(-10, -27), (0, -30), (10, -27), (16, -14), (18, 10), (18, 50), (13, 62), (0, 65), (-13, 62), (-18, 50), (-18, 10), (-16, -14)]
tb = prism('tab', out_, 0, 4, 'machined', 'Z', 1.2); boolean(tb, prism('h', [(-11, 24), (11, 24), (12, 48), (7, 56), (-7, 56), (-12, 48)], -5, 9, 'machined', 'Z')); boolean(tb, sweep('sl', [(9.6*math.cos(math.radians(a)), 9.6*math.sin(math.radians(a)), 2) for a in range(-15, 196, 6)], [(1.2, -9), (1.2, 9), (-1.2, 9), (-1.2, -9)], 'machined', up=Vector((0, 0, 1)))); tb.name = 'tab'
q = cyl('soda', 116, -330, -70, 'water', n=96); boolean(q, box('c', (0, 200), (-200, 200), (-400, 0), 'water')); q.name = 'soda'
f = lathe('finger', [(0, -15)]+[(13*math.cos(a), 15*math.sin(a)) for a in [-math.pi/2*(1-k/10) for k in range(1, 11)]]+[(13.5, 40), (15, 90), (0, 92)], 'sand', 36); rot(f, -62, 'X'); out('soda-can-tab')

"""A silicon microphone cut in half. About 100 units = 1 mm across; layers are drawn far too thick. The rice grain is for size."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *; import random
reset(); out = lambda n: (export(os.path.join(R0, f'assets/models/{n}.glb')), print('ok', os.path.getsize(os.path.join(R0, f'assets/models/{n}.glb'))//1024, 'KB'))
b = box('board', (-150, 150), (-190, 190), (-16, 0), 'grass', 2); boolean(b, cyl('h', 20, -30, 10, 'gold', c=(0, -70), n=48)); b.name = 'board'; cut_only(b, x=(0, 900), face='cut_face')
join('port', [turn('p', [(20, -17), (32, -17), (32, -15.5), (20, -15.5), (20, -17)], 'gold', 'Z', 48)]); shift(bpy.data.objects['port'], 0, -70, 0); cut_only(bpy.data.objects['port'], x=(0, 900), face='gold')
d = box('die', (-76, 76), (-146, 6), (0, 56), 'silicon', 0); boolean(d, shift(lathe('c', [(0, -5), (46, -5), (54, 60), (0, 60)], 'silicon', 64), 0, -70, 0)); d.name = 'die'; cut_only(d, x=(0, 900))
def disc(n, prof, m, face='cut_face'): o = shift(turn(n, prof+prof[:1], m, 'Z', 72), 0, -70, 0); o.name = n; return cut_only(o, x=(0, 900), face=face)
disc('spacer_a', [(56, 56), (74, 56), (74, 62), (56, 62)], 'oxide'); disc('spacer_b', [(56, 64), (74, 64), (74, 86), (56, 86)], 'oxide')
R = 57; n = 14; sk = lathe('skin', [(R*i/n, 10*(1-(i/n)**2)**2+.9) for i in range(n+1)]+[(R*i/n, 10*(1-(i/n)**2)**2-.9) for i in range(n, -1, -1)], 'accent', 72); cut_only(sk, x=(0, 900), face='accent').location = (0, -70, 63)
bp = cyl('plate', 74, 86, 94, 'gold', c=(0, 0), n=96)
for i in range(-4, 5):
    for j in range(-4, 5):
        x, y = i*13+(j % 2)*6.5, j*12
        if math.hypot(x, y) < 50 and x < 8: boolean(bp, cyl('h', 3.9, 80, 100, 'gold', c=(x, y), n=16))
bp.name = 'plate'; bp = cut_only(bp, x=(0, 900)); shift(bp, 0, -70, 0)
box('chip', (-60, 60), (50, 140), (0, 26), 'graphite', 2); cut_only(bpy.data.objects['chip'], x=(0, 900)); join('chip_top', [box('t', (-54+i*12, -46+i*12), (60+j*18, 72+j*18), (26, 26.8), 'gold') for i in range(4) for j in range(4)])
join('wires', [pipe('w', bezier([(-20-k*22, -2, 92 if k == 0 else 64), (-20-k*22, 20, 130), (-20-k*22, 44, 100), (-20-k*22, 58, 27)], 16), 1.5, 'gold', 10) for k in range(2)]); join('wires_out', [pipe('w', bezier([(-20-k*22, 134, 27), (-20-k*22, 142, 60), (-20-k*22, 158, 50), (-20-k*22, 168, 1)], 14), 1.5, 'gold', 10) for k in range(2)])
l = box('lid', (-146, 146), (-186, 186), (0, 176), 'steel', 8); boolean(l, box('i', (-138, 138), (-178, 178), (-10, 168), 'steel', 5)); l.name = 'lid'; cut_only(l, x=(0, 900))
shift(rot(lathe('rice', [(0, -300), (30, -286), (66, -220), (88, -110), (94, 10), (84, 140), (58, 236), (26, 288), (0, 298)], 'separator', 48), 90, 'X'), -60, 560, 78); bpy.data.objects['rice'].name = 'rice'; box('table', (-420, 300), (-420, 960), (-40, -17), 'concrete', 3); out('tiny-microphone')

"""Cylindrical lithium-ion cell (rolled electrodes) and an enlarged flat stack of the same layers. 1 unit = 0.175 mm for the cell; the stack is not to scale."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
reset()
can = lathe('can', [(0, -200), (56, -200), (60, -196), (60, 176), (54, 184), (54, 196), (57, 200), (55, 200), (52, 196), (52, 184), (57, 174), (57, -195), (55, -197), (0, -197)], 'machined', 96); section(can, x=(0, 400))
cap = lathe('cap', [(0, 212), (20, 212), (23, 209), (23, 200), (46, 198), (50, 194), (50, 189), (0, 189)], 'machined', 96); section(cap, x=(0, 400))
gk = lathe('gasket', [(50.2, 187), (52, 187), (52, 197), (50.2, 197), (50.2, 187)], 'rubber', 96); section(gk, x=(0, 400))
pitch, turns = 6.6, 7; r = 7.5
for nm, mat, off, th in (('copper', 'copper', 0, .9), ('graphite', 'graphite', .9, 1.9), ('sep1', 'separator', 2.8, .5), ('oxide', 'oxide', 3.3, 1.9), ('alu', 'machined', 5.2, .9), ('sep2', 'separator', 6.1, .5)):
    N = turns*48; o = [(r+off+pitch*i/48, 2*math.pi*i/48) for i in range(N+1)]
    pts = [(q*math.cos(a), q*math.sin(a)) for q, a in o]+[((q+th)*math.cos(a), (q+th)*math.sin(a)) for q, a in o[::-1]]
    hi = 176 if 'sep' in nm else 171; roll = prism(f'roll_{nm}', pts, -hi+2, hi, mat, 'Z'); boolean(roll, box('c', (0, 200), (-200, 200), (-300, 300), mat)); roll.name = f'roll_{nm}'
cyl('mandrel', 6.4, -170, 172, 'white')
# ---- enlarged stack, electrodes along Y
S = lambda n, y0, y1, m, x=60, z=105, b=1: box(n, (-x, x), (y0, y1), (-z, z), m, b)
S('stack_copper', -152, -138, 'copper', 62, 118); S('stack_alu', 138, 152, 'machined', 62, 118)
g = [S('g', -130+12*i, -127+12*i, 'graphite', b=.6) for i in range(8)]; join('stack_graphite', g)
ox = [S('o', 46+13*i, 52+13*i, 'oxide', b=.6) for i in range(7)]; join('stack_oxide', ox)
sp = box('stack_separator', (-62, 62), (-4, 4), (-110, 110), 'separator'); boolean(sp, [cyl('h', 7, -10, 10, 'separator', 'Y', c=(-42+28*i, -84+28*j), n=24) for i in range(4) for j in range(7)])
def wire(n, pts, m='copper'): return sweep(n, pts, circle(3.4, 14), m, up=Vector((1, 0, 0)))
wire('wire_left', bezier([(0, -145, 116), (0, -150, 215), (0, -130, 235), (0, -17, 235)], 30)); wire('wire_right', bezier([(0, 145, 116), (0, 150, 215), (0, 130, 235), (0, 17, 235)], 30))
base = lathe('lamp_base', [(0, 224), (17, 224), (17, 246), (13, 250), (0, 250)], 'machined', 48); gl = lathe('lamp_glass', [(0, 249), (12, 250), (15, 258), (27, 276), (27, 292), (17, 306), (0, 311)], 'glass', 48)
fil = sweep('lamp_filament', [(0, -7, 252), (0, -9, 280), (0, -4, 287), (0, 0, 280), (0, 4, 287), (0, 9, 280), (0, 7, 252)], circle(1.2, 8), 'lamp', up=Vector((1, 0, 0)))
export(os.path.join(R0, 'assets/models/lithium-ion-battery.glb')); print('ok', os.path.getsize(os.path.join(R0, 'assets/models/lithium-ion-battery.glb'))//1024, 'KB')

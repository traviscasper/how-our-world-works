"""Placeholder model: a 2:1 gear pair on a base plate. Replace with the real machine."""
import sys, os, json, math
H = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(H, '../../..'); sys.path.insert(0, os.path.join(R0, 'pipeline'))
from blender_kit import *
S = json.load(open(H+'/../spec.json')); EP = json.load(open(H+'/../episode.json')); reset(); m = S['module']; ra, rb = m*S['teethA']/2, m*S['teethB']/2; T = S['thickness']/2
def gear(name, n, mat):
    r = m*n/2; pts = []
    for i in range(n):
        for k, rr in ((-.40, r-1.2*m), (-.27, r), (-.13, r+m), (.13, r+m), (.27, r), (.40, r-1.2*m)): a = 2*math.pi*(i+k)/n; pts.append((rr*math.cos(a), rr*math.sin(a)))
    g = prism(name, pts, -T, T, mat, 'Y'); boolean(g, cyl('bore', 9, -40, 40, 'machined', 'Y')); return g
a = gear('gear_a', S['teethA'], 'steel'); b = gear('gear_b', S['teethB'], 'cast_iron'); b.location = (ra+rb, 0, 0)
for x in (0, ra+rb): cyl(f'shaft_{int(x > 0)}', 8.6, -30, 30, 'machined', 'Y', c=(x, 0), bevel=1)
box('base', (-60, ra+2*rb+20), (-40, 40), (-rb-24, -rb-10), 'cast_aluminium', 3)
export(os.path.join(R0, 'assets/models', EP['models']['machine'])); print('built', EP['models']['machine'])

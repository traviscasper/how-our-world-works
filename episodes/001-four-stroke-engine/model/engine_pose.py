"""Same kinematics as kit/engine-core.js, for Blender stills."""
import math, json, os
S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../engine.json')))
r, L = S['stroke']/2, S['rod']
def lift(theta_cyl, centre):
    d = (theta_cyl-centre+360) % 720-360; u = d/(S['camDuration']/2)
    return 0 if abs(u) >= 1 else S['maxLift']*(1-u*u)**S['liftExponent']
def pose(D, th, mode):
    """D: dict of imported objects, th: crank degrees, mode: full | front | side"""
    from mathutils import Matrix, Vector
    hide = lambda n, h: (setattr(D[n], 'hide_render', h))
    for n in D:
        for m in ('full', 'front', 'side'):
            if n.endswith('_'+m) and not n.startswith(('cam', 'crank')): hide(n, m != mode)
    f = mode == 'front'
    for n in ('crank_front', 'cam_in_front', 'cam_ex_front', 'belt', 'coil_1'): hide(n, f)
    for n in ('manifold_in', 'manifold_ex', 'dressing'): hide(n, mode != 'full')
    if mode == 'side': hide('belt', False)
    for n, k in (('crank_rear', 1), ('crank_front', 1), ('cam_in_rear', .5), ('cam_ex_rear', .5), ('cam_in_front', .5), ('cam_ex_front', .5)): D[n].rotation_mode = 'XYZ'; D[n].rotation_euler = (-math.radians(th*k), 0, 0)
    for i in range(4):
        a = math.radians(th-S['firingOffset'][i]); y, z = r*math.sin(a), r*math.cos(a); x = S['cylX'][i]
        P = D[f'piston_{i+1}']; R = D[f'rod_{i+1}']; h = z+math.sqrt(L*L-y*y)
        P.location = (x, 0, h); R.location = (x, y, z); R.rotation_mode = 'XYZ'; R.rotation_euler = (math.asin(y/L), 0, 0)
        for nm, c in (('in', S['intakeCentre']), ('ex', S['exhaustCentre'])):
            l = lift(th-S['firingOffset'][i], c)
            for k in (0, 1):
                for kind in ('valve', 'bucket', 'spring'):
                    o = D[f'{kind}_{nm}_{i+1}_{k}']; 
                    if f and i == 0 and k == 0: o.hide_render = True
                    if 'b' not in o: o['b'] = list(o.location)
                    ax = o.matrix_basis.to_3x3() @ Vector((0, 0, 1)); ax.normalize(); b = Vector(o['b'])
                    if kind == 'spring': o.scale = (1, 1, (33-l)/33)
                    else: o.location = b-ax*l

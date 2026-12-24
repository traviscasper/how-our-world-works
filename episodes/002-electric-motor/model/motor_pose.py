"""Pose for Blender stills: same rules as kit/motor-view.js."""
import math
def pose(D, th, mode):
    hide = lambda n, h: setattr(D[n], 'hide_render', h)
    for n in D:
        for m in ('full', 'front', 'side'):
            if n.endswith('_'+m) and n not in ('rotor_front', 'bearing_front', 'coils_side', 'core_side', 'yoke_full'): hide(n, m != mode)
    f, s = mode == 'front', mode == 'side'
    for n in ('rotor_front', 'bearing_front', 'dressing'): hide(n, f or (n == 'dressing' and s))
    hide('battery', True); hide('core_side', not s); hide('coils_side', not s); hide('yoke_full', s)
    if f: hide('gearcase_full', False)
    for j in range(12): hide(f'tooth_{j}', s); hide(f'coil_{j}', s)
    for n, k in (('rotor', -1), ('rotor_front', -1), ('magnets_n', -1), ('magnets_s', -1), ('gear_mid', 1/3), ('gear_out', -1/9)): D[n].rotation_mode = 'XYZ'; D[n].rotation_euler = (math.radians(th*k), 0, 0)

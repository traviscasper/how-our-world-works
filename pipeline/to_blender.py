"""python3 to_blender.py <episode> [model] : rebuild the Short as a Blender scene from the baked poses.
Writes assets/blender/<name>.blend (model, animated parts, animated camera, studio lights) and assets/models/animated/<name>.glb."""
import sys, os, json, math, bpy, numpy as np
from mathutils import Quaternion, Vector
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); ep = sys.argv[1]; E = f'{R}/episodes/{ep}'; M = json.load(open(E+'/episode.json'))['models']; model = sys.argv[2] if len(sys.argv) > 2 else M[next(k for k in M if k != 'car')]; name = ep[4:]
B = json.load(open(f'{R}/build/{ep}/short_bake.json')); D = B['data']; st = B['step']; F = [1+i*st for i in range(len(D))]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{R}/assets/models/{model}'); sc = bpy.context.scene; O = {o.name: o for o in bpy.data.objects}; O['root'].scale = (.01,)*3
if any(k.startswith('car:') for k in B['data'][0]['o']):   # the car is a second model; its parts are placed in world space
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{R}/assets/models/{M['car']}")
    for o in [o for o in bpy.data.objects if o not in old]:
        k = 'car:'+o.name.split('.')[0]
        if k in B['data'][0]['o']: o.parent = None; o.name = k.replace(':', '_'); O[k] = o
        else: o['drop'] = 1
    for o in [o for o in bpy.data.objects if o.get('drop')]: bpy.data.objects.remove(o)
if 'belt' in B['data'][0]['o'] and 'belt' not in O:   # timing belt: a toothless band along the solved belt path
    P = json.load(open(E+'/model/belt.json'))['belt']; X = json.load(open(E+'/engine.json')); X = X.get('beltX') or next(v['beltX'] for v in X.values() if isinstance(v, dict) and 'beltX' in v); n = len(P); vs, fs = [], []
    for i, q in enumerate(P):
        a, b = P[i-1], P[(i+1) % n]; d = Vector((b[0]-a[0], b[1]-a[1])).normalized(); nn = (-d.y, d.x)
        for x, w in ((-10, -1.5), (10, -1.5), (10, 1.5), (-10, 1.5)): vs.append((X+x, q[0]+nn[0]*w, q[1]+nn[1]*w))
    for i in range(n):
        for k in range(4): j = (i+1) % n; fs.append((i*4+k, i*4+(k+1) % 4, j*4+(k+1) % 4, j*4+k))
    me = bpy.data.meshes.new('belt'); me.from_pydata(vs, [], fs); mt = next((m for m in bpy.data.materials if m.name.startswith('rubber')), None); mt and me.materials.append(mt); O['belt'] = bpy.data.objects.new('belt', me); sc.collection.objects.link(O['belt']); O['belt'].parent = O['root']
def keys(o, path, arr, interp='LINEAR'):
    arr = np.asarray(arr, float).reshape(len(F), -1)
    if np.ptp(arr, axis=0).max() < 1e-5:
        v = arr[0].tolist(); setattr(o, path, v if len(v) > 1 else (bool(v[0]) if path.startswith('hide') else v[0])); return 0
    ad = o.animation_data or o.animation_data_create()
    if not ad.action: ad.action = bpy.data.actions.new(o.name)
    for i in range(arr.shape[1]):
        fc = ad.action.fcurve_ensure_for_datablock(o, path, index=i if arr.shape[1] > 1 else 0); fc.keyframe_points.add(len(F)); co = np.empty(2*len(F)); co[::2] = F; co[1::2] = arr[:, i]; fc.keyframe_points.foreach_set('co', co)
        for k in fc.keyframe_points: k.interpolation = interp
        fc.update()
    return 1
moving = 0
for n in D[0]['o']:
    if n not in O: continue
    a = np.array([d['o'][n] for d in D]); o = O[n]; o.rotation_mode = 'QUATERNION'; q = a[:, [6, 3, 5, 4]].copy(); q[:, 2] *= -1
    for i in range(1, len(q)):
        if (q[i]*q[i-1]).sum() < 0: q[i] *= -1
    moving += max(keys(o, 'location', a[:, [0, 2, 1]]*[1, -1, 1]), keys(o, 'rotation_quaternion', q), 0 if n == 'root' else keys(o, 'scale', a[:, [7, 9, 8]]))
    h = 1-a[:, 10:11]; keys(o, 'hide_render', h, 'CONSTANT'); keys(o, 'hide_viewport', h, 'CONSTANT')
cd = bpy.data.cameras.new('Short camera'); cam = bpy.data.objects.new('Short camera', cd); sc.collection.objects.link(cam); sc.camera = cam; cam.rotation_mode = 'QUATERNION'; c = np.array([d['cam'] for d in D]); up = Quaternion((1, 0, 0), math.pi/2); Q = []
for r in c:
    q = up @ Quaternion((r[6], r[3], r[4], r[5])); Q.append(q if not Q or q.dot(Q[-1]) >= 0 else -q)
keys(cam, 'location', c[:, [0, 2, 1]]*[1, -1, 1]); keys(cam, 'rotation_quaternion', [list(q) for q in Q]); cd.sensor_fit = 'VERTICAL'; keys(cd, 'lens', (cd.sensor_height/2/np.tan(np.radians(c[:, 7:8])/2)))
def area(p, size, e, col=(1, 1, 1)):
    l = bpy.data.lights.new('Softbox', 'AREA'); l.energy = e; l.size = size; l.color = col; o = bpy.data.objects.new('Softbox', l); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector((0, 0, 1))-Vector(p)).to_track_quat('-Z', 'Y').to_euler()
area((8, 3, 11), 6, 1500, (1, .96, .9)); area((3, 11, 5), 5, 900); area((8, -9, 4), 4, 700, (.85, .93, 1))
w = bpy.data.worlds.new('Studio'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background'); bg.inputs[0].default_value = (.42, .47, .46, 1); bg.inputs[1].default_value = .7
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = B['frames']; sc.render.engine = 'CYCLES'; sc.cycles.samples = 64; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'
def particles():
    """Flow dots: one point per dot per baked frame; a geometry-nodes modifier shows only the current frame's points, gliding between bakes."""
    rows = [d.get('p') or [] for d in D]; nx = [{r[0]: r for r in q} for q in rows[1:]]+[{}]; co, fr, si, cl, ve = [], [], [], [], []
    for i, q in enumerate(rows):
        for r in q:
            p = Vector((r[1], -r[3], r[2])); n = nx[i].get(r[0]); w = Vector((n[1], -n[3], n[2]))-p if n else Vector((0,)*3); co += list(p); fr.append(i); si.append(r[4]); cl += [*r[5:8], 1]; ve += list(w) if w.length < .6 else [0, 0, 0]
    if not fr: return 0
    me = bpy.data.meshes.new('Flow dots'); me.vertices.add(len(fr)); me.vertices.foreach_set('co', co)
    for n, ty, v, k in (('bake', 'INT', fr, 'value'), ('size', 'FLOAT', si, 'value'), ('col', 'FLOAT_COLOR', cl, 'color'), ('vel', 'FLOAT_VECTOR', ve, 'vector')): me.attributes.new(n, ty, 'POINT').data.foreach_set(k, v)
    o = bpy.data.objects.new('Flow dots', me); sc.collection.objects.link(o); mt = bpy.data.materials.new('flow_dots'); mt.use_nodes = True; T = mt.node_tree; at = T.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'col'; bs = next(n for n in T.nodes if n.type == 'BSDF_PRINCIPLED'); T.links.new(at.outputs['Color'], bs.inputs['Base Color']); T.links.new(at.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = .5
    g = bpy.data.node_groups.new('Flow dots', 'GeometryNodeTree'); g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); N = lambda t, **k: (lambda n: ([setattr(n, a, b) for a, b in k.items()], n)[1])(g.nodes.new(t)); Lk = g.links.new
    def attr(n, ty): a = N('GeometryNodeInputNamedAttribute', data_type=ty); a.inputs['Name'].default_value = n; return next(s for s in a.outputs if s.enabled and s.name == 'Attribute')
    def mth(op, a, b=0): m = N('ShaderNodeMath', operation=op); [Lk(x, m.inputs[i]) if hasattr(x, 'node') else setattr(m.inputs[i], 'default_value', x) for i, x in enumerate((a, b))]; return m.outputs[0]
    u = mth('DIVIDE', mth('SUBTRACT', N('GeometryNodeInputSceneTime').outputs['Frame'], 1), st); near = mth('LESS_THAN', mth('ABSOLUTE', mth('SUBTRACT', attr('bake', 'INT'), mth('FLOOR', u))), .5)
    sp = N('GeometryNodeSeparateGeometry', domain='POINT'); mv = N('GeometryNodeSetPosition'); vm = N('ShaderNodeVectorMath', operation='SCALE'); Lk(attr('vel', 'FLOAT_VECTOR'), vm.inputs[0]); Lk(mth('FRACT', u), vm.inputs['Scale']); ico = N('GeometryNodeMeshIcoSphere'); ico.inputs['Radius'].default_value = 1; ico.inputs['Subdivisions'].default_value = 2; ins = N('GeometryNodeInstanceOnPoints'); re = N('GeometryNodeRealizeInstances'); sm = N('GeometryNodeSetMaterial'); sm.inputs['Material'].default_value = mt
    Lk(N('NodeGroupInput').outputs[0], sp.inputs['Geometry']); Lk(near, sp.inputs['Selection']); Lk(sp.outputs[0], mv.inputs['Geometry']); Lk(vm.outputs[0], mv.inputs['Offset']); Lk(mv.outputs[0], ins.inputs['Points']); Lk(ico.outputs['Mesh'], ins.inputs['Instance']); Lk(attr('size', 'FLOAT'), ins.inputs['Scale']); Lk(ins.outputs[0], re.inputs[0]); Lk(re.outputs[0], sm.inputs['Geometry']); Lk(sm.outputs[0], N('NodeGroupOutput').inputs[0]); o.modifiers.new('Flow dots', 'NODES').node_group = g; return len(fr)
dots = particles()
def surfaces():
    """See-through and glowing parts: give each its own material, keyed where the video changes it."""
    n = 0
    for part, ms in (D[0].get('m') or {}).items():
        for sl in (O[part].material_slots if part in O else []):
            k = next((k for k in ms if sl.material and sl.material.name.split('.')[0] == k), None)
            if not k: continue
            v = np.array([(d['m'].get(part) or {}).get(k) or ms[k] for d in D], float); mt = sl.material.copy(); mt.name = f'{part}_{k}'; sl.link = 'OBJECT'; sl.material = mt; b = next(q for q in mt.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Emission Strength'].default_value = 1; n += 1
            for l in list(mt.node_tree.links):
                if l.to_node == b and l.to_socket.name in ('Base Color', 'Alpha', 'Emission Color'): mt.node_tree.links.remove(l)
            for sk, cols in (('Base Color', v[:, :3]), ('Alpha', v[:, 3:4]), ('Emission Color', v[:, 4:7])):
                w = np.hstack([cols, np.ones((len(cols), 1))]) if cols.shape[1] == 3 else cols; i = b.inputs[sk]; i.default_value = w[0].tolist() if w.shape[1] == 4 else float(w[0, 0])
                if np.ptp(w, axis=0).max() < .004: continue
                ad = mt.node_tree.animation_data_create() if not mt.node_tree.animation_data else mt.node_tree.animation_data
                if not ad.action: ad.action = bpy.data.actions.new(mt.name)
                for c in range(w.shape[1]):
                    keep = [0]+[j for j in range(1, len(w)) if abs(w[j, c]-w[j-1, c]) > 1e-4 or (j+1 < len(w) and abs(w[j+1, c]-w[j, c]) > 1e-4)]; fc = ad.action.fcurve_ensure_for_datablock(mt.node_tree, i.path_from_id('default_value'), index=c if w.shape[1] == 4 else 0)
                    for j in keep: fc.keyframe_points.insert(F[j], w[j, c], options={'FAST'}).interpolation = 'LINEAR'
                    fc.update()
    return n
surf = surfaces()
bv = np.array([d.get('bg', [0, 0, 0]) for d in D])
if np.ptp(bv, axis=0).max() > .01 or abs(bv[0]-[.423, .474, .462]).max() > .03:   # sky that turns to space: the camera sees the changing color, the lighting stays the same
    T = w.node_tree; b2 = T.nodes.new('ShaderNodeBackground'); mx = T.nodes.new('ShaderNodeMixShader'); lp = T.nodes.new('ShaderNodeLightPath'); T.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); T.links.new(bg.outputs[0], mx.inputs[1]); T.links.new(b2.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], next(n for n in T.nodes if n.type == 'OUTPUT_WORLD').inputs[0])
    for f, c in zip(F, bv): b2.inputs[0].default_value = (*c, 1); b2.inputs[0].keyframe_insert('default_value', frame=f)
for k, v in B['cues'].items():
    if isinstance(v, dict): sc.timeline_markers.new(k.replace('s_', ''), frame=1+round(v['at']*30))
os.makedirs(f'{R}/assets/blender', exist_ok=True); os.makedirs(f'{R}/assets/models/animated', exist_ok=True); sc.frame_set(1); out = f'{R}/assets/blender/{name}.blend'; bpy.ops.wm.save_as_mainfile(filepath=out, compress=True)
for o in O.values():  # animated GLB: hidden parts cannot be keyed in glTF, so everything stays visible
    o.hide_viewport = False
    if o.animation_data and o.animation_data.action:
        pass
if dots: bpy.data.objects.remove(bpy.data.objects['Flow dots'])
bpy.ops.export_scene.gltf(filepath=f'{R}/assets/models/animated/{name}.glb', export_format='GLB', export_yup=True, export_texcoords=False, export_animations=True, export_animation_mode='SCENE', export_anim_scene_split_object=False, export_force_sampling=False, export_cameras=True)
print(f"{name}: {os.path.getsize(out)//1024} KB blend, {os.path.getsize(f'{R}/assets/models/animated/{name}.glb')//1024} KB glb, {moving} moving parts, {dots} dot samples, {surf} own surfaces, {len(sc.timeline_markers)} markers")

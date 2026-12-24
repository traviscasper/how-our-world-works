"""Photoreal Cycles still of any episode model.
python3 still.py out.png --mode front --theta 400 --cam x,y,z --target x,y,z --lens 60 --size 1920x1080 --samples 64"""
import sys, os, argparse, math
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
a = argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('--mode', default='full'); a.add_argument('--theta', type=float, default=400)
a.add_argument('--cam', default='900,700,500'); a.add_argument('--target', default='0,0,120'); a.add_argument('--lens', type=float, default=60); a.add_argument('--size', default='960x540'); a.add_argument('--samples', type=int, default=24)
a.add_argument('--bg', default='.60,.63,.62'); a.add_argument('--episode', default='001-four-stroke-engine'); a.add_argument('--model', default='four-stroke-engine'); a.add_argument('--glow', type=float, default=0); a.add_argument('--nofloor', action='store_true'); a.add_argument('--hide', default=''); a.add_argument('--shift', type=float, default=0)
A = a.parse_args(); sys.path.insert(0, os.path.join(R0, 'episodes', A.episode, 'model'))
import bpy; from mathutils import Vector
import glob, importlib
pose = importlib.import_module(os.path.basename(glob.glob(os.path.join(R0, 'episodes', A.episode, 'model', '*_pose.py'))[0])[:-3]).pose
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(R0, 'assets/models', A.model+'.glb'))
D = {o.name: o for o in bpy.data.objects}; bpy.data.objects['root'].scale = (.01,)*3   # work in decimetres
pose(D, A.theta, A.mode); [setattr(D[n], 'hide_render', True) for n in A.hide.split(',') if n]; sc = bpy.context.scene; v = lambda s: Vector([float(k)*.01 for k in s.split(',')])
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.location = v(A.cam); cam.data.lens = A.lens; cam.data.shift_x = A.shift
cam.rotation_euler = (v(A.target)-cam.location).to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = [float(k) for k in A.bg.split(',')]; w.node_tree.nodes['Background'].inputs[0].default_value = (*bg, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .55
def area(p, t, size, e, c=(1, 1, 1)):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.size = size; l.color = c; o = bpy.data.objects.new('a', l); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(t)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
area((8, 3, 9), (0, 0, 1), 6, 1100, (1, .96, .9)); area((3, 10, 4), (0, 0, 1), 5, 600); area((7, -8, 3), (0, 0, 1), 3, 500, (.85, .93, 1))
if A.glow:
    l = bpy.data.lights.new('g', 'POINT'); l.energy = A.glow; l.color = (1, .42, .1); l.shadow_soft_size = .15; o = bpy.data.objects.new('g', l); sc.collection.objects.link(o); o.location = (1.3, 0, 2.05)
if A.glow:  # burning charge: a glowing half-disc behind the cut plane
    from engine_pose import S as SP, r as r_, L as L_; h = r_*math.cos(math.radians(A.theta))+math.sqrt(L_**2-(r_*math.sin(math.radians(A.theta)))**2)+SP['compHeight']; R_ = SP['bore']/2-1; top = r_+L_+SP['compHeight']+SP['gasket']
    pts = [(R_*math.sin(math.radians(a)), -R_*math.cos(math.radians(a))) for a in range(0, 181, 6)]; V = [((SP['cylX'][0]-abs(b)*.01-.4-k[0])*.01, k[1]*.01, z*.01) for z in (h+.4, None) for k in pts for b in (0,) for z in [z if z is not None else top+(SP['bore']/2-abs(k[1]))*math.tan(math.radians(SP['valveAngle']))-.6]]; n = len(pts)
    gm = bpy.data.meshes.new('gas'); gm.from_pydata(V, [], [(i, i+1, n+i+1, n+i) for i in range(n-1)]+[tuple(range(n)), tuple(range(2*n-1, n-1, -1)), (0, n, 2*n-1, n-1)]); go = bpy.data.objects.new('gas', gm); sc.collection.objects.link(go); m = bpy.data.materials.new('gas'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .20, .01, 1); em.inputs[1].default_value = 1.5; ou = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], ou.inputs[0]); gm.materials.append(m)
me = bpy.data.meshes.new('f'); me.from_pydata([(-90, -90, -1.52), (90, -90, -1.52), (90, 90, -1.52), (-90, 90, -1.52)], [], [(0, 1, 2, 3)]); fl = bpy.data.objects.new('f', me); sc.collection.objects.link(fl); m = bpy.data.materials.new('fl'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*bg, 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .6; me.materials.append(m)
fl.hide_render = A.nofloor; sc.render.film_transparent = A.nofloor
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = A.samples; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.view_settings.view_transform = 'Khronos PBR Neutral'
sc.render.resolution_x, sc.render.resolution_y = map(int, A.size.split('x')); sc.render.filepath = os.path.abspath(A.out); bpy.ops.render.render(write_still=True)

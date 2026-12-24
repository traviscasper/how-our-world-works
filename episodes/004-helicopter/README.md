# How a helicopter flies

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/helicopter-short-9x16.mp4` | Finished video |
| `../../assets/models/helicopter.glb` | 3D model, one node per part |
| `../../assets/models/animated/helicopter.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/helicopter.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A helicopter can hang perfectly still in the air, because its wings are the part that moves. Each blade is a wing. Raise this plate, and every blade tilts to a steeper angle. More lift, so it climbs. Tilt the plate instead, and each blade changes its angle as it goes around. The rotor dips at the front, and pulls the helicopter forward. But turning the rotor one way pushes the body the other way. This small rotor pushes back. Without it, the whole machine would spin.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 004-helicopter` and `pipeline/short.sh 004-helicopter`.

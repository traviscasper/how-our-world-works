# Why bridges need room to stretch

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/bridge-joint-short-9x16.mp4` | Finished video |
| `../../assets/models/bridge-joint.glb` | 3D model, one node per part |
| `../../assets/models/animated/bridge-joint.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/bridge-joint.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This bridge is longer in summer than it is in winter. Steel swells a tiny bit as it warms. But bridges are long. A thousand feet of steel can grow almost eight inches, between a freezing day and a hot one. Lock both ends in place, and it has nowhere to go. It would bend, or break its own supports. So one end is held, and the other end rests on a bearing that can slide. And in the road, steel fingers fit between each other. The gap opens and closes, and your tires roll right over it.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 035-bridge-joint` and `pipeline/short.sh 035-bridge-joint`.

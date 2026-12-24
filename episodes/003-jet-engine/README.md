# How a jet engine works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/jet-engine-short-9x16.mp4` | Finished video |
| `../../assets/models/jet-engine.glb` | 3D model, one node per part |
| `../../assets/models/animated/jet-engine.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/jet-engine.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Most of the air going into a jet engine never touches the fire. This giant fan pushes it around the outside, and that makes most of the thrust. The rest is squeezed by rows of spinning blades, until it is packed tight and hot. Fuel burns in it without stopping. The gas expands, and rushes for the exit. On the way out it spins a turbine, joined by a shaft to the fan at the front. So the fire drives the fan, and the fan moves the plane.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 003-jet-engine` and `pipeline/short.sh 003-jet-engine`.

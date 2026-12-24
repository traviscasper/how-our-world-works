# How a submarine dives and surfaces

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/submarine-short-9x16.mp4` | Finished video |
| `../../assets/models/submarine.glb` | 3D model, one node per part |
| `../../assets/models/animated/submarine.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/submarine.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A submarine dives by letting the sea in. On the surface, big tanks full of air keep it light enough to float. Open the vents on top, and the air rushes out. Water pours in from below, and the boat gets heavy enough to sink. Small trim tanks fine tune its weight, until it matches the water it pushes aside. Now it can hang there. To come up, it shuts the vents and blows in compressed air. The water is forced out, and up it goes.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 005-submarine` and `pipeline/short.sh 005-submarine`.

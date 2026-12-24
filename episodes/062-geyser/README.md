# How a geyser is just plumbing

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/geyser-short-9x16.mp4` | Finished video |
| `../../assets/models/geyser.glb` | 3D model, one node per part |
| `../../assets/models/animated/geyser.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/geyser.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A geyser is just a plumbing problem. Water seeps deep underground and meets hot rock. Down there, it gets far hotter than boiling, but it does not boil. The weight of all the water above squeezes it. And squeezed water needs more heat to boil. Then steam bubbles jam in a narrow spot, and push a little water out of the top. Now there is less weight pressing down. The deep water is suddenly too hot to stay liquid. It flashes to steam, and throws everything above it into the sky. The pipe empties, goes quiet, and starts to refill.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 062-geyser` and `pipeline/short.sh 062-geyser`.

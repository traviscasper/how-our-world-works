# How a black box survives the crash

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/black-box-short-9x16.mp4` | Finished video |
| `../../assets/models/black-box.glb` | 3D model, one node per part |
| `../../assets/models/animated/black-box.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/black-box.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A black box is not black. It is bright orange, so searchers can find it. It rides near the tail, the part of a plane most likely to hold together. What matters is a few memory chips, sealed inside a shell of steel or titanium. That shell has to take a hit of thirty four hundred times the force of gravity. Thick insulation slows the heat. It is tested in fire, at two thousand degrees, for up to an hour. And if it sinks, water switches on a beacon. It can call out for ninety days.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 044-black-box` and `pipeline/short.sh 044-black-box`.

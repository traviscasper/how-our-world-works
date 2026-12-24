# How a rocket reaches orbit

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/rocket-to-orbit-short-9x16.mp4` | Finished video |
| `../../assets/models/rocket-to-orbit.glb` | 3D model, one node per part |
| `../../assets/models/animated/rocket-to-orbit.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/rocket-to-orbit.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Going up is the easy part of reaching space. A rocket is mostly fuel. It throws hot gas down, and the gas pushes it up. Once the first tanks are empty, they are dead weight, so it drops them. Then it does the hard part. It turns, and races sideways, to about seventeen and a half thousand miles an hour. Too slow, and it falls back to the ground. But at that speed, the Earth curves away as fast as the ship falls. So it keeps falling, and never lands. That is an orbit.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 016-rocket-to-orbit` and `pipeline/short.sh 016-rocket-to-orbit`.

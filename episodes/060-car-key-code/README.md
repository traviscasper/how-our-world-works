# How a car key talks to only one car

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/car-key-code-short-9x16.mp4` | Finished video |
| `../../assets/models/car-key-code.glb` | 3D model, one node per part |
| `../../assets/models/animated/car-key-code.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/car-key-code.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Press this button in a full parking lot, and only one car answers. The key sends a long code by radio. Every car nearby can hear it. Only yours expects it. But what if a thief records the code, and plays it back? The car says no. The code changes with every press. The key and the car share a secret recipe, and they count together. Press it by accident in your pocket, and the car just skips ahead to catch up. Starting the engine takes one more check. A tiny chip in the key has to give the right answer.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 060-car-key-code` and `pipeline/short.sh 060-car-key-code`.

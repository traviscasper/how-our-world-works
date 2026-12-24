# How fish climb past a dam

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/fish-ladder-short-9x16.mp4` | Finished video |
| `../../assets/models/fish-ladder.glb` | 3D model, one node per part |
| `../../assets/models/animated/fish-ladder.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/fish-ladder.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

No salmon can jump a dam this tall. So people built it a staircase. Each step is a pool, a little higher than the last one. Water spills down from one to the next. The fish leaps up one step, rests, and goes again. But first, it has to find the door. Salmon swim against the current, so a strong stream at the bottom calls them in. Too weak, and they miss it. Too strong, and they wear out. Get it right, and a wall becomes a set of small jumps.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 065-fish-ladder` and `pipeline/short.sh 065-fish-ladder`.

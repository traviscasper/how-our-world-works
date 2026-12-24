# How an elevator to space could work

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/space-elevator-short-9x16.mp4` | Finished video |
| `../../assets/models/space-elevator.glb` | 3D model, one node per part |
| `../../assets/models/animated/space-elevator.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/space-elevator.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

What if you could take an elevator to space? About twenty two thousand miles up, a satellite circles once a day. So it stays above one spot. From there, lower a cable to the ground. And run another one outward, with a weight on the end. Gravity pulls the bottom down. The spinning Earth flings the top away. So the cable stays tight. Electric cars could climb it. The ride would take about a week. There is one big problem. Nobody can make a long cable strong enough. Not yet.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 070-space-elevator` and `pipeline/short.sh 070-space-elevator`.

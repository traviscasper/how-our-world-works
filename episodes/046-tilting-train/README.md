# How a train leans into a curve

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/tilting-train-short-9x16.mp4` | Finished video |
| `../../assets/models/tilting-train.glb` | 3D model, one node per part |
| `../../assets/models/animated/tilting-train.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/tilting-train.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Take a curve fast enough, and your coffee slides right off the table. Nothing is shoving the cup. It is trying to go straight, while the train turns underneath it. So this train leans into the curve, like a bicycle. Now gravity pulls back the other way, and the cup stays put. Sensors feel the curve begin, and pistons tilt the body by up to about eight degrees. The wheels stay flat on the rails. The lean is not there to stop a crash. It lets the train go faster without throwing you sideways.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 046-tilting-train` and `pipeline/short.sh 046-tilting-train`.

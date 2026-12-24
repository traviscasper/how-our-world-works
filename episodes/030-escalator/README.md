# Where an escalator’s steps go

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/escalator-short-9x16.mp4` | Finished video |
| `../../assets/models/escalator.glb` | 3D model, one node per part |
| `../../assets/models/animated/escalator.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/escalator.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Where do escalator steps go when they disappear? Follow this yellow one. Under the floor, a motor turns a big toothed wheel, and the wheel pulls a chain of steps. Every step rolls on two sets of wheels, on two separate tracks. The gap between those tracks keeps your step level. Near the top, the tracks level out, so the stairs melt into a flat floor. Then the step rolls around the wheel and heads back down, upside down, right under your feet.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 030-escalator` and `pipeline/short.sh 030-escalator`.

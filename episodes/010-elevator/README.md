# How an elevator works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/elevator-short-9x16.mp4` | Finished video |
| `../../assets/models/elevator.glb` | 3D model, one node per part |
| `../../assets/models/animated/elevator.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/elevator.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

What happens if an elevator rope snaps? Usually, almost nothing. There are several ropes, and each one is strong enough to hold the car by itself. A counterweight balances the car, so the motor only has to lift the difference. But suppose every rope failed. The car speeds up, and this spinning governor notices. It grabs its own cable, and pulls steel wedges up against the rails. The car's weight drives them tighter. And the car stops.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 010-elevator` and `pipeline/short.sh 010-elevator`.

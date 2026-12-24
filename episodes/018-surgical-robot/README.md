# How a robotic surgical system works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/surgical-robot-short-9x16.mp4` | Finished video |
| `../../assets/models/surgical-robot.glb` | 3D model, one node per part |
| `../../assets/models/animated/surgical-robot.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/surgical-robot.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This robot is in the operating room, but it never makes a move on its own. A surgeon sits at a console, watches in three dimensions, and moves two hand controls. The tools copy those moves, only smaller. A big sweep of the hand becomes a tiny one, and the natural shake is filtered out. Each arm swings around one fixed point, right where it passes through the skin, so the opening can stay small. And at the tip, a little wrist bends and turns, in a space too tight for a hand.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 018-surgical-robot` and `pipeline/short.sh 018-surgical-robot`.

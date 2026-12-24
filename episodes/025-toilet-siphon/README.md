# How a toilet empties itself with no motor

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/toilet-siphon-short-9x16.mp4` | Finished video |
| `../../assets/models/toilet-siphon.glb` | 3D model, one node per part |
| `../../assets/models/animated/toilet-siphon.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/toilet-siphon.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A toilet has no motor and no pump. So what pulls everything away? Push the handle, and a rubber flap lifts. All the water in the tank drops into the bowl at once. That rush climbs over a hidden bend in the pipe. Once the bend is full, water falling down the far side pulls the rest along behind it. When the bowl runs low, air slips in. Gurgle. And the pull stops. Meanwhile, a float sank with the water and opened a valve. The tank fills, the float rises, and shuts the valve again.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 025-toilet-siphon` and `pipeline/short.sh 025-toilet-siphon`.

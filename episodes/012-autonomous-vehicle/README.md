# How an autonomous vehicle navigates

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/autonomous-vehicle-short-9x16.mp4` | Finished video |
| `../../assets/models/autonomous-vehicle.glb` | 3D model, one node per part |
| `../../assets/models/animated/autonomous-vehicle.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/autonomous-vehicle.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A self driving car does not see a street. It measures one. A spinning laser fires pulses all around, and times each echo. That builds a cloud of dots in three dimensions. Radar adds speed, and works in rain. Cameras read colors, signs and signals. Software turns the dots into things: a van, a person. Then it guesses where each one is about to go. It draws many possible paths, throws out the risky ones, and picks one. Then it does it all again, many times a second.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 012-autonomous-vehicle` and `pipeline/short.sh 012-autonomous-vehicle`.

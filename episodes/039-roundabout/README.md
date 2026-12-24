# How a roundabout beats a red light

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/roundabout-short-9x16.mp4` | Finished video |
| `../../assets/models/roundabout.glb` | 3D model, one node per part |
| `../../assets/models/animated/roundabout.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/roundabout.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This intersection has thirty two places where two cars can meet. This one has eight. At a normal crossing, paths cut straight across each other, and one mistake can happen at full speed. A roundabout bends every path into one circle. Everyone goes around the same way. The rule is simple. Let the cars already in the circle go first. Nobody sits at an empty red light. You slow down, find a gap, and slip in. Crashes still happen, but slower, and at an angle. Deadly ones drop by about ninety percent.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 039-roundabout` and `pipeline/short.sh 039-roundabout`.

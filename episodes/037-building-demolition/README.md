# How a building falls into its own footprint

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/building-demolition-short-9x16.mp4` | Finished video |
| `../../assets/models/building-demolition.glb` | 3D model, one node per part |
| `../../assets/models/animated/building-demolition.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/building-demolition.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This tower will fall straight down, and gravity will do almost all of the work. First, crews strip the building down to its skeleton. A building stands on its columns. Break the right few, and the floors above have nothing under them. So the columns go in order, a fraction of a second apart. The middle goes first. The falling middle pulls the outer walls inward, away from the neighbors. A few seconds of falling can take months of planning.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 037-building-demolition` and `pipeline/short.sh 037-building-demolition`.

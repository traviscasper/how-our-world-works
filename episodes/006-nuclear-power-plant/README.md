# How a nuclear power plant works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/nuclear-power-plant-short-9x16.mp4` | Finished video |
| `../../assets/models/nuclear-power-plant.glb` | 3D model, one node per part |
| `../../assets/models/animated/nuclear-power-plant.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/nuclear-power-plant.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A nuclear plant is a very complicated way to boil water. In the core, uranium atoms split. Each one throws out tiny neutrons that split more atoms, and it all makes heat. Control rods soak up neutrons. Push them in, and the reaction slows down. The hot water from the core stays sealed in its own loop. It heats a second loop, and that water boils. The steam spins a turbine, which turns a generator. A third loop carries the leftover heat away. The cloud from the tower is only water.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 006-nuclear-power-plant` and `pipeline/short.sh 006-nuclear-power-plant`.

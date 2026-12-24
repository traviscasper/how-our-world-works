# How an AI data center works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/ai-data-center-short-9x16.mp4` | Finished video |
| `../../assets/models/ai-data-center.glb` | 3D model, one node per part |
| `../../assets/models/animated/ai-data-center.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/ai-data-center.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Ask an AI a question, and somewhere a building warms up. Electricity comes in from the grid, is stepped down, and is fed to rows of racks. One packed rack can use a hundred kilowatts. Inside, chips work side by side on billions of small sums. Almost all that power ends up as heat. So cool liquid runs through metal plates pressed onto the chips, and carries the heat away. Outside, big fans pass that heat to the air. Then the liquid goes around again.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 014-ai-data-center` and `pipeline/short.sh 014-ai-data-center`.

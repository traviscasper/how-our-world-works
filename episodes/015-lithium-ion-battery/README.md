# How a lithium-ion battery works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/lithium-ion-battery-short-9x16.mp4` | Finished video |
| `../../assets/models/lithium-ion-battery.glb` | 3D model, one node per part |
| `../../assets/models/animated/lithium-ion-battery.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/lithium-ion-battery.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Inside this battery is one long sandwich, rolled up tight. Two metal foils carry two coatings. A thin plastic sheet keeps them apart. Charging pushes lithium through that sheet, and parks it between layers of graphite. Switch something on, and the lithium drifts back. But electrons cannot cross. They have to go the long way round, through your phone. That detour is the electricity.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 015-lithium-ion-battery` and `pipeline/short.sh 015-lithium-ion-battery`.

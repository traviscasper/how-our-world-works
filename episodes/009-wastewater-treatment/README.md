# How a wastewater treatment plant works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/wastewater-treatment-short-9x16.mp4` | Finished video |
| `../../assets/models/wastewater-treatment.glb` | 3D model, one node per part |
| `../../assets/models/animated/wastewater-treatment.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/wastewater-treatment.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Everything you flush ends up feeding something alive. First, metal bars catch the rags and trash. In a quiet tank the heavy solids sink, and a slow scraper gathers them up. Then comes the clever part. Air bubbles keep billions of bacteria alive, and they eat the waste still dissolved in the water. Well fed, the bacteria clump together and sink. Many are sent back to eat again. The clean water is disinfected, and goes back to the river.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 009-wastewater-treatment` and `pipeline/short.sh 009-wastewater-treatment`.

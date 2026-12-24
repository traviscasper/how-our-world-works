# How an airbag decides in a blink

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/airbag-short-9x16.mp4` | Finished video |
| `../../assets/models/airbag.glb` | 3D model, one node per part |
| `../../assets/models/animated/airbag.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/airbag.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This is a car crash, slowed down hundreds of times. A tiny chip feels the car slow down. In a few thousandths of a second, it has to decide. Pothole, or crash? It is a crash. A spark sets off a chemical, and it turns into a burst of gas. The bag fills in about thirty thousandths of a second. You could not even blink that fast. Then it does something surprising. It lets the gas back out, through small holes, so your head sinks in softly. It works best together with your seat belt, which holds you in the right place.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 047-airbag` and `pipeline/short.sh 047-airbag`.

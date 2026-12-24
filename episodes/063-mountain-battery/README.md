# How a mountain can store electricity

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/mountain-battery-short-9x16.mp4` | Finished video |
| `../../assets/models/mountain-battery.glb` | 3D model, one node per part |
| `../../assets/models/animated/mountain-battery.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/mountain-battery.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This mountain is a battery. When there is extra power, pumps push water from a low lake, up to a high one. Then it just waits. Lifted water is stored energy. When people need power, the gates open. The water rushes down, and spins the same machine the other way. You get back about eighty percent. The rest is lost along the way, mostly as friction and heat. The idea is more than a century old. And in the United States, it still holds most of the energy stored for the grid.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 063-mountain-battery` and `pipeline/short.sh 063-mountain-battery`.

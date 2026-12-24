# How to build a house on the Moon out of dust

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/moon-house-short-9x16.mp4` | Finished video |
| `../../assets/models/moon-house.glb` | 3D model, one node per part |
| `../../assets/models/animated/moon-house.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/moon-house.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

On the Moon, the best building material may be the dust under your feet. There is no air, no shield from radiation, and tiny rocks keep falling from space. So one plan starts with a balloon. A tough, airtight shelter, brought from Earth and blown up. Then robots scoop up moon dust, and print it over the top, one layer at a time. A thick shell could block much of the danger. And nobody has to ship it from Earth. This is still a plan. So far, test blocks have only been printed on Earth, with fake moon dust.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 069-moon-house` and `pipeline/short.sh 069-moon-house`.

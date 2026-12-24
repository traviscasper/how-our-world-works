# How a city’s water treatment system works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/water-treatment-short-9x16.mp4` | Finished video |
| `../../assets/models/water-treatment.glb` | 3D model, one node per part |
| `../../assets/models/animated/water-treatment.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/water-treatment.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Your tap water may have started out looking like this. First, a chemical makes the dirt stick together, and slow paddles stir it into clumps. In a still tank the heavy clumps sink, and clearer water flows off the top. Then it trickles down through sand and gravel, which catch most of what is left. A small dose of disinfectant kills the germs you cannot see. And a pump lifts it up a tower, so that gravity can push it to your tap.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 008-water-treatment` and `pipeline/short.sh 008-water-treatment`.

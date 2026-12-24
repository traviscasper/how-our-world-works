# How to pull drinking water out of desert air

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/desert-water-short-9x16.mp4` | Finished video |
| `../../assets/models/desert-water.glb` | 3D model, one node per part |
| `../../assets/models/animated/desert-water.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/desert-water.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Even desert air has water in it. You just cannot see it. This powder is mostly empty space. Every grain is full of tiny cages that catch water. At night, the air turns cooler and a little damper. Water drifts in, and sticks. In the morning, the box is shut. Sunlight warms the powder, and the water lets go. It meets a cooler surface, and turns into drops. In Death Valley, a test box made a little under a cup a day, for every two pounds of powder. So it is real, but still small.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 068-desert-water` and `pipeline/short.sh 068-desert-water`.

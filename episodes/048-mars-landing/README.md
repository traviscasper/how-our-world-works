# How to land a car-sized rover on Mars

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/mars-landing-short-9x16.mp4` | Finished video |
| `../../assets/models/mars-landing.glb` | 3D model, one node per part |
| `../../assets/models/animated/mars-landing.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/mars-landing.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

To land a car on Mars, you have about seven minutes to stop. It hits the air at over twelve thousand miles an hour. A heat shield does most of the braking. Then a giant parachute opens, while it is still faster than sound. But the air is too thin to finish the job. So the rover drops free, under a jetpack. Near the ground, the jetpack slows to a crawl, and lowers the rover on cables. The wheels touch down. The cables are cut, and the jetpack flies off to crash far away.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 048-mars-landing` and `pipeline/short.sh 048-mars-landing`.

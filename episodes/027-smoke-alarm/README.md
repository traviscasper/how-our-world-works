# How a smoke alarm sees smoke

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/smoke-alarm-short-9x16.mp4` | Finished video |
| `../../assets/models/smoke-alarm.glb` | 3D model, one node per part |
| `../../assets/models/animated/smoke-alarm.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/smoke-alarm.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This alarm shines a light that it hopes it will never see. Inside is a dark little chamber. The light shines across it, but the sensor sits off to the side, so it sees nothing. Curved black fins around the edge let air drift in, but keep room light out. When smoke gets inside, the tiny particles bounce some of that light into the sensor. Enough light, and the alarm goes off. Another kind of alarm uses a speck of radioactive material, and it is quicker with fast, flaming fires. Having both is safest.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 027-smoke-alarm` and `pipeline/short.sh 027-smoke-alarm`.

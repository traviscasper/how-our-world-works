# How a future flying vehicle could work

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/future-flying-vehicle-short-9x16.mp4` | Finished video |
| `../../assets/models/future-flying-vehicle.glb` | 3D model, one node per part |
| `../../assets/models/animated/future-flying-vehicle.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/future-flying-vehicle.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

The hard part of a flying taxi is not flying. It is hovering. To hang in the air, the rotors must hold up the whole weight by themselves. That drains a battery fast. So this concept tilts. The rotors swing forward, it picks up speed, and the wing starts to lift. Once the wing carries the weight, staying up takes only a fraction of the power. But it has to keep enough charge to hover one more time, and land. That reserve is a big part of what limits the range.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 019-future-flying-vehicle` and `pipeline/short.sh 019-future-flying-vehicle`.

# How a sailboat moves toward the wind

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/sailboat-short-9x16.mp4` | Finished video |
| `../../assets/models/sailboat.glb` | 3D model, one node per part |
| `../../assets/models/animated/sailboat.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/sailboat.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This boat is sailing toward the wind, with nothing pushing it from behind. A sail works like a wing standing on its end. Wind curves around it, and that pulls it sideways, and a little bit forward. Sideways is no use. So under the water there is a big fin, called a keel. It is very hard to push it sideways through the water. The keel cancels the sideways part. Only the forward part is left, so the boat slides ahead. It cannot point straight at the wind. About forty five degrees is as close as most boats get, so it zigzags its way there.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 049-sailboat` and `pipeline/short.sh 049-sailboat`.

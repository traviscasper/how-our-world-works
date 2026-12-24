# How a magnetic levitation train works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/maglev-train-short-9x16.mp4` | Finished video |
| `../../assets/models/maglev-train.glb` | 3D model, one node per part |
| `../../assets/models/animated/maglev-train.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/maglev-train.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

At full speed, this train touches nothing but air. It starts out on rubber wheels, because this kind only floats once it is moving. Magnets on the train sweep past coils in the walls, and that stirs up electric currents. The currents turn the coils into magnets too, and they hold the train about four inches up. Other coils pull the train from ahead, and push it from behind. It is an electric motor, rolled out flat. The record, set in a test in Japan, is three hundred seventy five miles an hour.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 017-maglev-train` and `pipeline/short.sh 017-maglev-train`.

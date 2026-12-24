# How a touchscreen feels your finger

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/touchscreen-short-9x16.mp4` | Finished video |
| `../../assets/models/touchscreen.glb` | 3D model, one node per part |
| `../../assets/models/animated/touchscreen.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/touchscreen.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

A touchscreen does not feel you push. It feels you take a little of its electric field. Under the glass are two sets of see-through wires, crossing like streets on a map. A chip sends pulses down the rows and listens on the columns. At every crossing, a tiny electric field links the two. Your finger conducts electricity. When it comes close, it pulls some of that field away. The chip sees which crossings got weaker, and finds the middle of the dip. That is where you are touching. A thick glove keeps your finger too far away, so the screen never notices you.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 053-touchscreen` and `pipeline/short.sh 053-touchscreen`.

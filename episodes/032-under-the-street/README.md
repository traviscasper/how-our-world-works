# What is under one street corner

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/under-the-street-short-9x16.mp4` | Finished video |
| `../../assets/models/under-the-street.glb` | 3D model, one node per part |
| `../../assets/models/animated/under-the-street.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/under-the-street.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Under this street corner, there is a second city. Near the top are the cables. Power, phone, and internet, threaded through pipes of their own. A little deeper is the drinking water. It is under pressure, so it can even run uphill. Gas often keeps to the other side of the street, away from the water. Deepest of all is usually the sewer. It has no pressure, only gravity, so every pipe has to lean downhill. So before anyone digs, crews paint the street. Each color marks a different pipe.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 032-under-the-street` and `pipeline/short.sh 032-under-the-street`.

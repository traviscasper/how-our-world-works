# How a whole power grid keeps the same beat

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/grid-frequency-short-9x16.mp4` | Finished video |
| `../../assets/models/grid-frequency.glb` | 3D model, one node per part |
| `../../assets/models/animated/grid-frequency.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/grid-frequency.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

These power plants are far apart, and yet they all spin to the same beat. In the United States, that beat is sixty pulses every second, on one shared set of wires. Now a whole city switches on. The generators suddenly have to push harder, and the beat starts to slow. A controller feels it slip and opens the valve. More steam, more push, and the beat recovers. If it fell too far, some neighborhoods would be switched off to save the rest. Solar panels and batteries have no heavy spinning parts, so their electronics can be taught to help hold the beat.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 038-grid-frequency` and `pipeline/short.sh 038-grid-frequency`.

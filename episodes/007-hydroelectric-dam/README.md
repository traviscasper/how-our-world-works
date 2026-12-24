# How a hydroelectric dam works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/hydroelectric-dam-short-9x16.mp4` | Finished video |
| `../../assets/models/hydroelectric-dam.glb` | 3D model, one node per part |
| `../../assets/models/animated/hydroelectric-dam.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/hydroelectric-dam.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This lake is a giant battery, and the rain charges it. Open a gate, and water drops through a long pipe. The higher the lake, the harder it pushes at the bottom. A ring of small gates aims that water at a wheel. It spins the wheel, and leaves with most of its push used up. The wheel turns a shaft, and the shaft turns magnets past copper coils. That makes electricity. Good turbines catch about ninety percent of the water's energy.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 007-hydroelectric-dam` and `pipeline/short.sh 007-hydroelectric-dam`.

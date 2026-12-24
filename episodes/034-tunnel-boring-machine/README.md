# How a tunnel gets dug under a living city

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/tunnel-boring-machine-short-9x16.mp4` | Finished video |
| `../../assets/models/tunnel-boring-machine.glb` | 3D model, one node per part |
| `../../assets/models/animated/tunnel-boring-machine.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/tunnel-boring-machine.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Right under this street, a machine is digging a tunnel. A giant wheel scrapes away the soil. But soft ground wants to cave in. So the space behind the wheel stays packed with soil, pushing back as hard as the ground pushes in. A long screw lets that soil out at just the right speed. Too fast, and the street above could sink. Behind it, concrete pieces lock into a ring. The machine pushes off that ring, and keeps digging.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 034-tunnel-boring-machine` and `pipeline/short.sh 034-tunnel-boring-machine`.

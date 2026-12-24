# How a port empties a ship of thousands of boxes

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/container-port-short-9x16.mp4` | Finished video |
| `../../assets/models/container-port.glb` | 3D model, one node per part |
| `../../assets/models/animated/container-port.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/container-port.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Every box on this ship has the same eight corners. That is the whole trick. A crane lowers a steel frame onto the box. At each corner, a pin drops into a hole, and twists. Locked. The crane lifts it off the ship, and sets it on a truck. Then it goes back for the next one. In the yard, boxes wait in stacks, sorted by where they go next. Several cranes work on one ship at once. Even so, a giant ship can take a day or more. Before this, people carried cargo off by hand, piece by piece.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 040-container-port` and `pipeline/short.sh 040-container-port`.

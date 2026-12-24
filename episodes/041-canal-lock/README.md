# How a ship climbs over land

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/canal-lock-short-9x16.mp4` | Finished video |
| `../../assets/models/canal-lock.glb` | 3D model, one node per part |
| `../../assets/models/animated/canal-lock.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/canal-lock.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This ship is about to climb a hill, and no pump will help it. It sails into a giant concrete box, and the gates close behind it. Then a valve opens. Water from the lake above runs down through tunnels in the floor, and the ship floats up like a toy in a bathtub. When the water is level with the next step, the gates ahead swing open. It sails in, and does it again. In Panama, ships climb eighty five feet this way. The only engine lifting them is gravity.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 041-canal-lock` and `pipeline/short.sh 041-canal-lock`.

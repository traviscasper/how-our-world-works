# How concrete could heal its own cracks

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/healing-concrete-short-9x16.mp4` | Finished video |
| `../../assets/models/healing-concrete.glb` | 3D model, one node per part |
| `../../assets/models/animated/healing-concrete.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/healing-concrete.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This concrete can close its own cracks. Mixed inside are tiny capsules. They hold sleeping bacteria, and food for them. When a crack opens, it breaks the capsules. Water seeps in, and the bacteria wake up. They eat the food, and leave behind limestone. It is the same mineral as chalk. Over weeks, the stone fills the crack, and shuts the water out. It works on cracks thinner than a millimeter. It has been tried in real structures, but it is still rare.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 067-healing-concrete` and `pipeline/short.sh 067-healing-concrete`.

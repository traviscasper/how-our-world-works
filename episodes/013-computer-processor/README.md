# How a computer processor works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/computer-processor-short-9x16.mp4` | Finished video |
| `../../assets/models/computer-processor.glb` | 3D model, one node per part |
| `../../assets/models/animated/computer-processor.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/computer-processor.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Deep down, a computer chip only does one thing. It flips switches. This is one switch. Put a voltage on the gate, and current gets through. Take it away, and the current stops. Put two in a row, and the lamp lights only when both are on. That is a decision. Join a few decisions, and you can add. One plus zero is one. One plus one gives zero, and carries a one. In binary, that is two. Now shrink those switches, and fit billions of them on one chip.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 013-computer-processor` and `pipeline/short.sh 013-computer-processor`.

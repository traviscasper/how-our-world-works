# How a microphone fits on a grain of silicon

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/tiny-microphone-short-9x16.mp4` | Finished video |
| `../../assets/models/tiny-microphone.glb` | 3D model, one node per part |
| `../../assets/models/animated/tiny-microphone.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/tiny-microphone.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This microphone is smaller than a grain of rice, and there is probably one in your phone. Sound comes in through a hole, and pushes on a skin of silicon, far thinner than a hair. Just above it sits a stiff plate full of holes. Air slips through, so the plate stays still. Both hold electric charge. When the skin moves closer, or farther, the charge shifts. A second chip feels that tiny shift, and turns it into numbers, thousands of times a second. Your voice just became a wobble too small to see.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 059-tiny-microphone` and `pipeline/short.sh 059-tiny-microphone`.

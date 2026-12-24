# How a key moves five pins into one perfect line

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/key-and-pins-short-9x16.mp4` | Finished video |
| `../../assets/models/key-and-pins.glb` | 3D model, one node per part |
| `../../assets/models/animated/key-and-pins.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/key-and-pins.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This lock has five tiny gates, and the right key opens them all at once. Each gate is a stack of two pins. With no key, springs push the top pins down, and they jam the cylinder in place. Slide in a key, and every notch lifts its stack by a different amount. With the right key, all five splits land on one line. Nothing crosses the gap, so the cylinder turns. Cut just one notch wrong, and one pin sits across the line. It stays locked.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 022-key-and-pins` and `pipeline/short.sh 022-key-and-pins`.

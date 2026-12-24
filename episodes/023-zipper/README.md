# How a zipper locks itself shut

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/zipper-short-9x16.mp4` | Finished video |
| `../../assets/models/zipper.glb` | 3D model, one node per part |
| `../../assets/models/animated/zipper.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/zipper.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Pull a closed zipper sideways as hard as you can. It holds. Then one little slider opens it with two fingers. Each tooth has a bump on top and a hollow underneath, and the bumps sit inside the hollows. So every tooth is trapped by its neighbors. It cannot slip out sideways. Inside, the slider is shaped like the letter Y. It tilts the teeth in, one at a time, so each bump finds its hollow. Slide it back, and a wedge in the middle pries them apart. And on many zippers, when the tab lies flat, a tiny pin drops between the teeth to lock it.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 023-zipper` and `pipeline/short.sh 023-zipper`.

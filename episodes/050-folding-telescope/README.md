# How a space telescope unfolds its mirror

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/folding-telescope-short-9x16.mp4` | Finished video |
| `../../assets/models/folding-telescope.glb` | 3D model, one node per part |
| `../../assets/models/animated/folding-telescope.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/folding-telescope.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This space telescope was too big for any rocket. So it had to fold. First, a giant sunshade opens. Five thin layers keep the telescope cold. Next, the sides of the mirror swing out, like the leaves of a folding table. Now it has eighteen small mirrors, and they make eighteen blurry pictures. So tiny motors nudge each mirror, in steps far smaller than a hair. And when all eighteen line up, they work as one giant mirror.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 050-folding-telescope` and `pipeline/short.sh 050-folding-telescope`.

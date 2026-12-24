# How an icebreaker uses its own weight

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/icebreaker-short-9x16.mp4` | Finished video |
| `../../assets/models/icebreaker.glb` | 3D model, one node per part |
| `../../assets/models/animated/icebreaker.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/icebreaker.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This ship does not cut through the ice. It climbs on top of it. The bow is not sharp. It slopes, like the back of a spoon, so the engines can push it up onto the ice. Now thousands of tons are leaning on the edge. Ice is hard to crush, but much easier to bend. So it snaps, and the bow drops back down. Then it climbs, and does it again. The wide hull shoves the broken pieces aside, and leaves an open path for other ships.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 045-icebreaker` and `pipeline/short.sh 045-icebreaker`.

# How a ballpoint pen rolls ink onto paper

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/ballpoint-pen-short-9x16.mp4` | Finished video |
| `../../assets/models/ballpoint-pen.glb` | 3D model, one node per part |
| `../../assets/models/animated/ballpoint-pen.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/ballpoint-pen.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

At the tip of this pen is one tiny metal ball, and it does all the work. The ball sits in a socket that wraps past its middle. It can spin, but it cannot fall out. As you write, the paper turns the ball. The top picks up ink, and rolls it down onto the page. The ink is thick, almost like paste. Thin ink would leak right past the ball. And when you stop, the ball is also the cap. It keeps the ink inside from drying out.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 026-ballpoint-pen` and `pipeline/short.sh 026-ballpoint-pen`.

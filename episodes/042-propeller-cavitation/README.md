# How bubbles chew holes in a propeller

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/propeller-cavitation-short-9x16.mp4` | Finished video |
| `../../assets/models/propeller-cavitation.glb` | 3D model, one node per part |
| `../../assets/models/animated/propeller-cavitation.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/propeller-cavitation.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Spin a ship's propeller too hard, and the water around it starts to boil, while it is still cold. One face of each blade pulls so hard that the pressure crashes. At low enough pressure, water turns to vapor with no heat at all. The bubbles drift back into normal pressure, and collapse. Next to metal, each one fires a tiny jet of water at the surface. One jet does almost nothing. Millions of them can chew holes in solid metal. So designers make blades wide and gently curved, to spread the pull, and keep the bubbles away.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 042-propeller-cavitation` and `pipeline/short.sh 042-propeller-cavitation`.

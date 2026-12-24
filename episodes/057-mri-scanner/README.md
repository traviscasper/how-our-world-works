# How an MRI listens to the water in you

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/mri-scanner-short-9x16.mp4` | Finished video |
| `../../assets/models/mri-scanner.glb` | 3D model, one node per part |
| `../../assets/models/animated/mri-scanner.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/mri-scanner.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This machine makes a picture of you, by listening to your water. Water is full of hydrogen, and each hydrogen atom acts like a tiny magnet. A huge magnet lines some of them up. Then a radio pulse tips them over. When the pulse stops, they swing back, and give off a faint radio signal of their own. Fat, muscle, and fluid swing back at different speeds. That difference makes the picture. And smaller magnets give each spot its own note, so the computer can tell where every signal came from.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 057-mri-scanner` and `pipeline/short.sh 057-mri-scanner`.

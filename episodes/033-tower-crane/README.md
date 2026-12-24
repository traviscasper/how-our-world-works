# How a tower crane makes itself taller

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/tower-crane-short-9x16.mp4` | Finished video |
| `../../assets/models/tower-crane.glb` | 3D model, one node per part |
| `../../assets/models/animated/tower-crane.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/tower-crane.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Who lifts the crane? The crane does. First, a steel cage wraps around the top of the tower. The crew takes out the bolts, and the cage holds on. Then a hydraulic ram pushes everything above it higher, and a gap opens. The crane has already picked up its own next piece. It rolls into the gap, and the crew bolts it in. Do that again and again, and the crane grows right along with the building.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 033-tower-crane` and `pipeline/short.sh 033-tower-crane`.

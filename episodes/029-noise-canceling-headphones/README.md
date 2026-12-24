# How headphones erase sound with more sound

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/noise-canceling-headphones-short-9x16.mp4` | Finished video |
| `../../assets/models/noise-canceling-headphones.glb` | 3D model, one node per part |
| `../../assets/models/animated/noise-canceling-headphones.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/noise-canceling-headphones.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

These headphones add more sound, and that is what makes it quiet. Sound is air, squeezed and stretched in waves. A tiny microphone hears the rumble coming. A chip makes the mirror image. Where the noise squeezes, the new sound stretches. The speaker plays it right next to your ear, and the two add up to almost nothing. It works best on a low, steady rumble. High sounds change too fast, so the soft cushion has to block those.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 029-noise-canceling-headphones` and `pipeline/short.sh 029-noise-canceling-headphones`.

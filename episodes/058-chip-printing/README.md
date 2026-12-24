# How to print a chip with light

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/chip-printing-short-9x16.mp4` | Finished video |
| `../../assets/models/chip-printing.glb` | 3D model, one node per part |
| `../../assets/models/animated/chip-printing.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/chip-printing.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

The tiny parts inside a chip are not built. They are printed, with light. It starts with a slice of silicon, coated in a film that reacts to light. Light bounces off a mask, the master drawing of the pattern. Then curved mirrors shrink it. It lands on one small square. The slice shifts over, and prints again. Where the light hit, the film washes away. Then the bare silicon gets carved, and the rest stays covered. For the finest lines, the light itself comes from hitting drops of tin with a laser, fifty thousand times a second.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 058-chip-printing` and `pipeline/short.sh 058-chip-printing`.

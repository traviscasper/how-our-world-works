# How a subway train knows the next one is ahead

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/subway-spacing-short-9x16.mp4` | Finished video |
| `../../assets/models/subway-spacing.glb` | 3D model, one node per part |
| `../../assets/models/animated/subway-spacing.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/subway-spacing.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

In a dark tunnel, the driver may not see the next train. So the rails watch for it. The track is split into sections. A small electric current runs through the rails of each one, to a signal. When a train rolls in, its steel wheels join the two rails, and the current takes the shortcut. The signal loses its current, and that turns the light red for the train behind. A broken rail does the same thing. If something fails, it fails to red. Newer trains also report by radio, so the safe gap can move along with them.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 036-subway-spacing` and `pipeline/short.sh 036-subway-spacing`.

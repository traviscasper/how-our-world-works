# How a gas pump knows when to stop

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/gas-pump-nozzle-short-9x16.mp4` | Finished video |
| `../../assets/models/gas-pump-nozzle.glb` | 3D model, one node per part |
| `../../assets/models/animated/gas-pump-nozzle.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/gas-pump-nozzle.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This nozzle has no electronics, and it still knows when your tank is full. Squeeze the handle, and fuel races through a narrow throat. That speed makes suction. The suction sips air through a little tube, from a tiny hole near the tip. Then the fuel rises and covers the hole. No more air. Now the suction can only pull on this thin rubber disk. The disk jumps up, the pin lets go of the handle, and a spring slams the valve shut. Click.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 021-gas-pump-nozzle` and `pipeline/short.sh 021-gas-pump-nozzle`.

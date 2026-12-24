# How a wind turbine turns to face the wind

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/wind-turbine-short-9x16.mp4` | Finished video |
| `../../assets/models/wind-turbine.glb` | 3D model, one node per part |
| `../../assets/models/animated/wind-turbine.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/wind-turbine.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

The wind keeps changing direction, so the whole top of this tower has to turn and follow it. A small vane on the roof feels where the wind is coming from, and tells the computer. Then motors push small gears around one giant ring, and everything up here swings slowly into the wind. The blades turn only eight to twenty times a minute. Gears speed that up to a thousand or more for the generator. And when the wind gets too strong, each blade twists edge on, and the wind slips right past.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 064-wind-turbine` and `pipeline/short.sh 064-wind-turbine`.

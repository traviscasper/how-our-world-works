# How a video crosses an ocean inside glass

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/ocean-fiber-short-9x16.mp4` | Finished video |
| `../../assets/models/ocean-fiber.glb` | 3D model, one node per part |
| `../../assets/models/animated/ocean-fiber.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/ocean-fiber.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This video may have crossed an ocean, inside a thread of glass. The thread is about as thin as a hair. At one end, a laser blinks billions of times a second. So why does the light not leak out? The core is wrapped in a slightly different glass. Light that skims the edge bounces back in. After about sixty miles, the light grows faint. So a sealed tube on the seabed makes it bright again. And again. The rest of the cable is just armor. Steel, copper, and plastic, around a few hairs of glass. Almost all the data between continents travels this way. Not by satellite.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 052-ocean-fiber` and `pipeline/short.sh 052-ocean-fiber`.

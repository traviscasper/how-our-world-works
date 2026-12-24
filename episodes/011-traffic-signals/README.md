# How a traffic signal network works

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/traffic-signals-short-9x16.mp4` | Finished video |
| `../../assets/models/traffic-signals.glb` | 3D model, one node per part |
| `../../assets/models/animated/traffic-signals.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/traffic-signals.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Hitting every green light is not luck. Somebody planned it. Many signals can feel you coming. A loop of wire under the road notices the metal in your car. A computer in a roadside box counts the cars, and shares out the green time. Then the signals work as a team. Each one turns green a few seconds after the last, just as the cars arrive. Hold a steady speed, and you ride the wave. Race ahead, and you only reach the red light sooner.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 011-traffic-signals` and `pipeline/short.sh 011-traffic-signals`.

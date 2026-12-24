# How an autonomous underwater research station could work

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/underwater-research-station-short-9x16.mp4` | Finished video |
| `../../assets/models/underwater-research-station.glb` | 3D model, one node per part |
| `../../assets/models/animated/underwater-research-station.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/underwater-research-station.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Picture a laboratory on the seabed, with nobody inside. This one is imagined, but its main parts already exist. Every ten meters down adds the push of another whole atmosphere. So the hull is a ball, which spreads the squeeze evenly. A cable from shore brings in electricity, and sends data back as flashes of light. Robot submarines swim out to map, film and collect. To get home, they listen for a sound from the station. They slide into a dock and recharge with no plug, across a small gap. In Norway, a robot has already done this ninety meters down.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 020-underwater-research-station` and `pipeline/short.sh 020-underwater-research-station`.

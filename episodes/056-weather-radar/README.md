# How weather radar looks inside a storm

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/weather-radar-short-9x16.mp4` | Finished video |
| `../../assets/models/weather-radar.glb` | 3D model, one node per part |
| `../../assets/models/animated/weather-radar.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/weather-radar.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This dish shouts for about seven seconds an hour. The rest of the time, it listens. Each shout is a burst of radio waves, over in less than two millionths of a second. Raindrops scatter a tiny bit of it back. The longer the echo takes, the farther away the rain. Heavier rain and hail send back a stronger echo. That is the red on your weather map. Moving rain also shifts the wave, one way if it is coming closer, and the other way if it is leaving. When those two sit side by side, the storm is spinning. That can be an early sign of a tornado.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 056-weather-radar` and `pipeline/short.sh 056-weather-radar`.

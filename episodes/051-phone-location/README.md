# How your phone finds itself with clocks

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/phone-location-short-9x16.mp4` | Finished video |
| `../../assets/models/phone-location.glb` | 3D model, one node per part |
| `../../assets/models/animated/phone-location.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/phone-location.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Your phone can find itself on a whole planet, using clocks. Satellites high above you carry atomic clocks. Each one keeps calling out the time, and where it is. That call takes a moment to arrive. The later it sounds, the farther away the satellite. One distance puts you somewhere on a ring. Two rings cross at two points. A third picks the right one. But the clock in your phone is a cheap one. So it listens to a fourth satellite, and corrects its own time. It has to. Off by a billionth of a second, and you are off by about a foot.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 051-phone-location` and `pipeline/short.sh 051-phone-location`.

# How a plane lands when the pilot cannot see

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/blind-landing-short-9x16.mp4` | Finished video |
| `../../assets/models/blind-landing.glb` | 3D model, one node per part |
| `../../assets/models/animated/blind-landing.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/blind-landing.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

The pilot cannot see the runway. But the plane can hear it. Beyond the far end, an antenna sends out two radio beams, side by side, each with its own tone. Hear both tones equally, and you are lined up. More of one, and you have drifted. A second antenna does the same thing, up and down. It marks a gentle slope, about three degrees. On the screen, that becomes a cross. Keep it centered, and you are on the path. On most of these landings, the pilot must see the lights by a set height. If not, they climb away and try again.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 043-blind-landing` and `pipeline/short.sh 043-blind-landing`.

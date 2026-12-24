# Why a skyscraper hangs a giant weight near its top

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/skyscraper-damper-short-9x16.mp4` | Finished video |
| `../../assets/models/skyscraper-damper.glb` | 3D model, one node per part |
| `../../assets/models/animated/skyscraper-damper.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/skyscraper-damper.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Near the top of some skyscrapers hangs a giant weight, and all it does is swing. Wind can rock a tall tower in a slow rhythm, a little more each time, like pushing a child on a swing. So engineers hang a huge weight inside, tuned to that same slow beat. When the tower leans one way, the weight lags behind. It drags against big shock absorbers, and they soak up the motion and turn it into heat. One tower in Taipei hangs a six hundred and sixty ton ball. It can cut the swaying by up to forty percent.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 031-skyscraper-damper` and `pipeline/short.sh 031-skyscraper-damper`.

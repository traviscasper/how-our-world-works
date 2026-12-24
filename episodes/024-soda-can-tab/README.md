# The two jobs hidden in a soda can tab

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/soda-can-tab-short-9x16.mp4` | Finished video |
| `../../assets/models/soda-can-tab.glb` | 3D model, one node per part |
| `../../assets/models/animated/soda-can-tab.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/soda-can-tab.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

This little tab does two different jobs, and it switches between them in a split second. Gas inside the can pushes up on the lid, so shoving the little door down would be hard work. So job one is to let the gas out. As you lift, the nose presses down, the rivet pulls up, and a thin groove cracks. Psst. Now the pressure is gone, and job two begins. The tab tips over the rivet like a seesaw, and its nose pushes the door down. The groove stops before it goes all the way around, so the door stays attached.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 024-soda-can-tab` and `pipeline/short.sh 024-soda-can-tab`.

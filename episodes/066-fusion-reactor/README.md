# How a fusion reactor would hold something hotter than the Sun

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/fusion-reactor-short-9x16.mp4` | Finished video |
| `../../assets/models/fusion-reactor.glb` | 3D model, one node per part |
| `../../assets/models/animated/fusion-reactor.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/fusion-reactor.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Ten times hotter than the center of the Sun. That is what this machine tries to hold. No solid wall could survive touching it. So the trick is to never let it touch. At that heat, gas becomes plasma, made of charged particles. And charged particles follow magnetic fields. Rings of magnets bend the field into a loop, with a twist. The plasma races around inside it. Some particles slam together and fuse. Out flies a neutron, carrying most of the energy. Someday, that heat could make electricity. So far, there are only experiments, and no working power plant.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 066-fusion-reactor` and `pipeline/short.sh 066-fusion-reactor`.

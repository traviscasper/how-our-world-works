# How a heat pump finds warmth in cold air

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/heat-pump-short-9x16.mp4` | Finished video |
| `../../assets/models/heat-pump.glb` | 3D model, one node per part |
| `../../assets/models/animated/heat-pump.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/heat-pump.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

It is freezing outside, and this machine heats a house with that cold air. Cold air still holds heat. The fluid in this coil is even colder, so heat flows in, and the fluid boils. A compressor squeezes that gas, and squeezing makes it hot. Indoors, the hot gas warms the room, and turns back into liquid. A tiny valve drops the pressure. The fluid turns icy cold, and goes around again. It moves heat instead of making it. That can deliver two to four times the energy it uses.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 061-heat-pump` and `pipeline/short.sh 061-heat-pump`.

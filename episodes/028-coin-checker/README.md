# How a vending machine spots a fake coin

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/coin-checker-short-9x16.mp4` | Finished video |
| `../../assets/models/coin-checker.glb` | 3D model, one node per part |
| `../../assets/models/animated/coin-checker.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/coin-checker.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

Drop in a coin, and this machine has less than a second to decide if it is real. The coin rolls down a slope, past a row of sensors. It never even stops. First, it crosses beams of light. The longer the beams stay dark, the wider the coin. Then it passes a coil of wire with a small magnetic field. Every metal disturbs that field in its own way. The chip compares the results with coins it knows. A match opens the gate, and out comes your snack. A fake fails the test, the gate stays shut, and it drops into the return.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 028-coin-checker` and `pipeline/short.sh 028-coin-checker`.

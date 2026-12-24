# How a bank card works with no battery

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/contactless-card-short-9x16.mp4` | Finished video |
| `../../assets/models/contactless-card.glb` | 3D model, one node per part |
| `../../assets/models/animated/contactless-card.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/contactless-card.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

There is no battery in your bank card. So what powers the tap? The reader does. A coil inside it makes a magnetic field, and flips it back and forth, millions of times a second. Hidden in the card is a loop of wire. The changing field pushes electrons around that loop, just enough to wake the chip. The chip mixes a secret key with a counter, to make a code that only works once. It answers by tugging on the reader's own field. So a copied code is no use to a thief. The next tap needs a new one.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 054-contactless-card` and `pipeline/short.sh 054-contactless-card`.

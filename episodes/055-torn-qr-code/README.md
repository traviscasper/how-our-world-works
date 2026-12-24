# How a torn QR code still scans

9:16 Short. No interactive page or longer film yet.

| File | What it is |
|---|---|
| `renders/torn-qr-code-short-9x16.mp4` | Finished video |
| `../../assets/models/torn-qr-code.glb` | 3D model, one node per part |
| `../../assets/models/animated/torn-qr-code.glb` | Same model with moving parts and camera animated |
| `../../assets/blender/torn-qr-code.blend` | Blender scene: model, animation, camera, lights, flow dots, a marker at each spoken line |
| `model/build_model.py` | Rebuilds the model |
| `film/scene.js` | Cameras, labels, motion |
| `narration/` | Script, timings, captions |
| `research/SOURCES.md` | Claims, references, simplifications |

## Script

There is a hole ripped in this code, and it still scans. First, your phone looks for three big squares. They show where the code is, and which way is up. Then it reads the small squares, dark or light, as ones and zeros. But most of this grid is not the message. It is math about the message, added when the code was made. So a missing piece is like a puzzle with extra clues. The phone works out what must have been in the hole. At the strongest setting, it can rebuild about thirty percent. Lose too much, and it stays silent.

## Rebuild

`python3 model/build_model.py`, then from the repository root `python3 pipeline/narrate.py 055-torn-qr-code` and `pipeline/short.sh 055-torn-qr-code`.

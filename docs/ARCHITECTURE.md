# Production architecture

```
episode spec (JSON, millimetres)
      |                         |
Blender + Python           engine-core.js (motion + physics, no graphics)
      |  GLB                    |
      +----------> engine-view.js (poses the model, gas, particles)
                                |
                      director.js (cameras and states as functions of time)
                       |               |                 |
                interactive page    60 s film        9:16 Short
```

One spec drives the model, the physics, the page and the films, so they cannot disagree.

| Choice | Why |
|---|---|
| Blender 5.3 as a Python module (`bpy`) | Models are code: repeatable, reviewable, parametric. No manual modelling step. |
| Three cutaway versions baked per casting | Clean painted cut faces with no real-time tricks. Plays on phones. |
| Film rendered from the same Three.js scene | 0.75 to 2.5 s a frame at 1080p on two CPU cores without a graphics card. Path tracing the film was ruled out for this machine: a minute has 1,800 frames. |
| Cycles for stills | Used for the thumbnail, where one frame can take a minute. |
| Frame number is the only clock | Any frame renders identically at any time, so work splits across machines and a single scene can be redone alone. |
| Narration timing drives the visuals | `narrate.py` writes durations; the director reads them. Change a sentence and the animation follows. |
| One HTML file per interactive | No server, no network. Works from a USB stick in a classroom. |

## Not used yet

- **WebGPU:** WebGL 2 covers this scene and runs on more devices.
- **WebXR:** the model is in real metres and ready for it. It has not been built or tested on a headset.
- **Godot:** nothing in the pilot needs it. Consider it for the helicopter and rocket flight simulations.

## Rebuild from nothing

```
pip install bpy kokoro-onnx soundfile playwright numpy
npm i three esbuild
# voice files: kokoro-v1.0.onnx and voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx releases
export KOKORO_DIR=/path/to/voice/files
./pipeline/build_episode.sh 001-four-stroke-engine
```

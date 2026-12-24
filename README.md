# How our world works

Future Life Experiences. An educational channel that shows how machines, systems and future ideas work, using accurate 3D models you can also handle yourself.

**70 topics are finished.** Each has a narrated 9:16 Short, a 3D model, an animated model, a Blender scene and a list of sources.

**Watch or open first**

- `episodes/001-four-stroke-engine/interactive/four-stroke-engine.html`: the pilot. Open it in any modern browser; it needs no server and no network.
- `episodes/002-electric-motor/interactive/electric-motor.html`: episode 2, the electric motor.
- `renders/` inside each episode: the 9:16 Short, and for episodes 1 and 2 the 60-second film.
- `assets/blender/`: a ready-to-render Blender scene for each finished Short.

| Folder | Holds |
|---|---|
| `brand/` | Identity rules, color tokens, the mark |
| `catalog/` | First 20 topics and production tracker (`build_catalog.py` regenerates both), and the 50 ideas that followed (`IDEAS_50.md`) |
| `docs/` | Architecture, and the workflow for the next episode |
| `kit/` | Shared code: stage, callouts, cycle strip, engine physics and view |
| `pipeline/` | Commands: new episode, narrate, pack, build page, render, still |
| `assets/` | Reusable GLB models (`models/`), the same with animation (`models/animated/`), Blender scenes (`blender/`), and fonts. Materials are defined in `pipeline/blender_kit.py`; surface grain is computed, so there are no texture files |
| `site/` | The learning website and the self-contained chapter files; build steps in `site/README.md` |
| `build/` | Narration recordings (`voice/`) and the render queue script. Everything else there is regenerated and not kept in Git |
| `episodes/` | One folder per episode, plus `_template` |

Read `PROJECT_CHECKPOINT.md` for status. Third-party parts are listed in `LICENSES.md`.

## Not in this repository

These are left out because they can be rebuilt: `node_modules`, the website's smaller video copies (`site/make_video.sh`), the built chapter HTML files (`site/build_single.py`) and temporary render files. The narration voice model (kokoro-onnx) is a separate download.

## Before publishing

No subject expert has reviewed these topics, and the sound has not been checked by ear. See `PROJECT_CHECKPOINT.md` for the topics that need the most careful fact check.

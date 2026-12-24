# Making the next episode

`python3 pipeline/new_episode.py 2` creates a working episode folder from the catalog entry: a small animated gear pair that already builds, renders and exports. Replace it piece by piece, so there is always something that runs.

| Step | You produce | Gate before moving on |
|---|---|---|
| 1. Research | `research/SOURCES.md`: every number with a source | Two sources, or one primary source, per claim |
| 2. Spec | `spec.json`: real dimensions and timings | A person who knows the machine has read it |
| 3. Core | Motion and physics as plain functions, with tests | Parts never collide; numbers land in published ranges |
| 4. Model | `model/build_model.py` | Every mesh watertight; cut faces red |
| 5. Script | `narration/scripts.json`: film, Short, eight chapters | Read aloud; no claim missing from the sources |
| 6. Voice | `narrate.py` | Listen for mispronounced terms |
| 7. Direct | `film/director.js` | Stills at the busiest moments, wide and 9:16 |
| 8. Page | `interactive/app.js` | `test_page.py` passes; tried on a real phone |
| 9. Render | Film and Short | Watched end to end with sound |
| 10. Release | Sheet, thumbnail, captions, tracker | QA report signed |

## What the pilot taught us

- **Test the physics before drawing anything.** The first draft made too little power at high speed; a one-line test caught it.
- **Boolean cuts fail silently.** `blender_kit.boolean()` now checks every cut is watertight and switches solver if not.
- **Never let two curved cuts just touch.** A water jacket grazing the outer wall left a visible seam. Keep at least 2 mm.
- **Look at stills before a full render.** Missing pistons, a beige flame and an overlapping title were all caught on stills.
- **Frame Shorts separately.** Captions over the machine were unreadable; the panel fixed it.

## Shared parts to start from

For a new interactive page, copy `episodes/002-electric-motor/interactive/` and change `app.js`. It uses `kit/app-shell.js`, which already handles the episode player, tabs, views, camera, tapping parts and the cycle strip. Episode 1 predates the shell and keeps its own code. `kit/car.js` holds the car and road, `kit/overlay.js` the end card and Shorts captions, and `pipeline/soundkit.py` the audio mix.

## Where time goes

Rendering runs unattended. The film and Short together take roughly 45 to 60 minutes on two CPU cores. A machine with a graphics card should be much faster, but that has not been measured. The slow human steps are research, the spec, and outside review.

## Making only a Short

1. `python3 pipeline/new_short.py <number>` creates the folder.
2. Write `narration/scripts.json`, run `python3 pipeline/narrate.py <episode>`.
3. Write `model/build_model.py` with the helpers in `pipeline/blender_kit.py`.
4. Write `film/scene.js`: `build`, `direct` (camera, labels, steps) and `pose` (moving parts). `kit/short-runner.js` draws the rest.
5. Check stills first: `python3 pipeline/render_film.py short --episode <episode> --stills 1,6,12,18,24`.
6. `pipeline/short.sh <episode>` renders, mixes sound, and writes the Blender scene and animated GLB. About 5 to 10 minutes on two cores.

### Reusing a Blender scene

- Units: 1 Blender unit is 100 model units. The camera is `Short camera`. Timeline markers name each spoken line.
- `Flow dots` holds every air, water, electron or gas particle. A geometry-nodes modifier shows the ones for the current frame.
- The motion is keyframed every third frame. Change the camera or lights freely; to change the machine's motion at its source, edit `film/scene.js` and run `short.sh` again.
- Water, glass, lamps, flames and the darkening sky keep the video's transparency, color and glow in episodes 3 to 20.
- Not carried over: coil glow in the motor, partial wipes, the gas shading inside the engine cylinders, magnetic field lines, the rocket's flight paths and air glow, the self-driving car's laser beams, boxes and planned paths, captions and labels.
- The animated GLB has parts and camera only, without flow dots. Hidden parts stay visible, because GLB cannot animate visibility.

# Project checkpoint

Updated December 24, 2026

## Episodes

| Episode | State |
|---|---|
| 1. Four-stroke engine | Built. Awaiting listening check and outside fact review |
| 2. Electric motor | Built. 5:28 narrated episode in the page, 60-second film, 26-second 9:16 Short, sheet, thumbnail, sources. Same two checks outstanding |
| 3 to 70 | Model, narrated 9:16 Short, Blender scene, animated GLB, sources. No interactive page, long film or thumbnail yet |

## Pilot: done and checked

| Initial assignment | Result |
|---|---|
| 1. Creative identity | `brand/IDENTITY.md`, tokens, mark |
| 2. Technical architecture | `docs/ARCHITECTURE.md` |
| 3. Repository | This one |
| 4. Animation template | `episodes/_template`, created by one command, test-rendered in 16:9 and 9:16 |
| 5. 20-episode catalog | `catalog/`, in five production waves |
| 6. Pilot episode | Eight narrated chapters, just under five minutes, playing inside the interactive page |
| 7. Interactive engine | Pistons, crank, cams, valves, combustion, four views, five conditions, three challenges |
| 8. 60-second HD film | 1920x1080, 30 fps, narrated, plus a 32-second 1080x1920 Short |
| 9. Workflow | `docs/WORKFLOW.md` |

Also made: reference sheet, thumbnail, captions, script, sources, QA report.

## Not done

- **The narrated episodes as video files.** The pilot plays in the browser. An MP4 needs about 9,000 frames, roughly two and a half hours on this machine, and a small renderer that steps the chapters. At 4:54 it is also just under the 5-minute target.
- **Infographic and VR version.** Not started.
- **Outside fact review.** No subject expert has checked any episode.
- **Real-device testing.** Tested in desktop Chrome and at phone size, not on an actual phone, tablet or classroom computer. Speed on low-end phones is unknown.
- **Listening check.** Levels, timing and text were checked by software. Nobody has listened to the voice or the mix.
- **Interactive pages, longer films, thumbnails and sheets for episodes 3 to 70.**

## Decisions

1. Film, Short and page all render from one Three.js scene, so they always match.
2. Cut faces are always red, the channel's visual signature.
3. An original generic 2.0 L engine, 86 x 86 mm, 10.5:1, in place of any real product.
4. The timing belt fault is an interference engine on purpose: the geometry really does collide.
5. American spelling, with metric and US units where both help.
6. Shorts are 9:16 and framed separately from the film.

## Next

1. Travis: listen to the film and Short; approve or change the voice.
2. Have a mechanic or engineering teacher review `research/SOURCES.md` and the page.
3. Try the page on a real phone.
4. Pick which of the 68 Short-only episodes to extend into an interactive page first.

## The 50 new ideas

`catalog/IDEAS_50.md` lists them and marks the ones made. Episode number = idea number + 20. Made in batches of five: search the facts, write `scripts.json`, model, scene, check stills, queue with `touch build/queue/<episode>.todo`, then write `research/SOURCES.md`.

All 50 are made.

## 2026-12-24, batches five and six
Added 025 toilet, 028 coin checker, 035 bridge joints, 038 power grid, 046 tilting train, 051 phone location, 052 ocean cable, 055 torn QR code, 056 weather radar, 062 geyser. 50 Shorts finished in total (20 + 30 of the 50 ideas). 20 ideas remain. Website and chapter files cover all 50.
Checked: length, size, loudness, frames across each video, all Blender scenes open and render, all lessons in the 3D viewer. The torn code scans from the finished video at 2.3, 2.6, 12 and 27.4 s and fails after the second tear.
Not checked: audio by ear, real iPhone, expert review. Weather radar touches on tornado safety and needs a check.

## 2026-12-24, batches seven to ten: all 70 finished
Added 032, 036, 037, 039, 040, 043, 044, 048, 050, 057, 058, 059, 060, 063, 065, 066, 067, 068, 069, 070. All 70 Shorts exist (20 + 50 ideas), each with model, animated model, Blender scene and SOURCES.md. Website has all 70. Chapter files are split in two (`site/build_single.py <chapter> 1|2`), 15 to 36 MB each.
Checked: length, size, loudness, frames across each video, Blender scenes open and render, 70 lessons in the 3D viewer, the 20 new ones played in the chapter files in a phone-sized browser with video blocked.
Not checked: audio by ear, real iPhone, expert review. Needs a careful fact check before posting: smoke alarm, airbag, weather radar, MRI, landing in fog. Time-sensitive: fusion, pumped storage share, Moon printing, space elevator.

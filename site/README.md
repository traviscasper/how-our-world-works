# Website

Live copy: https://claude.ai/artifact/Nae5eha4C94Dh1yKah34pX (private until shared). Source in `src/`, built into `public/`.

Adding finished episodes:
1. `sh site/make_video.sh` makes 576 x 1024 copies (one artifact version may hold 256 MB in all).
2. `python3 site/export_look.py <slug>` saves clean pictures and material colors.
3. `python3 site/build_scene.py <slug>` packs the model and motion for the 3D view.
4. Add the slug to a chapter in `CH` in `site/build_site.py` (short name, picture number 0 to 2, science idea). Make a poster: frame at 1.4 s, 540 px wide, in `public/poster/`.
5. `python3 site/build_site.py`, then `python3 site/test_site.py shots` and `python3 site/test_site.py models`.
6. Publish only the changed files: index.html, topics.json, and the new img, poster, scene and video files. Models sit inside the scene JSON because .glb files are not served to people on a public link. One upload may hold 256 files and 64 MB.

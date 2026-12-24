#!/bin/sh
# Full rebuild of the pilot, in dependency order. Stops at the first failure.
set -e; cd "$(dirname "$0")/.."; EP=${1:-001-four-stroke-engine}; D=episodes/$EP
for f in $D/model/build_*.py; do python3 "$f"; done
for f in $D/qa/test_*.mjs; do node "$f"; done
python3 pipeline/narrate.py $EP
python3 pipeline/pack.py $EP
python3 pipeline/build_page.py $EP
python3 $D/qa/test_page.py
for k in film short; do python3 pipeline/render_film.py $k --episode $EP; [ ! -f $D/film/sound.py ] || python3 $D/film/sound.py $k; done

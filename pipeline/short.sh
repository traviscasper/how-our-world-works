#!/bin/sh
# ./short.sh <episode> : render, bake, sound and Blender scene for one Short
set -e; cd "$(dirname "$0")/.."; python3 pipeline/render_film.py short --episode $1; python3 pipeline/soundkit.py $1; python3 pipeline/render_film.py short --episode $1 --bake | tail -1; python3 pipeline/to_blender.py $1 2>&1 | grep -E "KB blend|Error" 

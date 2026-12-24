#!/bin/sh
# background worker: renders queued Shorts one after another
cd /home/claude/how-our-world-works; while [ ! -f build/queue/STOP ]; do f=$(ls -tr build/queue/*.todo 2>/dev/null | head -1); if [ -n "$f" ]; then e=$(basename $f .todo); mv $f build/queue/$e.run; if ./pipeline/short.sh $e > build/queue/$e.log 2>&1; then mv build/queue/$e.run build/queue/$e.done; else mv build/queue/$e.run build/queue/$e.fail; fi; else sleep 3; fi; done

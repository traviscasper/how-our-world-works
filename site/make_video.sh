#!/bin/sh
# phone-size copies of every finished Short
cd "$(dirname "$0")/.."; for v in episodes/*/renders/*-short-9x16.mp4; do s=$(basename $v -short-9x16.mp4); o=site/public/video/$s.mp4; [ $o -nt $v ] && continue; ffmpeg -v error -y -i $v -vf scale=576:1024:flags=lanczos -c:v libx264 -profile:v high -crf 29 -preset veryfast -pix_fmt yuv420p -g 60 -c:a aac -b:a 80k -ac 1 -movflags +faststart site/work/$s.tmp.mp4 && mv site/work/$s.tmp.mp4 $o; done; echo videos done

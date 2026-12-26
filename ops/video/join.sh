#!/bin/sh
# Join parts rendered by mkvideo.py in the same format, no re-encoding. usage: sh join.sh out.mp4 part1.mp4 part2.mp4 ...
set -e; o=$1; shift; l=$(mktemp); for f; do echo "file '$(realpath "$f")'"; done > "$l"
ffmpeg -v error -y -f concat -safe 0 -i "$l" -c copy -movflags +faststart "$o"; rm "$l"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$o"

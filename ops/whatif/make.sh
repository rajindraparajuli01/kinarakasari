#!/bin/sh
# sh make.sh <film> [short|long]: render every shot, join the frames to clips, then voice, captions and sound. Needs <film>.py and <film>.script.py. Repeatable: finished frames and clips are kept.
cd /home/user/blend; mkdir -p clips; export TMPD=/home/user/blend
/home/user/bpyenv/bin/python kit.py $1.py all 67 8 >$1.log 2>&1
for d in out/$1_*/; do n=$(basename $d); ffmpeg -v error -y -framerate 12.5 -pattern_type glob -i "$d/[0-9]*.jpg" -vf "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=${3:-1080:1920}:flags=lanczos,unsharp=5:5:.4" -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p clips/$n.mp4 & done; wait
python3 $1.script.py && python3 /home/user/kinarakasari/ops/video/mkvideo.py $1.json $1.mp4 ${2:-short} en >>$1.log 2>&1; tail -2 $1.log

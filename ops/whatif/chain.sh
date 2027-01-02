# waits for the renders, then joins the frames and makes every video, one after the other
cd /home/user/blend; export TMPD=/home/user/blend; MK=/home/user/kinarakasari/ops/video/mkvideo.py
until grep -q "SHOT 17 frame 100 of 101" planets.log; do sleep 15; done
j(){ n=$(basename $1); ffmpeg -v error -y -framerate $3 -pattern_type glob -i "$1/[0-9]*.jpg" -vf "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=$2:flags=lanczos,unsharp=5:5:.4" -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p clips/$n.mp4; }
for i in 0 1 2 3 4 5 6; do j out/worlds_$i 1080:1920 12.5; done
for i in $(seq 0 17); do case $i in 7|16|17|0|8) f=10;; *) f=8;; esac; j out/planets_$i 1920:1080 $f; done
python3 jump.script.py; for f in mars jupiter survive; do python3 $f.py; done
for f in flags mars jump jupiter; do python3 $MK $f.json $f.mp4 short en > $f.log 2>&1; tail -1 $f.log; done
python3 $MK survive.json survive.mp4 long en > survive.log 2>&1; tail -1 survive.log

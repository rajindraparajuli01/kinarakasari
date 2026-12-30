# after the renders: join frames, short, AI clips (slowed to 6 s), long film
cd /home/user/blend; export TMPD=/home/user/blend; MK=/home/user/kinarakasari/ops/video/mkvideo.py
j(){ n=$(basename $1); [ -s clips/$n.mp4 ] || ffmpeg -v error -y -framerate 12.5 -pattern_type glob -i "$1/[0-9]*.jpg" -vf "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=$2:flags=lanczos,unsharp=5:5:.4" -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p clips/$n.mp4; }
for i in 0 1 2 3 4 5 6; do j out/sun_$i 1080:1920; done
[ -s sun.mp4 ] || { python3 sun.script.py && python3 $MK sun.json sun.mp4 short en > sunmk.log 2>&1; }
for i in 0 1 2 3 4 5 6 7; do j out/sunw_$i 1920:1080; done
/home/user/ltx/venv/bin/python /home/user/kinarakasari/ops/video/ai.py ai.json wide > ai.log 2>&1; tail -1 ai.log
for n in street harbor wheat forest steam green power storm impact ash sunrise; do [ -s clips/ai_$n.mp4 ] || ffmpeg -v error -y -i clips/s_$n.mp4 -an -vf "setpts=2.6*PTS,minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:.5" -c:v libx264 -crf 15 clips/ai_$n.mp4; done
for f in snowroad_w snowhills_w apple_w cow_w; do rm -f clips/$f.mp4; ffmpeg -v error -y -i /home/user/kinarakasari/ops/video/clips/$f.mp4 -an -vf "setpts=2.6*PTS,minterpolate=fps=25:mi_mode=mci" -c:v libx264 -crf 15 clips/$f.mp4; done

# TikTok cut again: scenes with labels at the sides are shown wider
cd /home/user/blend/clips; for k in 1 7 9 10 12 18 20 21 23 24; do ffmpeg -v error -y -i yeti_$k.mp4 -filter_complex "[0]crop=1660:1080,split[a][b];[b]scale=270:270,boxblur=12,scale=1920:1920,crop=1080:1920,eq=brightness=-.12[c];[a]scale=1080:-2[a2];[c][a2]overlay=0:(H-h)/2" -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p yeti_${k}s.mp4; done
cd /home/user/kinarakasari/ops/posts/2027-01-04; rm yeti_v.mp4; TMPD=/home/user/blend python3 ../../video/mkvideo.py yeti_v.json yeti_v.mp4 short ne 2>&1 | tail -1
ffmpeg -v error -y -i yeti_v.mp4 -vf "fps=1/9,scale=200:-1,tile=12x2" -frames:v 1 /tmp/claude-0/s/459946363532/scratchpad/s_yeti_v.jpg

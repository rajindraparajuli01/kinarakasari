# sh gp.sh <film> [fps] : draws the missing frames, puts sound and words on them -> <film>.mp4
cd /home/user/blend; n=$1; F=${2:-25}; /home/user/bpyenv/bin/python $n.py 67 ${3:-8} all 0 1 > $n.log 2>&1; tail -1 $n.log
python3 - $n $F <<'P'
import json,sys,subprocess
n,F=sys.argv[1:]; T=json.load(open(n+'_t.json')); a=['ffmpeg','-v','error','-y','-framerate',F,'-i',f'out/{n}/%04d.jpg','-i',n+'.wav']; f='[0]scale=1080:1920:flags=lanczos,unsharp=5:5:.4[v0]'
for i,(s,e) in enumerate(T): a+=['-i',f'{n}_t{i}.png']; f+=f";[v{i}][{i+2}]overlay=enable='between(t,{s},{e})'[v{i+1}]"
subprocess.run(a+['-filter_complex',f+f';[v{len(T)}]format=yuv420p[v]','-map','[v]','-map','1:a','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:v','libx264','-crf','17','-preset','slow','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',n+'.mp4'],check=True)
P
ls -la $n.mp4; date -u

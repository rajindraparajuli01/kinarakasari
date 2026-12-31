# voice -> lengths -> pictures (long, then tall). Restart any time: finished frames and clips are kept.
cd /home/user/blend; while pgrep -f 'gp.sh ' >/dev/null; do sleep 20; done; O=/home/user/kinarakasari/ops; D=$O/posts/2027-01-02
/home/user/zvenv/bin/python $O/video/clone.py ne mach_say.json 2>&1 | grep -E "spoke|unclear"; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
python3 - <<'P' || exit 1
import json,hashlib,subprocess
L={}
for k,n in (('w','mach'),('t','machreel')):
    L[k]={}
    for s in json.load(open(f'/home/user/kinarakasari/ops/posts/2027-01-02/{n}.json'))['scenes']:
        f='/home/user/voices/cache/'+hashlib.sha1(('ngo2|ne|'+s['text']).encode()).hexdigest()+'.wav'; q=__import__('re').search(r'_(\d+)t?\.mp4',s['img'][0])[1]; L[k][q]=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout)+.6,2)
json.dump(L,open('mach_len.json','w')); print(L,sum(L['w'].values()),sum(L['t'].values()))
P
one(){ s=$1; T=$2; [ -s clips/mach_$s$T.mp4 ] && return; WH=$3 /home/user/bpyenv/bin/python mach.py $s 67 8 > mach.log 2>&1 || { grep Error mach.log; return; }
 ffmpeg -v error -y -framerate 8 -i out/mach_$s$T/%04d.jpg -vf "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=${3/x/:}:flags=lanczos,unsharp=5:5:.4" -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p clips/mach_$s$T.mp4; echo "shot $s$T $(date -u +%T)"; }
for s in $(seq 0 25); do one $s "" 1920x1080; done
for s in 17 15 16 18 19 22 0; do one $s t 1080x1920; done

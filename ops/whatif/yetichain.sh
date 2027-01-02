# voice -> lengths -> pictures (wide, then tall) with /home/user/kg/story.js. Restart any time: finished clips are kept.
while pgrep -f clone.py >/dev/null; do sleep 5; done; cd /home/user/blend; O=/home/user/kinarakasari/ops
/home/user/zvenv/bin/python $O/video/clone.py ne yeti_say.json 2>&1 | grep -E "spoke|unclear"; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
python3 - <<'P' || exit 1
import json,hashlib,subprocess,re
L={}
for k,n in (('w','yeti'),('t','yetireel')):
    L[k]={}
    for s in json.load(open(f'/home/user/kinarakasari/ops/posts/2027-01-04/{n}.json'))['scenes']:
        f='/home/user/voices/cache/'+hashlib.sha1(('ngo2|ne|'+s['text']).encode()).hexdigest()+'.wav'; q=re.search(r'_(\d+)t?\.mp4',s['img'][0])[1]; L[k][q]=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout)+.6,2)
json.dump(L,open('yeti_len.json','w')); print(sum(L['w'].values()),sum(L['t'].values()))
P
cd /home/user/kg; A=$(seq -s, 0 2 24) B=$(seq -s, 1 2 25); node story.js yeti clips 0t,$A,10t,18t,25t & node story.js yeti clips 9t,$B,17t,20t & wait

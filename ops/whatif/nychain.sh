cd /home/user/blend; O=/home/user/kinarakasari/ops; D=$O/posts/2027-01-01; J=$D/nyatareel.json
[ -s ny_say.json ] && /home/user/zvenv/bin/python $O/video/clone.py ne ny_say.json 2>&1 | grep -E "spoke|unclear"; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
python3 - <<'P' || exit 1
import json,hashlib,subprocess
d=json.load(open('/home/user/kinarakasari/ops/posts/2027-01-01/nyatareel.json')); L=[]
for s in d['scenes']:
    f='/home/user/voices/cache/'+hashlib.sha1(('ngo2|ne|'+s['text']).encode()).hexdigest()+'.wav'; L.append(round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout)+.4,2))
json.dump(L,open('nyata_len.json','w')); print(L,sum(L))
P
rm -rf out/nyata_*; for s in 0 1 2 3 4 5 6 7; do /home/user/bpyenv/bin/python nyata.py $s 60 8 > ny$s.log 2>&1
 ffmpeg -v error -y -framerate 12.5 -i out/nyata_$s/%04d.jpg -vf "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale=1080:1920:flags=lanczos,unsharp=5:5:.4" -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p clips/nyata_$s.mp4; echo "shot $s $(date -u +%T)"; done
cd $D; TMPD=/home/user/blend python3 $O/video/mkvideo.py nyatareel.json nyatareel.mp4 short ne > /home/user/blend/nymk.log 2>&1; tail -n1 /home/user/blend/nymk.log; ls -la nyatareel.mp4

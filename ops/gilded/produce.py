# Render a Gilded day from dayNN/scripts.json. usage: python3 produce.py dayNN [long|short1|short2|short3|all]
# Photos: dayNN/footage/<cat>_*.jpg (cycled per category); no photo: AI animation clips <cat>_*.mp4 (stamped); neither -> dark card. Outputs in /home/user/gilded_out/dayNN/.
import sys,json,os,glob,subprocess,itertools
H=os.path.dirname(os.path.abspath(__file__)); day=sys.argv[1]; which=sys.argv[2] if len(sys.argv)>2 else 'all'
S=json.load(open(f'{H}/{day}/scripts.json')); OUT=f'/home/user/gilded_out/{day}'; os.makedirs(OUT,exist_ok=True)
pics={}; cred={}
for f in sorted(glob.glob(f'{OUT}/footage/*_*.jpg')+glob.glob(f'{OUT}/footage/*_*.mp4')):
    c=os.path.basename(f).split('_')[0]; pics.setdefault(c,[]).append(f)
for l in open(f'{OUT}/footage/credits.txt') if os.path.exists(f'{OUT}/footage/credits.txt') else []:
    fn,rest=l.split(':',1); a=rest.split(' by ')[-1].split(', via')[0]; cred[fn.strip()]=a.strip()
cyc={c:itertools.cycle(v) for c,v in pics.items()}
for k in (['long','short1','short2','short3'] if which=='all' else [which]):
    if os.path.exists(f'{OUT}/{k}.mp4'): print('exists',k); continue
    sc=[]
    for s in S[k]:
        s=dict(s); c=s.pop('cat','card')
        if c in cyc: f=next(cyc[c]); s['img']=f; s['stamp']='AI animation' if f.endswith('.mp4') else cred.get(os.path.basename(f),'Wikimedia Commons')
        if s.get('big') is None: s.pop('big',None)
        sc.append(s)
    if k=='long': sc.insert(next((i for i,x in enumerate(sc) if x['text'].startswith('This is Day')),4),{'bumper':'intro'})   # after the cold-open hook
    sc.append({'bumper':'outro'})
    json.dump({'brand':'gilded','label':'THE GILDED HOURGLASS','scenes':sc},open(f'{OUT}/{k}.json','w'),indent=1)
    env=dict(os.environ,TMPD=OUT,LS='1.30' if k=='long' else '1.12')
    subprocess.run(['python3',f'{H}/../video/mkvideo.py',f'{OUT}/{k}.json',f'{OUT}/{k}.tmp.mp4','long' if k=='long' else 'short','en'],env=env,check=True)
    os.rename(f'{OUT}/{k}.tmp.mp4',f'{OUT}/{k}.mp4'); print('rendered',k)

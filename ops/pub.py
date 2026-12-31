# Publish one Kina post everywhere. usage: python3 pub.py <dir>/<name> "<kina FB comment>" "<second page comment>" "<IG comment>"
# needs <name>.json spec, <name>_cap.txt; renders with kpost.py, posts FB feed + story, engagement, queues IG (feed + story) and flushes the IG queue.
import sys,json,subprocess,os,time,re
D=os.path.dirname(os.path.abspath(__file__)); P,KC,XC,IC=sys.argv[1:5]; name=os.path.basename(P); sys.path.insert(0,D); import fb,ig
sh=lambda *a: subprocess.run(['python3',*a],capture_output=True,text=True).stdout.strip()
subprocess.run(['python3',f'{D}/kpost.py',name+'.json',name],cwd=os.path.dirname(P) or '.',check=True)   # photo paths are relative to the post's folder; stop here rather than post an old picture
cap=open(P+'_cap.txt').read(); t=fb.token(); pid=None
for k in range(6):   # Facebook can post the photo and lose the reply, so look for it before every try
    try:
        pid=fb.posted(cap,t)
        if pid and k==0: sys.exit(f'already on Facebook: {pid}, nothing done')
        if not pid: o=sh(f'{D}/fb.py','photonow',P+'.jpg',P+'_cap.txt'); print(o[:120]); m=re.search(r'posted (\d+_\d+)',o); pid=m and m[1]
    except Exception as e: print(e)
    if pid: break
    time.sleep(60)
if not pid: sys.exit('Facebook post failed')
st=sh(f'{D}/fb.py','story',P+'_story.jpg'); print(st[:100]); su=re.search(r'https://\S+',st); print(sh(f'{D}/fb.py','like',pid)); print(sh(f'{D}/fb.py','comment',pid,KC)[:80]); print(sh(f'{D}/fb.py','xengage',pid,XC)[:160])
url=sh(f'{D}/fb.py','imgurl',pid)
ig.add(dict(name=name,kind='photo',url=url,caption=cap,ig_comment=IC,story=su and su[0]))
L=f'{D}/state/engagement_log.json'; d=json.load(open(L)) if os.path.exists(L) else {'fb':{},'ig':{},'yt':{}}; d['fb'][pid]={'like':1,'comment':1,'x':1,'name':name,'at':int(time.time())}; json.dump(d,open(L,'w'),ensure_ascii=False,indent=1)
ig.flush()

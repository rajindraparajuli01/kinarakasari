# Self-check with faked platforms, nothing is posted. usage: python3 test_posting.py
import sys,os,json,tempfile,threading,time,types,subprocess
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); T=tempfile.mkdtemp(); import fb,yt,ig
real_sleep=time.sleep; time.sleep=lambda s:None
# Instagram: an item added while a flush is running must survive, and the queue file must stay readable
ig.Q=T+'/q.json'; ig.recent_caps=lambda:{}; ig.stories=lambda:set(); ig.comment=lambda *a:'c'
item=lambda n:dict(name=n,kind='photo',url='u',caption=n); ig.add(item('A')); th=threading.Thread(target=lambda:ig.add(item('B')))
def slow(*a,**k): th.start(); real_sleep(.5); return 'm'
ig.publish=slow; ig.flush(); th.join(); assert [e['name'] for e in ig.load()['queue']]==['B'],ig.load()
# Facebook photo: the post works but the reply is lost, so it must be sent once; a second run must send nothing
live=[]; P=T+'/x'; open(P+'_cap.txt','w').write('caption one'); real=subprocess.run
def fake(a,**k):
    c=a[2] if len(a)>2 else ''
    if c=='photonow': live.append({'id':'1_2','message':'caption one'})
    return types.SimpleNamespace(stdout='',returncode=0)
fb.token=lambda:'t'; fb.get=lambda *a,**k:{'data':list(live)}; subprocess.run=fake; ig.flush=lambda:None; real_open=open
import builtins; builtins.open=lambda f,*a,**k: real_open(T+'/log.json' if str(f).endswith('engagement_log.json') else f,*a,**k)
src=real_open(D+'/pub.py').read().replace("f'{D}/state/engagement_log.json'","T_LOG"); sys.argv=['pub.py',P,'a','b','c']; g=lambda:{'__file__':D+'/pub.py','__name__':'x','T_LOG':T+'/log.json'}
exec(src,g()); assert len(live)==1
try: exec(src,g()); assert 0
except SystemExit: pass
assert len(live)==1; subprocess.run=real; builtins.open=real_open
# lookup without an answer must stop, never count as "not posted"
fb.get=lambda *a,**k:{'error':'x'}
try: fb.posted('caption one','t'); raise SystemExit('lookup error was ignored')
except Exception: pass
# reel.py: earlier uploads are found again, big files are shrunk
r=real_open(D+'/reel.py').read(); r=r[:r.index("\nfor ")] if "\nfor " in r else r
real_open(P+'.mp4','w').close(); real_open(P+'_yt.json','w').write('{"title":"title one"}'); sys.argv=['reel.py',P,'a','b']; m={'__file__':D+'/reel.py','__name__':'x'}; exec(r,m)
sent=[]; m['fb'].get=lambda *a,**k:{'data':[{'id':'9','description':'caption one'}]}; m['fb'].post=lambda *a,**k:sent.append(1); m['facebook'](); m['facebook_long']()
m['yt_posted']=lambda t:'v1'; yt.resumable=lambda *a:sent.append(1); m['subprocess']=types.SimpleNamespace(run=lambda *a,**k:None); m['youtube']()
m['tt_posted']=lambda:'p1'; m['tt_send']=lambda b:sent.append(1); m['tiktok_draft']=lambda:sent.append(1); m['buffer']=lambda *a,**k:{'post':{'status':'sent','externalLink':'l'}}; m['tiktok']()
assert not sent and m['st']=={'facebook':'9','youtube':'v1','tiktok':'p1'},(sent,m['st'])
m['buffer']=lambda *a,**k:{'post':{'assets':[{'source':'https://s/x','thumbnail':''}]}}; m['ig'].add=lambda e:sent.append(e); m['seconds']=lambda:66; m['instagram'](); assert 'story' not in sent.pop(); m['seconds']=lambda:40; m['instagram'](); assert sent.pop()['story'].endswith('.mp4') and m['st']['instagram']=='queued'
# long bulletin with publishAt: YouTube goes up private + planned, everything else waits for the time and then runs once
def plan(sec): real_open(P+'_yt.json','w').write(json.dumps({'title':'title two','publishAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime(time.time()+sec))}))
loop=real_open(D+'/reel.py').read(); loop=loop[loop.index("\nfor "):]; ran=[]; metas=[]; os.path.exists(P+'_pub.json') and os.remove(P+'_pub.json'); m['st'].clear(); m['LONG']=True; real_open(P+'_thumb.jpg','w').close()
m['yt_posted']=lambda t:None; yt.resumable=lambda ch,ep,meta,*a:(meta and metas.append(meta)) or {'id':'v2','items':[1]}
for k,f in (('facebook','facebook_long'),('tiktok','tiktok'),('engaged','long_engage'),('yt_engaged','yt_long_engage')): m[f]=lambda k=k:(ran.append(k),m['save'](k,1))
plan(5400); exec(loop,m); assert metas[0]['status']['privacyStatus']=='private' and 'publishAt' in metas[0]['status'] and 'publishAt' not in metas[0]['snippet'] and not ran,(metas,ran)
plan(-5); exec(loop,m); exec(loop,m); assert ran==['yt_engaged','facebook','tiktok','engaged'] and len(metas)==1,(ran,metas); m['LONG']=False
exec(r[r.index('def seconds'):r.index('def shrink')],m); m['subprocess']=subprocess; subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','testsrc2=s=1080x1920:r=25:d=6','-f','lavfi','-i','sine=d=6','-b:v','12M',P+'.mp4'],check=True)
assert os.path.getsize(P+'.mp4')>3_000_000 and os.path.getsize(m['shrink'](3_000_000))<=3_000_000
print('all posting checks passed')

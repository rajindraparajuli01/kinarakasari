# Instagram via Composio (ca_AVXA6jgHej3K). Images (not videos: Instagram rejects fbcdn video) are hosted by Facebook (fbcdn URL of the FB post/photo), since free file hosts are down.
# usage: python3 ig.py post <image_url> <caption_file> | story <image_url> | reel <video_url> <caption_file> | comment <media_id> "text" | flush
import sys,json,subprocess,time,os,fcntl,contextlib
B='https://backend.composio.dev/api/v3'; IG='ca_AVXA6jgHej3K'; D=os.path.dirname(os.path.abspath(__file__)); Q=f'{D}/state/ig_queue.json'
def run(tool,args):
    out=subprocess.run(['curl','-s','-m','300','-X','POST',f'{B}/tools/execute/{tool}','-H','Content-Type: application/json','-d',json.dumps({'connected_account_id':IG,'user_id':'kinarakasari','arguments':args})],capture_output=True,text=True).stdout
    try: return json.loads(out)
    except Exception: return {'raw':out[:300]}
def gid(r):
    d=r.get('data') or {}; d=d.get('response_data',d) if isinstance(d,dict) else d
    return (d or {}).get('id') if isinstance(d,dict) else None
def me():
    r=run('INSTAGRAM_GET_USER_INFO',{'ig_user_id':'me'}); return gid(r)
def publish(url,cap=None,kind='photo',cover=None):
    u=me(); a={'ig_user_id':u}
    if kind=='story': a.update(media_type='STORIES',**({'video_url':url} if url.endswith('.mp4') else {'image_url':url}))
    elif kind=='reel': a.update(video_url=url,media_type='REELS',caption=cap,**({'cover_url':cover} if cover else {}))
    else: a.update(image_url=url,caption=cap)
    cid=gid(run('INSTAGRAM_CREATE_MEDIA_CONTAINER',a))
    if not cid: raise Exception('container failed')
    time.sleep(60 if kind=='reel' or url.endswith('.mp4') else 10)
    for k in range(6):
        r=run('INSTAGRAM_CREATE_POST',{'ig_user_id':u,'creation_id':cid}); mid=gid(r)
        if mid: return mid
        time.sleep(30)
    raise Exception('publish failed '+str(r)[:200])
def comment(mid,text):
    out=subprocess.run(['curl','-s','-m','60','-X','POST',f'{B}/tools/execute/proxy','-H','Content-Type: application/json','-d',json.dumps({'connected_account_id':IG,'user_id':'kinarakasari','endpoint':f'https://graph.instagram.com/v21.0/{mid}/comments','method':'POST','parameters':[{'name':'message','value':text,'type':'query'}]})],capture_output=True,text=True).stdout
    try: return (json.loads(out).get('data') or {}).get('id')
    except Exception: return None
def load(): return json.load(open(Q)) if os.path.exists(Q) else {'last_feed':0,'queue':[],'done':[]}
def save(s):
    os.makedirs(os.path.dirname(Q),exist_ok=True)
    with open(Q+'.tmp','w') as f: json.dump(s,f,ensure_ascii=False,indent=1)
    os.replace(Q+'.tmp',Q)
@contextlib.contextmanager
def lock():   # one process at a time may use the queue; the lock ends by itself if the process dies
    os.makedirs(os.path.dirname(Q),exist_ok=True); d=os.open(os.path.dirname(Q),os.O_RDONLY)
    try: fcntl.flock(d,fcntl.LOCK_EX); yield
    finally: os.close(d)
def add(item):
    with lock(): s=load(); s['queue'].append(item); save(s)
def recent_caps():
    # captions (first 60 chars) of the latest Instagram posts, to never post the same item twice
    try:
        u=me(); req={'connected_account_id':IG,'user_id':'kinarakasari','endpoint':f'https://graph.instagram.com/v21.0/{u}/media?fields=id,caption&limit=25','method':'GET'}
        r=json.loads(subprocess.run(['curl','-s','-m','60','-X','POST',f'{B}/tools/execute/proxy','-H','Content-Type: application/json','-d',json.dumps(req)],capture_output=True,text=True).stdout)
        return {(m.get('caption') or '')[:60]:m['id'] for m in r.get('data',{}).get('data',[])}
    except Exception as ex: print('recent check failed',ex); return {}
def stories():
    r=json.loads(subprocess.run(['curl','-s','-m','60','-X','POST',f'{B}/tools/execute/proxy','-H','Content-Type: application/json','-d',json.dumps({'connected_account_id':IG,'user_id':'kinarakasari','endpoint':'https://graph.instagram.com/v21.0/me/stories?fields=id','method':'GET'})],capture_output=True,text=True).stdout)
    return {m['id'] for m in r['data']['data']}
def flush():
    with lock(): _flush()
def _flush():
    _q=json.load(open(Q)) if os.path.exists(Q) else {}
    if _q.get('hold_until',0)>time.time(): print('IG on hold (Instagram blocked actions) until',time.strftime('%d %b %H:%M UTC',time.gmtime(_q['hold_until']))); return
    s=load(); now=time.time(); fed=False
    recent=recent_caps(); q=list(s['queue'])
    def done(e,mid,c):
        s['done'].append(dict(name=e['name'],kind=e['kind'],media_id=mid,comment=c,at=int(time.time()))); s['queue'].remove(e)
        if e.get('story'): st=dict(name=e['name'],kind='story',url=e['story']); s['queue'].append(st); q.append(st)   # the same item goes to the story right after the feed
    for e in q:
        if e['kind']!='story' and (fed or now-s['last_feed']<46*60): continue
        if e['kind']!='story' and (e.get('caption') or '')[:60] in recent:
            mid=recent[(e.get('caption') or '')[:60]]; c=comment(mid,e['ig_comment']) if e.get('ig_comment') and not e.get('commented') else None
            print('IG already posted',e['name'],'comment',c); done(e,mid,c); save(s); continue
        if e['kind']!='story': fed=True; s['last_feed']=time.time(); save(s)   # one feed post per run, slot used even if the call errors
        before=None
        try:
            before=stories() if e['kind']=='story' else None
            mid=publish(e['url'],e.get('caption'),e['kind'],e.get('cover'))
            if e['kind']!='story':
                s['last_feed']=time.time(); c=comment(mid,e['ig_comment']) if e.get('ig_comment') else None
            else: c=None
            done(e,mid,c); print('IG',e['name'],e['kind'],mid,'comment',c)
        except Exception as ex:
            time.sleep(20); mid=recent_caps().get((e.get('caption') or '')[:60]) if e['kind']!='story' else next(iter(stories()-before),None) if before is not None else None
            if mid:   # Instagram often reports an error although the post was created
                c=comment(mid,e['ig_comment']) if e.get('ig_comment') else None
                done(e,mid,c); print('IG',e['name'],mid,'(posted despite error) comment',c)
            else: e['tries']=e.get('tries',0)+1; print('IG fail',e['name'],ex)
        if e.get('tries',0)>=4 and e in s['queue']: s['queue'].remove(e)
        save(s)
    print('queue left',[(e['name'],e['kind']) for e in s['queue']], 'next feed in',max(0,int(46*60-(time.time()-s['last_feed']))//60),'min')
if __name__=='__main__':
    c=sys.argv[1]
    if c=='flush': flush()
    elif c=='comment': print(comment(sys.argv[2],sys.argv[3]))
    elif c=='post': print(publish(sys.argv[2],open(sys.argv[3]).read()))
    elif c=='story': print(publish(sys.argv[2],kind='story'))

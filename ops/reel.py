# Publish one Kina Reel everywhere. usage: python3 reel.py <dir>/<name> "<comment>" "<2nd page comment>" [long]
# "long" = the daily explainer: YouTube gets <name>.mp4 (wide) with <name>_thumb.jpg, Facebook and TikTok get <name>_v.mp4 (the same video rendered tall); no stories and no Instagram.
# needs <name>.mp4, <name>_cap.txt and <name>_yt.json {title,description,tags}. YouTube Short (public) -> Facebook Reel -> Instagram Reel (queued, video hosted on qu.ax) -> TikTok (public via Buffer, inbox draft if that fails).
# Progress is saved in <name>_pub.json, so a re-run continues and never posts twice.
import sys,json,os,subprocess,time,base64
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import yt,fb,ig
P,C,XC=sys.argv[1:4]; LONG=sys.argv[4:]==['long']; name=os.path.basename(P); mp4=P+('_v.mp4' if LONG else '.mp4'); cap=open(P+'_cap.txt').read(); SF=P+'_pub.json'
st=json.load(open(SF)) if os.path.exists(SF) else {}
BUF_ORG,BUF_TIKTOK='6b2fa74ea5ce6d526cb95c32','6b2fa7b601be4a856c0684c0'
def save(k,v): st[k]=v; json.dump(st,open(SF,'w')); print(k,v,flush=True)
def curl(*a): return json.loads(subprocess.run(['curl','-s','-m','600',*a],capture_output=True).stdout or b'{}')
def youtube():
    m=json.load(open(P+'_yt.json'))
    v=yt.resumable('kina',f'{yt.G}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',{'snippet':{**m,'categoryId':'25','defaultLanguage':'ne','defaultAudioLanguage':'ne'},'status':{'privacyStatus':'public','selfDeclaredMadeForKids':False,'containsSyntheticMedia':True}},P+'.mp4','video/mp4')
    if not v.get('id'): raise Exception(json.dumps(v)[:300])
    save('youtube',v['id'])
    if LONG and not os.path.exists(P+'_thumb.jpg'): subprocess.run(['ffmpeg','-v','error','-y','-ss','1.2','-i',P+'.mp4','-frames:v','1','-vf','scale=1280:720','-q:v','2',P+'_thumb.jpg'],check=True)
    if LONG: print('thumbnail',bool(yt.resumable('kina',f"{yt.G}/upload/youtube/v3/thumbnails/set?videoId={v['id']}&uploadType=resumable",{},P+'_thumb.jpg','image/jpeg').get('items')),flush=True)
    subprocess.run(['python3',f'{D}/yt.py','like','kina',v['id']]); subprocess.run(['python3',f'{D}/yt.py','comment','kina',v['id'],C])
def facebook():
    t=fb.token(); s=fb.post(f'{fb.PAGE}/video_reels',t,data={'upload_phase':'start'}); vid=s.get('video_id')
    if not vid: raise Exception(json.dumps(s)[:300])
    u=curl('-X','POST',s['upload_url'],'-H',f'Authorization: OAuth {t}','-H','offset: 0','-H',f'file_size: {os.path.getsize(mp4)}','--data-binary',f'@{mp4}')
    f=fb.post(f'{fb.PAGE}/video_reels',t,data={'upload_phase':'finish','video_id':vid,'video_state':'PUBLISHED','description':cap})
    if not (u.get('success') and f.get('success')): raise Exception(json.dumps([u,f])[:300])
    save('facebook',vid)
    subprocess.run(['python3',f'{D}/fb.py','videostory',mp4])
def facebook_long():
    t=fb.token(); m=json.load(open(P+'_yt.json')); v=fb.post(f'{fb.PAGE}/videos',t,{'source':mp4},{'title':m['title'],'description':cap})
    if not v.get('id'): raise Exception(json.dumps(v)[:300])
    save('facebook',v['id'])
def engage(pid):
    for a in (['like',pid],['comment',pid,C],['xengage',pid,XC]): subprocess.run(['python3',f'{D}/fb.py',*a])
def fb_wait():
    t=fb.token(); vid=st['facebook']
    for k in range(40):
        i=fb.get(vid,t,fields='source,status,post_id')
        if i.get('source') and (i.get('status') or {}).get('video_status')=='ready': return f"{fb.PAGE}_{i['post_id']}" if i.get('post_id') else vid
        time.sleep(15)
    raise Exception('Facebook still processing')
def long_engage(): engage(fb_wait()); save('engaged',True)
def fb_engage():
    pid=fb_wait()
    # Instagram rejects Facebook's video links (status ERROR), so it gets the original file from a free host (link lasts ~30 days)
    h=curl('-m','300','-F',f'files[]=@{mp4}','https://qu.ax/upload.php')
    if not h.get('files'): raise Exception('qu.ax upload failed '+str(h)[:200])
    # cover = the hook, which now opens the video
    subprocess.run(['ffmpeg','-v','error','-y','-ss','1.2','-i',mp4,'-frames:v','1','-q:v','2',P+'_cover.jpg'],check=True); c=curl('-m','120','-F',f'files[]=@{P}_cover.jpg','https://qu.ax/upload.php')
    cover=f"https://qu.ax/x/{c['files'][0]['file_name']}.jpg" if c.get('files') else None
    s=ig.load(); s['queue'].append(dict(name=name+'_reel',cover=cover,kind='reel',url=f"https://qu.ax/x/{h['files'][0]['file_name']}.mp4",caption=cap,ig_comment=C,story=f"https://qu.ax/x/{h['files'][0]['file_name']}.mp4")); ig.save(s); save('instagram','queued')
    engage(pid)
def buffer(query,**v):
    r=curl('-X','POST','https://api.buffer.com','-H','Content-Type: application/json','-d',json.dumps({'query':query,'variables':v}))
    if r.get('errors') or not r.get('data'): raise Exception('Buffer '+json.dumps(r)[:300])
    return r['data']
def tiktok():
    # public post through Buffer (free plan; the key is a network secret on the cloud environment). If Buffer fails, the video goes to the TikTok inbox as a draft.
    n=os.path.getsize(mp4); b64=lambda x: base64.b64encode(x.encode()).decode()
    try:
        u=curl('-X','POST','https://uploads.buffer.com/uploads','-H','Tus-Resumable: 1.0.0','-H','Content-Type: application/offset+octet-stream','-H',f'Upload-Length: {n}','-H',f"Upload-Metadata: filename {b64(name+'.mp4')},organizationId {b64(BUF_ORG)}",'--data-binary',f'@{mp4}')
        if not u.get('id'): raise Exception('Buffer upload '+json.dumps(u)[:300])
        for k in range(20):
            p=buffer('mutation($i:CreatePostInput!){createPost(input:$i){... on PostActionSuccess{post{id}} ... on MutationError{message}}}',i={'text':cap[:2200],'channelId':BUF_TIKTOK,'schedulingType':'automatic','mode':'shareNow','needsApproval':False,'assets':[{'video':{'id':u['id'],'metadata':{'thumbnailOffset':1200}}}],'metadata':{'tiktok':{'isAiGenerated':True}}})['createPost']
            if p.get('post') or 'ready' not in p.get('message','') and 'process' not in p.get('message',''): break
            time.sleep(10)
        if not p.get('post'): raise Exception('Buffer post '+json.dumps(p)[:300])
        pid=p['post']['id']; save('tiktok',pid)
    except Exception as e: print('Buffer failed, sending a draft instead:',e,flush=True); return tiktok_draft(n)
    for k in range(40):
        q=buffer('query($i:PostInput!){post(input:$i){status externalLink error{message}}}',i={'id':pid})['post']
        if q['status']=='sent': print('TikTok public',q['externalLink'],flush=True); return
        if q['status']=='error': print('TikTok refused it:',q['error'],'- sending a draft instead',flush=True); return tiktok_draft(n)
        time.sleep(10)
    print('TikTok still sending, check post',pid,flush=True)
def tiktok_draft(n):
    r=curl('-X','POST',f'{yt.B}/tools/execute/proxy','-H','Content-Type: application/json','-d',json.dumps({'connected_account_id':'ca_A2PGEBaBQmHA','user_id':'kinarakasari','method':'POST','endpoint':'https://open.tiktokapis.com/v2/post/publish/inbox/video/init/','body':{'source_info':{'source':'FILE_UPLOAD','video_size':n,'chunk_size':n,'total_chunk_count':1}}}))
    d=(r.get('data') or {}); d=d.get('data') or d
    if not d.get('upload_url'): raise Exception(json.dumps(r)[:300])
    c=subprocess.run(['curl','-s','-m','600','-o','/dev/null','-w','%{http_code}','-X','PUT',d['upload_url'],'-H','Content-Type: video/mp4','-H',f'Content-Range: bytes 0-{n-1}/{n}','--data-binary',f'@{mp4}'],capture_output=True,text=True).stdout
    if c not in ('200','201'): raise Exception('TikTok upload HTTP '+c)
    save('tiktok',d.get('publish_id')); print('TikTok DRAFT in the inbox')
for k,f in (('youtube',youtube),('facebook',facebook_long),('engaged',long_engage),('tiktok',tiktok)) if LONG else (('youtube',youtube),('facebook',facebook),('instagram',fb_engage),('tiktok',tiktok)):
    if st.get(k): continue
    try: f()
    except (Exception,SystemExit) as e: print('FAILED',k,e,flush=True)
if not LONG: ig.flush()

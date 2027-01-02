# Publish one Kina Reel everywhere. usage: python3 reel.py <dir>/<name> "<comment>" "<2nd page comment>" [long]
# "long" = the daily bulletin: YouTube and Facebook get <name>.mp4 (wide, <name>_thumb.jpg on YouTube), TikTok gets <name>_v.mp4 (a tall cut of the top stories, under 10 min); no stories and no Instagram.
#   "publishAt" (UTC, 2026-12-27T13:45:00Z) in <name>_yt.json: YouTube is uploaded now and goes public by itself at that time; run the same command again from 15 min before it, and the rest waits for that time.
# needs <name>.mp4, <name>_cap.txt and <name>_yt.json {title,description,tags}. YouTube Short (public) -> Facebook Reel -> TikTok (public via Buffer, inbox draft if that fails) -> Instagram Reel (queued; it uses the copy in Buffer).
# <name>_cover.jpg (cover.py) = the Reel's thumbnail on YouTube, Facebook and Instagram; on TikTok it is the last 0.2 s of the video, because TikTok only takes a frame.
# Progress is saved in <name>_pub.json, so a re-run continues and never posts twice.
import sys,json,os,subprocess,time,base64,datetime
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import yt,fb,ig
P,C,XC=sys.argv[1:4]; LONG=sys.argv[4:]==['long']; name=os.path.basename(P); mp4=P+('_v.mp4' if LONG else '.mp4'); cap=open(P+'_cap.txt').read(); SF=P+'_pub.json'; COVER=P+'_cover.jpg'
if __name__=='__main__' and not LONG and not os.path.exists(COVER): sys.exit('make the cover first: python3 cover.py ... '+COVER)
st=json.load(open(SF)) if os.path.exists(SF) else {}
M=json.load(open(P+'_yt.json')); AI=M.pop('ai',False); TT_AI=M.pop('tt_ai',True); NOYT=M.pop('noyt',False)   # ai: realistic AI scenes (YouTube's switch; not needed for plain animation or a clone of one's own voice). tt_ai: TikTok wants its switch for a cloned voice, not for a simulation. noyt: an English-channel video that is only shared here
BUF_ORG,BUF_TIKTOK='6b2fa74ea5ce6d526cb95c32','6b2fa7b601be4a856c0684c0'
def save(k,v): st[k]=v; json.dump(st,open(SF,'w')); print(k,v,flush=True)
def curl(*a): return json.loads(subprocess.run(['curl','-s','-m','600',*a],capture_output=True).stdout or b'{}')
def yt_posted(title):   # an upload can succeed and lose its reply, so every step first looks for its own earlier upload
    c=yt.data(yt.proxy('kina','GET',f'{yt.G}/youtube/v3/channels?part=contentDetails&mine=true'))['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    return next((x['snippet']['resourceId']['videoId'] for x in yt.data(yt.proxy('kina','GET',f'{yt.G}/youtube/v3/playlistItems?part=snippet&playlistId={c}&maxResults=15'))['items'] if fb.key(x['snippet']['title'])==fb.key(title)),None)
def wait():   # seconds until the planned time
    a=json.load(open(P+'_yt.json')).get('publishAt'); return datetime.datetime.fromisoformat(a.replace('Z','+00:00')).timestamp()-time.time() if a else 0
def youtube():
    m=dict(M); at=m.pop('publishAt',None); v={'id':yt_posted(m['title'])}
    if not v['id']: v=yt.resumable('kina',f'{yt.G}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',{'snippet':{**m,'categoryId':'27','defaultLanguage':'ne','defaultAudioLanguage':'ne'},'status':{**({'privacyStatus':'private','publishAt':at} if wait()>60 else {'privacyStatus':'public'}),'selfDeclaredMadeForKids':False,'containsSyntheticMedia':AI}},P+'.mp4','video/mp4')
    if not v.get('id'): raise Exception(json.dumps(v)[:300])
    save('youtube',v['id'])
    if LONG and not os.path.exists(P+'_thumb.jpg'): subprocess.run(['ffmpeg','-v','error','-y','-ss','1.2','-i',P+'.mp4','-frames:v','1','-vf','scale=1280:720','-q:v','2',P+'_thumb.jpg'],check=True)
    th=P+'_thumb.jpg' if LONG else COVER
    if os.path.exists(th): print('thumbnail',bool(yt.resumable('kina',f"{yt.G}/upload/youtube/v3/thumbnails/set?videoId={v['id']}&uploadType=resumable",{},th,'image/jpeg').get('items')),flush=True)
    if not LONG: yt_engage()
def yt_engage():
    for a in (['like','kina',st['youtube']],['comment','kina',st['youtube'],C]): subprocess.run(['python3',f'{D}/yt.py',*a])
def yt_long_engage(): yt_engage(); save('yt_engaged',True)
def facebook():
    t=fb.token(); vid=fb.posted(cap,t,'videos')
    if vid: save('facebook',vid); return
    s=fb.post(f'{fb.PAGE}/video_reels',t,data={'upload_phase':'start'}); vid=s.get('video_id')
    if not vid: raise Exception(json.dumps(s)[:300])
    u=curl('-X','POST',s['upload_url'],'-H',f'Authorization: OAuth {t}','-H','offset: 0','-H',f'file_size: {os.path.getsize(mp4)}','--data-binary',f'@{mp4}')
    f=fb.post(f'{fb.PAGE}/video_reels',t,data={'upload_phase':'finish','video_id':vid,'video_state':'PUBLISHED','description':cap})
    if not (u.get('success') and f.get('success')): raise Exception(json.dumps([u,f])[:300])
    save('facebook',vid)
    if os.path.exists(COVER): print('Facebook cover',fb.post(f'{vid}/thumbnails',t,{'source':COVER},{'is_preferred':'true'}).get('success'),flush=True)
    subprocess.run(['python3',f'{D}/fb.py','videostory',mp4])
def fb_chunks(t,path,title):   # one 580 MB request got no answer (27 Dec), so long videos go up in parts of the size Facebook asks for
    e=f'{fb.PAGE}/videos'; r=s=fb.post(e,t,data={'upload_phase':'start','file_size':os.path.getsize(path)}); part=P+'_part.bin'
    with open(path,'rb') as f:
        while r.get('start_offset')!=r.get('end_offset'):
            a,b=int(r['start_offset']),int(r['end_offset']); f.seek(a); open(part,'wb').write(f.read(b-a))
            for k in range(4):
                r=fb.post(e,t,{'video_file_chunk':part},{'upload_phase':'transfer','upload_session_id':s['upload_session_id'],'start_offset':a})
                if 'start_offset' in r: break
                time.sleep(10)
            else: raise Exception('chunk '+json.dumps(r)[:300])
    if 'upload_session_id' not in s: raise Exception(json.dumps(s)[:300])
    os.remove(part); r=fb.post(e,t,data={'upload_phase':'finish','upload_session_id':s['upload_session_id'],'title':title,'description':cap})
    if not r.get('success'): raise Exception(json.dumps(r)[:300])
    return s['video_id']
def facebook_long():
    t=fb.token(); m=json.load(open(P+'_yt.json')); v={'id':fb.posted(cap,t,'videos')}
    if not v['id']: v={'id':fb_chunks(t,P+'.mp4',m['title'])}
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
def instagram():   # Instagram fetches the file from a public link: Facebook's links are refused, so it takes the copy in our Buffer account ("?f=.mp4" only tells ig.py that it is a video)
    a=buffer('query($i:PostInput!){post(input:$i){assets{source thumbnail}}}',i={'id':st['tiktok']})['post']['assets'][0]; u=a['source']+'?f=.mp4'
    ig.add(dict(name=name+'_reel',cover=cover_url() or a['thumbnail'] or None,kind='reel',url=u,caption=cap,ig_comment=C,**({'story':u} if seconds()<=60 else {}))); save('instagram','queued')   # Instagram stories stop at 60 s
def cover_url():   # Instagram wants a public link: an unpublished Page photo gives one
    if not os.path.exists(COVER): return None
    t=fb.token(); i=fb.post(f'{fb.PAGE}/photos',t,{'source':COVER},{'published':'false'}).get('id')
    return max(fb.get(i,t,fields='images')['images'],key=lambda x:x['width'])['source'] if i else None
def tt_cover():   # the video for TikTok with the cover as its last 0.2 s
    if LONG or not os.path.exists(COVER): return mp4,1200
    o=P+'_tt.mp4'; n=seconds()
    subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-i',COVER,'-filter_complex',f"[1]scale=1080:1920[c];[0][c]overlay=enable='gte(t,{n-.2:.2f})'",'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',o],check=True)
    return o,int(n*1000)-100
def buffer(query,**v):
    r=curl('-X','POST','https://api.buffer.com','-H','Content-Type: application/json','-d',json.dumps({'query':query,'variables':v}))
    if r.get('errors') or not r.get('data'): raise Exception('Buffer '+json.dumps(r)[:300])
    return r['data']
def tt_posted(): return next((n['node']['id'] for n in buffer('query($i:PostsInput!){posts(input:$i,first:15){edges{node{id text status}}}}',i={'organizationId':BUF_ORG,'filter':{'channelIds':[BUF_TIKTOK]}})['posts']['edges'] if n['node']['status']!='error' and fb.key(n['node']['text'])==fb.key(cap)),None)
def seconds(): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp4],capture_output=True,text=True,check=True).stdout)
def shrink(limit,mp4=mp4):   # Buffer takes 100 MB in one upload, the TikTok inbox 64 MB
    if os.path.getsize(mp4)<=limit: return mp4
    o=P+'_small.mp4'; r=int(limit*.93*8/seconds())-192000
    subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-c:v','libx264','-preset','medium','-b:v',str(r),'-maxrate',str(int(r*1.4)),'-bufsize',str(r*2),'-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True)
    if os.path.getsize(o)>limit: raise Exception('video still too big for TikTok')
    return o
def tiktok():
    # public post through Buffer (free plan; the key is a network secret on the cloud environment). If Buffer fails, the video goes to the TikTok inbox as a draft.
    b64=lambda x: base64.b64encode(x.encode()).decode()
    try:
        pid=tt_posted()
        if not pid: pid=tt_send(b64)
    except Exception as e:
        print('Buffer failed:',e,flush=True); time.sleep(15)
        pid=tt_posted()   # stops here (nothing sent twice) when Buffer cannot say whether the post exists
        if not pid: return tiktok_draft()
    save('tiktok',pid)
    for k in range(40):
        q=buffer('query($i:PostInput!){post(input:$i){status externalLink error{message}}}',i={'id':pid})['post']
        if q['status']=='sent': print('TikTok public',q['externalLink'],flush=True); return
        if q['status']=='error': print('TikTok refused it:',q['error'],'- sending a draft instead',flush=True); return tiktok_draft()
        time.sleep(10)
    print('TikTok still sending, check post',pid,flush=True)
def tt_send(b64):
    f,at=tt_cover(); f=shrink(95_000_000,f); n=os.path.getsize(f)
    u=curl('-X','POST','https://uploads.buffer.com/uploads','-H','Tus-Resumable: 1.0.0','-H','Content-Type: application/offset+octet-stream','-H',f'Upload-Length: {n}','-H',f"Upload-Metadata: filename {b64(name+'.mp4')},organizationId {b64(BUF_ORG)}",'--data-binary',f'@{f}')
    if not u.get('id'): raise Exception('Buffer upload '+json.dumps(u)[:300])
    for k in range(20):
        p=buffer('mutation($i:CreatePostInput!){createPost(input:$i){... on PostActionSuccess{post{id}} ... on MutationError{message}}}',i={'text':cap[:2200],'channelId':BUF_TIKTOK,'schedulingType':'automatic','mode':'shareNow','needsApproval':False,'assets':[{'video':{'id':u['id'],'metadata':{'thumbnailOffset':at}}}],'metadata':{'tiktok':{'isAiGenerated':TT_AI}}})['createPost']
        if p.get('post') or 'ready' not in p.get('message','') and 'process' not in p.get('message',''): break
        time.sleep(10)
    if not p.get('post'): raise Exception('Buffer post '+json.dumps(p)[:300])
    return p['post']['id']
def tiktok_draft():
    f=shrink(60_000_000); n=os.path.getsize(f)
    r=curl('-X','POST',f'{yt.B}/tools/execute/proxy','-H','Content-Type: application/json','-d',json.dumps({'connected_account_id':'ca_A2PGEBaBQmHA','user_id':'kinarakasari','method':'POST','endpoint':'https://open.tiktokapis.com/v2/post/publish/inbox/video/init/','body':{'source_info':{'source':'FILE_UPLOAD','video_size':n,'chunk_size':n,'total_chunk_count':1}}}))
    d=(r.get('data') or {}); d=d.get('data') or d
    if not d.get('upload_url'): raise Exception(json.dumps(r)[:300])
    c=subprocess.run(['curl','-s','-m','600','-o','/dev/null','-w','%{http_code}','-X','PUT',d['upload_url'],'-H','Content-Type: video/mp4','-H',f'Content-Range: bytes 0-{n-1}/{n}','--data-binary',f'@{f}'],capture_output=True,text=True).stdout
    if c not in ('200','201'): raise Exception('TikTok upload HTTP '+c)
    save('tiktok',d.get('publish_id')); print('TikTok DRAFT in the inbox')
for k,f in (('youtube',youtube),('yt_engaged',yt_long_engage),('facebook',facebook_long),('tiktok',tiktok),('engaged',long_engage)) if LONG else (('youtube',youtube),('facebook',facebook),('engaged',long_engage),('tiktok',tiktok),('instagram',instagram)):
    if st.get(k) or NOYT and k=='youtube': continue
    if LONG and k!='youtube' and wait()>0:
        if wait()>900: print('planned for later: run this again from 15 min before the time',flush=True); break
        time.sleep(wait()+120)
    try: f()
    except (Exception,SystemExit) as e: print('FAILED',k,e,flush=True)
if not LONG: ig.flush()

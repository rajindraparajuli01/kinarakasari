# Facebook Page actions for Kina Ra Kasari via Composio (proxy injects the Composio key; the Page token is fetched fresh and never printed).
# usage: python3 fb.py photonow <img> <caption_file> | story <img> | like <post_id> | comment <post_id> "text" | xengage <post_id> "text" | feed N | imgurl <post_id> | schedvideo <mp4> <unix> <caption_file> | pages
import os,sys,json,subprocess,urllib.parse as up
B='https://backend.composio.dev/api/v3'; FBCA='ca_fZ-Ae5NdQWoS'; PAGE='1541190739067748'
def pages():
    out=subprocess.run(['curl','-s','-m','60','-X','POST',f'{B}/tools/execute/FACEBOOK_GET_USER_PAGES','-H','Content-Type: application/json','-d',json.dumps({'connected_account_id':FBCA,'user_id':'kinarakasari','arguments':{}})],capture_output=True,text=True).stdout
    d=json.loads(out)['data']; d=d.get('response_data',d)
    return d['data'] if isinstance(d,dict) else d
def token(pid=PAGE):
    for p in pages():
        if p['id']==pid: return p['access_token']
def second():
    for p in pages():
        if p['id']!=PAGE: return p['id'],p['access_token']
def post(path,tok,files=None,data=None,limit=600):
    a=['curl','-s','-m',str(limit),'-X','POST',f'https://graph.facebook.com/v21.0/{path}','--form-string',f'access_token={tok}']
    for k,v in (data or {}).items(): a+=['--form-string',f'{k}={v}']
    for k,v in (files or {}).items(): a+=['-F',f'{k}=@{v}']
    return json.loads(subprocess.run(a,capture_output=True).stdout or b'{}')
def get(path,tok,**q):
    q['access_token']=tok; return json.loads(subprocess.run(['curl','-s','-m','60',f'https://graph.facebook.com/v21.0/{path}?'+up.urlencode(q)],capture_output=True).stdout or b'{}')
def imgurl(pid,tok):
    oid=get(pid,tok,fields='attachments{target{id}}')['attachments']['data'][0]['target']['id']
    return max(get(oid,tok,fields='images')['images'],key=lambda i:i['width'])['source']
key=lambda s: ' '.join((s or '').split())[:60]   # how a post is recognised: the start of its caption
def posted(cap,tok,edge='posts'):
    # id of a recent Page post ('posts') or video ('videos') with this caption, None if there is none; stops if Facebook does not answer, because then nobody knows
    f={'posts':'message','videos':'description'}[edge]; r=get(f'{PAGE}/{edge}',tok,fields=f'id,{f}',limit=15)
    if 'data' not in r: raise Exception('Facebook lookup failed '+json.dumps(r)[:200])
    return next((x['id'] for x in r['data'] if key(x.get(f))==key(cap)),None)
def video_story(mp4,tok):
    s=post(f'{PAGE}/video_stories',tok,data={'upload_phase':'start'})
    if not s.get('video_id'): return s
    subprocess.run(['curl','-s','-m','600','-X','POST',s['upload_url'],'-H',f'Authorization: OAuth {tok}','-H','offset: 0','-H',f'file_size: {os.path.getsize(mp4)}','--data-binary',f'@{mp4}'],capture_output=True)
    return post(f'{PAGE}/video_stories',tok,data={'upload_phase':'finish','video_id':s['video_id']})
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='pages': print([(p['id'],p['name']) for p in pages()]); sys.exit()
    t=token()
    if cmd=='photonow':
        r=post(f'{PAGE}/photos',t,{'source':sys.argv[2]},{'message':open(sys.argv[3]).read()}); print('posted',r.get('post_id') or r)
    elif cmd=='story':
        r=post(f'{PAGE}/photos',t,{'source':sys.argv[2]},{'published':'false'})
        r2=post(f'{PAGE}/photo_stories',t,data={'photo_id':r.get('id','')}) if r.get('id') else r
        print('story',r2.get('post_id') or r2,max(get(r['id'],t,fields='images')['images'],key=lambda i:i['width'])['source'] if r.get('id') else '')
    elif cmd=='videostory': r=video_story(sys.argv[2],t); print('videostory',r.get('post_id') or r)
    elif cmd=='like': print('like',post(f'{sys.argv[2]}/likes',t).get('success'))
    elif cmd=='comment': r=post(f'{sys.argv[2]}/comments',t,data={'message':sys.argv[3]}); print('comment',r.get('id') or r)
    elif cmd=='xengage':
        xid,xt=second(); print('xlike',post(f'{sys.argv[2]}/likes',xt).get('success'))
        r=post(f'{sys.argv[2]}/comments',xt,data={'message':sys.argv[3]}); print('xcomment',r.get('id') or r)
    elif cmd=='feed':
        for p in get(f'{PAGE}/posts',t,fields='id,created_time,message',limit=sys.argv[2] if len(sys.argv)>2 else 5).get('data',[]): print(p['id'],p['created_time'],(p.get('message') or '')[:60].replace('\n',' '))
    elif cmd=='imgurl': print(imgurl(sys.argv[2],t))
    elif cmd=='schedvideo':
        r=post(f'{PAGE}/videos',t,{'source':sys.argv[2]},{'published':'false','scheduled_publish_time':sys.argv[3],'description':open(sys.argv[4]).read()}); print('scheduled',r.get('id') or r)
    elif cmd=='picture':
        r=get(f'{PAGE}/picture',t,redirect=0,width=1024,height=1024); print(r['data']['url'])

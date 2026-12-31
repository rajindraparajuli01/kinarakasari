# YouTube via Composio proxy (rebuilt 22 Dec). Channels: kina (ca_d-8-Meoksfjr), gilded (ca_bHZiQIr74lTd).
# usage: python3 yt.py whoami <ch> | video <ch> <mp4> <meta.json> | like <ch> <id> | comment <ch> <id> "text" | list <ch> [n]
# meta.json: title, description, tags[], categoryId, publishAt (ISO, optional -> private+scheduled; else public), thumbnail (jpg path), playlist (optional), lang
import sys,json,subprocess,os
B='https://backend.composio.dev/api/v3'; CA={'kina':('ca_7T9VzQQCH3U6','kinarakasari'),'gilded':('ca_bHZiQIr74lTd','gilded')}
G='https://www.googleapis.com'
def proxy(ch,method,ep,body=None,params=None):
    ca,u=CA[ch]; req={'connected_account_id':ca,'user_id':u,'endpoint':ep,'method':method}
    if body is not None: req['body']=body
    if params: req['parameters']=params
    out=subprocess.run(['curl','-s','-m','120','-X','POST',f'{B}/tools/execute/proxy','-H','Content-Type: application/json','--data-binary','@-'],input=json.dumps(req).encode(),capture_output=True).stdout
    return json.loads(out or b'{}')
def resumable(ch,ep,meta,f,ctype):
    r=proxy(ch,'POST',ep,meta,[{'name':'X-Upload-Content-Type','value':ctype,'type':'header'}])
    h={k.lower():v for k,v in ((r.get('data') or {}).get('headers') or r.get('headers') or {}).items()}
    loc=h.get('location')
    if not loc: raise SystemExit('no upload url: '+json.dumps(r)[:400])
    out=subprocess.run(['curl','-s','-m','3600','-X','PUT','-H',f'Content-Type: {ctype}','--data-binary',f'@{f}',loc],capture_output=True).stdout
    return json.loads(out or b'{}')
def data(r): d=r.get('data') or {}; return d.get('data',d) if isinstance(d,dict) else d
if __name__=='__main__':
    cmd,ch=sys.argv[1],sys.argv[2]
    if cmd=='whoami': print(json.dumps(data(proxy(ch,'GET',f'{G}/youtube/v3/channels?part=snippet&mine=true')).get('items',[{}])[0].get('snippet',{}).get('title')))
    elif cmd=='video':
        f,m=sys.argv[3],json.load(open(sys.argv[4]))
        if not os.path.exists(m.get('thumbnail') or ''): sys.exit('make the thumbnail first (Shorts: cover.py, 1080x1920) and name it in "thumbnail"')
        st={'privacyStatus':'private','publishAt':m['publishAt'],'selfDeclaredMadeForKids':False} if m.get('publishAt') else {'privacyStatus':'public','selfDeclaredMadeForKids':False}
        st['containsSyntheticMedia']=m.get('ai',False)   # only realistic AI scenes need YouTube's switch
        sn={k:m[k] for k in ('title','description','tags','categoryId') if k in m}
        if m.get('lang'): sn['defaultLanguage']=m['lang']; sn['defaultAudioLanguage']=m['lang']
        v=resumable(ch,f'{G}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',{'snippet':sn,'status':st},f,'video/mp4')
        vid=v.get('id'); res={'id':vid,'channel':ch,'privacy':st['privacyStatus'],'publishAt':m.get('publishAt')}
        if not vid: raise SystemExit('upload failed '+json.dumps(v)[:400])
        if m.get('thumbnail'):
            t=resumable(ch,f'{G}/upload/youtube/v3/thumbnails/set?videoId={vid}&uploadType=resumable',{},m['thumbnail'],'image/jpeg'); res['thumbnail']=bool(t.get('items'))
        if m.get('playlist'):
            p=data(proxy(ch,'POST',f'{G}/youtube/v3/playlistItems?part=snippet',{'snippet':{'playlistId':m['playlist'],'resourceId':{'kind':'youtube#video','videoId':vid}}})); res['playlist']=bool(p.get('id'))
        print(json.dumps(res))
    elif cmd=='like': r=proxy(ch,'POST',f'{G}/youtube/v3/videos/rate?id={sys.argv[3]}&rating=like'); print('liked' if (r.get('data') or {}).get('status',204) in (200,204) or r.get('successful') else r)
    elif cmd=='comment':
        r=data(proxy(ch,'POST',f'{G}/youtube/v3/commentThreads?part=snippet',{'snippet':{'videoId':sys.argv[3],'topLevelComment':{'snippet':{'textOriginal':sys.argv[4]}}}})); print('comment',r.get('id') or r)
    elif cmd=='list':
        c=data(proxy(ch,'GET',f'{G}/youtube/v3/channels?part=contentDetails&mine=true'))['items'][0]['contentDetails']['relatedPlaylists']['uploads']
        ids=[x['contentDetails']['videoId'] for x in data(proxy(ch,'GET',f'{G}/youtube/v3/playlistItems?part=contentDetails&playlistId={c}&maxResults={sys.argv[3] if len(sys.argv)>3 else 15}'))['items']]
        for v in data(proxy(ch,'GET',f'{G}/youtube/v3/videos?part=snippet,status,statistics&id={",".join(ids)}'))['items']: print(v['id'],v['status']['privacyStatus'],v['statistics'].get('viewCount'),v['statistics'].get('commentCount'),v['snippet']['title'][:70])

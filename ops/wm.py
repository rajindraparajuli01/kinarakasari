# Fetch licensed HD photos from Wikimedia Commons. usage: python3 wm.py <outdir> "<query or Category:Name>" [n] (Category: browses a category; use it when search is busy)  -> <slug>_<i>.jpg + credits.txt (only files >=1920 px wide that need NO credit: public domain or CC0; user, 31 Dec)
import sys,os,re,json,time,urllib.parse as up,urllib.request as ur,html
UA={'User-Agent':'FreeMediaSearch/1.0 (small photo and video search script; low volume)'}
import time,urllib.error
def R(u,t=60):
    # honour Wikimedia's Retry-After on 429 (waits as the server asks; max 6 tries)
    for k in range(6):
        try: return ur.urlopen(ur.Request(u,headers=UA),timeout=t).read()
        except urllib.error.HTTPError as e:
            if e.code!=429 or k==5: raise
            time.sleep(int(e.headers.get('retry-after') or 30)+2)
def J(u): return json.loads(R(u))
out,q=sys.argv[1],sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 3; os.makedirs(out,exist_ok=True)
slug=re.sub(r'[^a-z0-9]+','_',q.lower()).strip('_')
api='https://commons.wikimedia.org/w/api.php?'+up.urlencode(dict(action='query',format='json',**(dict(generator='categorymembers',gcmtitle=q,gcmtype='file',gcmlimit=200) if q.startswith('Category:') else dict(generator='search',gsrsearch=f'filetype:bitmap {q}',gsrnamespace=6,gsrlimit=50)),prop='imageinfo',iiprop='url|size|extmetadata|mime',iiurlwidth=1920))
for _t in range(4):
    _d=J(api)
    if (_d.get('error') or {}).get('code')!='cirrussearch-too-busy-error': break
    print('search busy, waiting',flush=True); time.sleep(45)
if _d.get('error'): sys.exit('wikimedia error: '+_d['error'].get('info',''))
pages=sorted(_d.get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',99)); k=0
for p in pages:
    ii=(p.get('imageinfo') or [{}])[0]; m=ii.get('extmetadata',{})
    lic=m.get('LicenseShortName',{}).get('value','')
    if ii.get('mime')!='image/jpeg' or ii.get('width',0)<1920 or not re.match(r'CC0|Public domain|PD|No restrictions',lic,re.I): continue
    art=' '.join(html.unescape(re.sub('<[^>]+>','',m.get('Artist',{}).get('value','unknown'))).split())
    f=f'{out}/{slug}_{k}.jpg'
    for t in range(3):
        try: open(f,'wb').write(R(ii['thumburl'],120)); break
        except Exception as e: print('retry',e); time.sleep(10)
    open(f'{out}/credits.txt','a').write(f'{os.path.basename(f)}: "{p["title"][5:]}" by {art}, {lic}, via Wikimedia Commons\n'); print(f,lic); k+=1
    if k>=n: break
    time.sleep(2)

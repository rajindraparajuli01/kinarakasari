# Real video footage with a free licence. usage: python3 clip.py find "words" [n]            Wikimedia Commons + (with a key saved for api.pexels.com) Pexels
#                                                python3 clip.py get <commons title | pexels id> out.mp4   -> 1080p mp4 without sound + licence line in <folder>/credits.txt
# LOOK at every clip before use: right place, no watermark, no unrelated identifiable person beside a sensitive claim.
import sys,json,subprocess,re,os,urllib.parse as U
UA='FreeMediaSearch/1.0 (small photo and video search script; low volume)'   # the same name as wm.py: one honest client
import time
def pause(): time.sleep(47)   # Wikimedia asks for 45 s after a 429
def curl(u,*o): return subprocess.run(['curl','-sL','-m','90','-A',UA,u,*o],capture_output=True).stdout
def wiki(**k):
    for n in range(3):
        r=curl('https://commons.wikimedia.org/w/api.php?'+U.urlencode(dict(k,action='query',format='json',prop='videoinfo',viprop='url|size|extmetadata|derivatives',maxlag=5)))
        try: return json.loads(r).get('query',{}).get('pages',{}).values()
        except ValueError: n<2 and pause()
    raise SystemExit('Wikimedia is busy, try later: '+r[:150].decode(errors='replace'))
def free(l): return bool(re.match(r'(?i)(cc0|public domain|pd)',l))   # only what needs no credit (user, 31 Dec)
def info(p): i=p['videoinfo'][0]; m=i['extmetadata']; t=lambda k:re.sub('<.*?>','',m.get(k,{}).get('value','')).strip(); return i,t('LicenseShortName'),' '.join(t('Artist').split())[:80]
if sys.argv[1]=='find':
    q=sys.argv[2]; n=int((sys.argv[3:] or [15])[0])
    for p in wiki(generator='search',gsrnamespace=6,gsrlimit=50,gsrsearch='filetype:video '+q):
        i,l,a=info(p)
        if free(l) and i['height']>=700 and n>0: n-=1; print(f"{i['width']}x{i['height']} {i.get('duration',0):.0f}s | {l} | {a[:30]} | {p['title'][5:]}")
    try:
        for v in json.loads(curl('https://api.pexels.com/videos/search?per_page=15&query='+U.quote(q),'-H','Authorization: x'))['videos']: print(f"pexels {v['id']} {v['width']}x{v['height']} {v['duration']}s | {v['user']['name']} | {v['url']}")
    except (ValueError,KeyError): print('Pexels: no key saved yet')
else:
    k,out=sys.argv[2:4]; d=os.path.dirname(os.path.abspath(out)); os.makedirs(d,exist_ok=True); raw=out+'.src'
    if k.isdigit():
        v=json.loads(curl('https://api.pexels.com/videos/videos/'+k,'-H','Authorization: x')); u=max((f for f in v['video_files'] if (f['height'] or 0)<=2160),key=lambda f:min(f['width'],f['height']))['link']; c=f"{v['user']['name']}, Pexels"
    else:
        i,l,a=info(list(wiki(titles='File:'+k))[0]); assert free(l),l; u=next((x['src'] for x in i.get('derivatives',[]) if '1080p' in x.get('shorttitle',x.get('title',''))),i['url']); c=f'{a}, {l}, Wikimedia Commons'
    subprocess.run(['curl','-sLf','-m','500','-A',UA,'-o',raw,u],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-an','-vf',"scale='if(gt(iw,ih),-2,min(iw,1080))':'if(gt(iw,ih),min(ih,1080),-2)',fps=25",'-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out],check=True); os.remove(raw)
    open(d+'/credits.txt','a').write(f'{os.path.basename(out)}: {c}\n'); print(out,c)

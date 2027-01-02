# NOAA Ocean Exploration films (public domain) from archive.org: python3 sea.py <name>=<id after noaa-oe-video-> ...  -> sea/<name>.mp4 + facts in sea/notes.txt
import json,sys,subprocess,re,html,urllib.parse as U
from concurrent.futures import ThreadPoolExecutor as T
g=lambda u,*o:subprocess.run(['curl','-sLf','-m','240','--retry','3',u,*o],capture_output=True).stdout
def f(a):
    n,i=a.split('='); i='noaa-oe-video-'+i
    try: m=json.loads(g('https://archive.org/metadata/'+i))
    except Exception: return f'{n} FAILED metadata'
    L=sorted([(int(x.get('size',0)),x['name']) for x in m['files'] if x['name'].lower().endswith(('.mp4','.mov','.m4v'))])
    if not L: return f'{n} no video'
    g(f"https://archive.org/download/{i}/{U.quote(L[-1][1])}",'-o',f'sea/{n}.mp4'); p=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height:format=duration','-of','csv=p=0',f'sea/{n}.mp4'],capture_output=True,text=True).stdout.split()
    d=m['metadata'].get('description',''); d=' '.join(d) if isinstance(d,list) else d; return f"{n} {p} {L[-1][0]//10**6} MB | {html.unescape(re.sub('<.*?>',' ',d))[:650]}"
with T(5) as p:
    for r in p.map(f,sys.argv[1:]): print(r,flush=True); open('sea/notes.txt','a').write(r+'\n')

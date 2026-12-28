# NASA video library: python3 nasa.py find "words" [n]  |  python3 nasa.py get <nasa_id> <name>   -> nasa/<name>.mp4 (largest file up to 700 MB). NASA material is public domain; no logos or astronauts as an endorsement.
import json,sys,subprocess,urllib.parse as U,html
g=lambda u,*o:subprocess.run(['curl','-sLf','-m','500',u,*o],capture_output=True,check=True).stdout
if sys.argv[1]=='find':
    d=json.loads(g('https://images-api.nasa.gov/search?media_type=video&page_size=100&q='+U.quote(sys.argv[2])))['collection']['items']
    for i in d[:int(sys.argv[3]) if len(sys.argv)>3 else 12]: x=i['data'][0]; print(x['nasa_id'],'|',x['title'][:90],'|',x['date_created'][:4],'|',html.unescape(x.get('description',''))[:130].replace('\n',' '))
else:
    L=[i['href'].replace('http:','https:') for i in json.loads(g('https://images-api.nasa.gov/asset/'+U.quote(sys.argv[2])))['collection']['items'] if i['href'].endswith('.mp4')]; best=0
    for u in L:
        h=subprocess.run(['curl','-sIL','-m','30',U.quote(u,safe=':/%~')],capture_output=True,text=True).stdout.lower(); n=max([int(l.split(':')[1]) for l in h.splitlines() if l.startswith('content-length')] or [0])
        if best<n<700e6: best,b=n,u
    g(U.quote(b,safe=':/%~'),'-o',f'nasa/{sys.argv[3]}.mp4'); print(sys.argv[3],best//10**6,'MB',subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','csv=p=0',f'nasa/{sys.argv[3]}.mp4'],capture_output=True,text=True).stdout.split())

# Real footage films. film(name, S, wide): S = [text, "src@start[/x] src@start ...", {big|gfx|m:(from,to)|min}] ; src from sea/, nasa/ or clips/ ; x = crop centre 0..1 ; m = feet above(+)/below(-) sea level shown on the meter
import subprocess,json,os
from concurrent.futures import ThreadPoolExecutor as T
D='/home/user/blend/'; FT='/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf'
def path(s): return next(p for p in (f'{D}{d}/{s}.mp4' for d in ('sea','nasa','clips')) if os.path.exists(p))
BOX={'lights':'crop=1660:934:80:140','merc':'crop=3400:1912:220:150','kitt':'crop=600:440:20:20','brimstone':'crop=600:400:20:60','climb':'crop=900:506:190:250'}   # cut frames and burnt-in text off
def credit(s): return 'AI video' if s.startswith('ai_') or s.endswith('_w') else 'Photo: U.S. Navy' if s=='trieste' else '3D animation' if s.startswith(('fall_','hole_','planets_','worlds_','sun_','sunw_')) else 'Footage: U.S. Air Force, 1960' if s=='kitt' else 'Footage: NOAA Ocean Exploration' if os.path.exists(f'{D}sea/{s}.mp4') else 'Footage: NASA'
def one(a):
    out,src,st,x,d,wide,m=a; W,H=(1920,1080) if wide else (1080,1920); vf=[]
    T_=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path(src)],capture_output=True,text=True).stdout); st=max(0,min(st,T_-d-.1))   # a shot never runs past the end of its clip; a clip that is too short is slowed down
    if T_<d+.1: vf.append(f'setpts={(d+.2)/T_:.3f}*PTS')
    if src=='edl': BOX['edl']='crop=1900:1068:10:500' if st<30 else 'crop=2240:1260:850:270' if st<164 else 'crop=1320:742:285:1210'
    if src=='jup': BOX['jup']='crop=1500:844:210:262'
    b={('beryl',330):'iw*.72:ih*.72:iw*.13:ih*.14',('beryl',336):'iw*.72:ih*.72:iw*.13:ih*.14',('beryl',545):'928:522:170:100',('icps',30):'2608:1467:576:20',('pmc',64):'672:378:622:300',('pmc',83):'1008:567:454:250'}.get((src,int(st)),''); vf+=['crop='+b] if b else [BOX[src]] if src in BOX else []
    if wide: vf.append(f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(in_w-{W})*{x}:(in_h-{H})/2')
    elif src in ('ecl','corona'): vf.append(f'scale={W}:{H}:flags=lanczos')   # filmed upright
    else: vf.append(f"scale=-2:1240:flags=lanczos,crop='min(in_w,1080)':1240:(in_w-min(in_w\\,1080))*{x}:0,split[a][b];[b]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=16,scale=1080:1920,eq=brightness=-.16[c];[c][a]overlay=(W-w)/2:130")   # tall: the clip large in the upper part, its own blurred light behind
    vf.append('fps=25,unsharp=5:5:.5')
    if m:
        a0,b0=m; v=f'{a0}+({b0}-{a0})*min(t/{max(1,d-1.5):.1f}\\,1)'; big=max(abs(a0),abs(b0))>=1000; e=(f"%{{eif\\:floor(abs({v})/1000)\\:d}},%{{eif\\:mod(floor(abs({v}))\\,1000)\\:d\\:3}} FT" if big else f"%{{eif\\:abs({v})\\:d}} FT"); lab='ABOVE THE SEA' if a0+b0>0 else 'BELOW THE SEA'; c='0xFFD23C' if a0+b0>0 else '0x5FE3FF'
        vf+= [f"drawbox=x=1390:y=60:w=480:h=150:color=black@0.5:t=fill",f"drawtext=fontfile={FT}:text='{e}':fontsize=70:fontcolor={c}:x=1630-tw/2:y=72",f"drawtext=fontfile={FT}:text='{lab}':fontsize=32:fontcolor=white:x=1630-tw/2:y=156"]
    r=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-t',f'{d:.2f}','-i',path(src),'-an','-vf',','.join(vf),'-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',out],capture_output=True,text=True); assert r.returncode==0 and os.path.getsize(out)>9000,(out,src,st,r.stderr[-600:])
def film(name,S,wide=False,check=False):
    os.makedirs(f'{D}cut',exist_ok=True); J=[]; A=[]; sc=[]
    for i,(t,srcs,*o) in enumerate(S):
        o=dict(o[0]) if o else {}; m=o.pop('m',None); L=srcs.split(); d=max(o.get('min',0),len(t.split())/2.25+1)/len(L)+1.2; im=[]
        for k,s in enumerate(L):
            s,_,x=s.partition('/'); n,_,st=s.partition('@'); f=f'{D}cut/{name}_{i:02d}{k}.mp4'; im.append(f); mm=None
            if m: a,b=m; mm=(a+(b-a)*k/len(L),a+(b-a)*(k+1)/len(L)); mm=tuple(round(q) for q in mm)
            A.append((f,n,float(st or 0),float(x or .5),d,wide,mm))
        sc.append(dict(text=t,img=im,stamp=' | '.join(dict.fromkeys(credit(s.split('@')[0]) for s in L)),**o))
    with T(3) as p: list(p.map(one,A))
    json.dump(dict(brand='gilded',label='',scenes=sc),open(f'{D}{name}.json','w'),indent=1); print(name,len(S),'scenes',len(A),'clips',sum(len(s[0].split()) for s in S),'words')

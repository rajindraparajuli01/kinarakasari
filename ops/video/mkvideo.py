# Narrated video engine, version 2 (26 Dec: real camera movement + motion graphics + clear cloned voice + music). usage: python3 mkvideo.py <script.json> <out.mp4> [short|long] [en|ne]
# script.json: {"brand":"gilded"|"kina","label":...,"scenes":[{"text":narration (2-3 connected sentences),"say":spoken form if it differs (optional),"big":short on-screen title (optional),
#   "img":path or LIST of paths (.jpg photos or .mp4 footage/animation, one shot each),"stamp":credit,"gfx":motion graphic (optional, replaces "big")}]}
# gfx: {"type":"count","to":1400,"pre":"","suf":"+","label":..} | {"type":"bars","title":..,"items":[[label,value,shown text]..]} | {"type":"list","title":..,"items":[..]} | {"type":"steps","title":..,"items":[[year,text]..]}
#      {"type":"versus","a":[title,text],"b":[title,text]} | {"type":"map","on":["BGD"],"box":[lon0,lat0,lon1,lat1],"pins":[[name,lon,lat]..],"path":[[lon,lat]..]}
# A scene {"bumper":"intro"|"outro"} places the channel intro/exit; by default the intro follows the first scene (the hook) and the exit comes last.
# "story":true (3D stories, 1 Jan 2027): clear picture, use "big" titles, no gfx boxes.
# "part":true = one piece of a longer video: no automatic intro/exit. Parts rendered in the same format are joined with join.sh.
# Steps: voice (clone.py, cached) -> camera shots with depth (cv2) -> captions and graphics on top (HyperFrames) -> voice + quiet music + sounds at -14 LUFS.
import sys,json,os,subprocess,wave,tempfile,hashlib,shutil,html,re
import numpy as np,cv2
from bumper import bumper
H=os.path.dirname(os.path.abspath(__file__)); SR=44100; FPS=25; GAP=.34 if (sys.argv+['']*2)[4]=='ne' else .22   # like a newsreader: short breaths inside a story, a clear pause before the next one
spec=json.load(open(sys.argv[1])); OUT=os.path.abspath(sys.argv[2]); FMT=sys.argv[3] if len(sys.argv)>3 else 'short'; LANG=sys.argv[4] if len(sys.argv)>4 else 'en'
W,Hh=(1080,1920) if FMT=='short' else (1920,1080); BR=spec.get('brand','gilded'); ACC='#e8be5c' if BR=='gilded' else '#ffd400'; ACC2='#8c5a1e' if BR=='gilded' else '#00b8cc'
for _s in spec['scenes']: assert not re.search('CC.BY|GFDL',_s.get('stamp') or ''),'this picture needs a credit; use public domain, CC0, Pexels or our own: '+_s['stamp']   # nothing is credited on screen (user, 31 Dec)
STORY=spec.get('story')   # 3D stories: the picture stays clear, titles at the top, captions lower, hardly any darkening
tmp=tempfile.mkdtemp(dir=os.environ.get('TMPD','/tmp')); run=lambda *a: subprocess.run([str(x) for x in a],check=True)
kinds=[x.get('bumper') for x in spec['scenes']]
if not spec.get('part') and 'intro' not in kinds: spec['scenes'].insert(1,{'bumper':'intro'})
if not spec.get('part') and 'outro' not in kinds: spec['scenes'].append({'bumper':'outro'})
SC=spec['scenes']; say=lambda s: s['text'] if '[[' in s.get('say','') else s.get('say') or s['text']   # [[phonemes]] belonged to the old voice

# ---------- voice
C='/home/user/voices/cache'; os.makedirs(C,exist_ok=True); key=lambda t:f"{C}/{hashlib.sha1((("zonos|en|" if LANG=="en" else "ngo2|ne|")+t).encode()).hexdigest()}.wav"
def speak():
    todo=[[t,key(t)] for t in dict.fromkeys(say(s) for s in SC if 'text' in s) if not os.path.exists(key(t))]
    if not todo: return
    json.dump(todo,open(f'{tmp}/say.json','w'))   # one process only: the voice model needs up to 9 GB of memory
    p=subprocess.run(['/home/user/zvenv/bin/python',f'{H}/clone.py',LANG,f'{tmp}/say.json'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True)
    if p.returncode: raise SystemExit('voice failed: '+p.stderr[-600:])
def pcm(f,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').copy()
def voice(t):   # even level, no long gaps
    x=pcm(key(t),'highpass=f=75,equalizer=f=150:t=q:w=1:g=2.5,equalizer=f=350:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-2:LRA=7,silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.16:stop_threshold=-34dB:stop_silence=0.12')
    n=int(.012*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
speak()
vo={}; t=0.
for i,s in enumerate(SC):
    s['t0']=t
    if s.get('bumper'): s['mp4']=bumper(BR,s['bumper'],W,Hh,f'{tmp}/b{i}.mp4'); d=float(subprocess.run(['ffprobe','-v','error','-show_entries','stream=duration','-select_streams','v','-of','csv=p=0',s['mp4']],capture_output=True,text=True).stdout)
    else: vo[i]=voice(say(s)); d=max(len(vo[i])/SR+GAP,s.get('min',0))   # min: a pause to think, for quiz scenes
    s['d']=round(d*FPS)/FPS; t+=s['d']
TOTAL=round(t,2)

# ---------- camera shots
DEPTH=None
def depth(im):
    global DEPTH
    if DEPTH is None: import onnxruntime as ort; DEPTH=ort.InferenceSession('/home/user/voices/depth.onnx',providers=['CPUExecutionProvider'])
    x=cv2.cvtColor(cv2.resize(im,(518,518),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB).astype('f4')/255; x=((x-[.485,.456,.406])/[.229,.224,.225]).astype('f4').transpose(2,0,1)[None]
    d=DEPTH.run(None,{DEPTH.get_inputs()[0].name:x})[0][0]; d=(d-d.min())/(np.ptp(d)+1e-6); d=cv2.GaussianBlur(cv2.dilate(d,np.ones((9,9))),(0,0),7); return cv2.resize(d,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
ims={}
def photo(f):
    if f not in ims:
        im=cv2.imread(f); assert im is not None,f'cannot read {f}'; k=max(W*1.3/im.shape[1],Hh*1.3/im.shape[0]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); d=depth(im); y,x=np.mgrid[0:1:40j,0:1:40j]; n=np.clip(cv2.resize(d,(40,40))-.55,0,1)+1e-3; ims[f]=(im,d,float((n*x).sum()/n.sum()),float(np.clip((n*y).sum()/n.sum()-.16,.2,.6)))   # aim: the middle of the nearest thing, a bit higher, where a face would be
    return ims[f]
gy,gx=np.mgrid[0:Hh,0:W].astype('f4'); ease=lambda u:u*u*(3-2*u)
# (zoom from, to, pan x from, to, pan y from, to, parallax x, y): the near things move more than the far ones, like a real camera move
MOVES=[(1.0,1.16,-.4,.1,0,0,26,0),(1.42,1.3,.5,-.3,-.35,-.1,-30,6),(1.05,1.05,.8,-.8,0,0,-34,0),(1.5,1.72,-.2,.05,-.3,-.35,14,-10),(1.22,1.02,0,.3,.4,-.2,0,24)]
def cam(f,m,u,k):
    im,dp,ax,ay=photo(f); h,w=im.shape[:2]; z0,z1,x0,x1,y0,y1,px,py=MOVES[m%5]; e=ease(u); z=z0+(z1-z0)*e; base=min(w/W,h/Hh)/z; hw,hh=W*base/2,Hh*base/2; s=k/FPS
    cx=np.clip(ax*w+(x0+(x1-x0)*e)*hw*.45,hw+12,w-hw-12)+3.5*np.sin(s*1.7)+2*np.sin(s*2.9+1); cy=np.clip(ay*h+(y0+(y1-y0)*e)*hh*.3,hh+12,h-hh-12)+3*np.sin(s*1.3+2)   # small handheld drift
    cx,cy,base=float(cx),float(cy),float(base); X=cx+(gx-W/2)*base; Y=cy+(gy-Hh/2)*base; d=cv2.remap(dp,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)-.4; q=float((e-.5)*2*base)
    return cv2.remap(im,X+d*px*q,Y+d*py*q,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def frames(f):   # footage or animation: cropped to fill, slowed at most 2x
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf',f'fps={FPS},scale={W}:{Hh}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{Hh}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    try:
        while len(b:=p.stdout.read(W*Hh*3))==W*Hh*3: yield np.frombuffer(b,'u1').reshape(Hh,W,3)
    finally: p.kill(); p.stdout.close(); p.wait()   # an unfinished decoder keeps 200 MB: long films ran out of memory
def footage(f,n):
    c=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)*FPS; r=max(.5,min(1,c/n)); g=frames(f); cur=next(g); at=0
    for k in range(n):
        while at<int(k*r): cur=next(g,cur); at+=1
        yield cur
    g.close()
def shots(s,n,j):   # a cut about every 3 s; one photo gives several framings
    L=s.get('img') or []; L=[L] if isinstance(L,str) else L
    if not L: g=(np.linspace(1,.35,Hh)[:,None,None]*np.array([44,26,6] if BR=='kina' else [10,20,34])).astype('u1'); yield from (np.broadcast_to(g,(Hh,W,3)) for _ in range(n)); return
    c=max(len(L),round(n/FPS/3.2)) if not s.get('gfx') else max(len(L),round(n/FPS/6)); e=[round(n*i/c) for i in range(c+1)]
    if all(x.endswith('.mp4') for x in L): c=len(L); e=[round(n*i/c) for i in range(c+1)]
    for i in range(c):
        f=L[i%len(L)]; m=e[i+1]-e[i]
        if f.endswith('.mp4'): yield from footage(f,m)
        else: yield from (cam(f,j+i,k/max(1,m-1),k) for k in range(m))
CUTS=[]
def shoot():
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{Hh}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-g','25',f'{tmp}/assets/bg.mp4'],stdin=subprocess.PIPE); last=None
    for j,s in enumerate(SC):
        n=round(s['d']*FPS); g=footage(s['mp4'],n) if s.get('bumper') else shots(s,n,j)
        for k,f in enumerate(g):
            if last is not None and k<7 and not s.get('bumper') and not SC[j-1].get('bumper'):   # whip into the next scene
                u=ease((k+1)/8); o=int(W*(1-u)); f=np.concatenate([last[:,W-o:],f[:,:W-o]],1) if o else f; b=int(W*.06*np.sin(np.pi*u))|1; f=cv2.blur(f,(b,1))
            if s.get('gfx') and not STORY: f=(cv2.GaussianBlur(cv2.resize(f,None,fx=.25,fy=.25),(0,0),5)*.5).astype('u1'); f=cv2.resize(f,(W,Hh),interpolation=cv2.INTER_LINEAR)
            p.stdin.write(np.ascontiguousarray(f).tobytes()); keep=f
        last=np.array(keep); print('shot',j+1,'of',len(SC),flush=True)
    p.stdin.close(); assert p.wait()==0,'background video failed'

# ---------- captions and motion graphics
esc=lambda s: html.escape(str(s)); B=[]; T=[]; short=FMT=='short'; num=lambda s: str(s).translate(str.maketrans('0123456789','०१२३४५६७८९')) if LANG=='ne' else str(s)
def clip(i,a,d,cls,inner,z=3): B.append(f'<div id="{i}" class="clip {cls}" data-start="{a:.2f}" data-duration="{d:.2f}" data-track-index="{z}" style="z-index:{z}">{inner}</div>')
def tw(sel,fr,to,at,d,e='power3.out',**k): T.append(f'tl.fromTo({json.dumps(sel)},{json.dumps(fr)},{json.dumps({**to,"duration":d,"ease":e,**k})},{at:.3f});')
def words(i,s,a,d):   # word-by-word captions; shortcut: the times follow the letters, not a real alignment: use an aligner if they drift
    w=s['text'].split(); L=[len(x)+1.5+(3 if x[-1] in '।.?!' else 1.5 if x[-1] in ',;' else 0) for x in w]; at=np.cumsum([0]+L)/sum(L)*d+a; g=[]; cur=[]
    for k,x in enumerate(w):
        cur.append(k)
        if len(cur)>=(4 if short else 7) or sum(len(w[q])+1 for q in cur)>(20 if short else 42) or x[-1] in '।.?!': g.append(cur); cur=[]
    if cur: g.append(cur)
    for q,c in enumerate(g):
        x0,x1=at[c[0]],at[c[-1]+1]; clip(f'c{i}_{q}',x0,x1-x0,'cap','<p>'+' '.join(f'<span id="w{i}_{k}">{esc(w[k])}</span>' for k in c)+'</p>',6); tw(f'#c{i}_{q} p',{'scale':.94,'opacity':.2 if x0 else 1},{'scale':1,'opacity':1},x0,.12)
        for k in c: T.append(f'tl.set("#w{i}_{k}",{{color:"{ACC}"}},{at[k]:.3f});tl.set("#w{i}_{k}",{{color:"#fff"}},{at[k+1]:.3f});')
def mapsvg(g,i):
    x0,y0,x1,y1=g['box']; assert not (x0<81.1 and x1>73 and y0<36 and y1>26.3),"this map file shows Nepal's north-west and Kashmir borders in a disputed way: use another graphic"
    k=np.cos(np.radians((y0+y1)/2)); vw,vh=1000,1000*(y1-y0)/((x1-x0)*k); P=lambda lo,la:(round((lo-x0)/(x1-x0)*vw,1),round((y1-la)/(y1-y0)*vh,1)); o=''
    for c,ps in json.load(open(f'{H}/map/world.json')).items():
        d=''.join('M'+'L'.join(f'{a},{b}' for a,b in (P(*q) for q in r))+'Z' for r in ps if min(q[0] for q in r)<x1 and max(q[0] for q in r)>x0 and min(q[1] for q in r)<y1 and max(q[1] for q in r)>y0)
        if d: o+=f'<path d="{d}" class="{"on" if c in g["on"] else "land"}"/>'
    if g.get('path'): o+=f'<path id="r{i}" class="route" pathLength="100" d="M{"L".join(f"{a},{b}" for a,b in (P(*q) for q in g["path"]))}"/>'
    for q,(n,lo,la) in enumerate(g.get('pins',[])): a,b=P(lo,la); o+=f'<g id="p{i}_{q}"><circle cx="{a}" cy="{b}" r="11"/><text x="{a}" y="{b-26}">{esc(n)}</text></g>'
    return f'<svg viewBox="0 0 {vw} {vh:.0f}">{o}</svg>'
def gfx(i,g,a,d):
    n=f'g{i}'; y=g['type']; ti=f'<h2 id="{n}t">{esc(g["title"])}</h2>' if g.get('title') else ''; it=g.get('items',[]); step=min(1.6,(d-1.2)/max(1,len(it)))
    if ti: tw(f'#{n}t',{'y':50,'opacity':0},{'y':0,'opacity':1},a+.1,.5)
    if y=='count':
        h=f'<div id="{n}k" class="num">{esc(g.get("pre",""))}<b id="{n}n">{num(format(g["to"],",") if LANG!="ne" else g["to"])}</b>{esc(g.get("suf",""))}</div><div id="{n}u" class="rule"></div><div id="{n}l" class="lab">{esc(g["label"])}</div>'
        dg=len(str(g['to']).split('.')[1]) if '.' in str(g['to']) else 0; T.append(f'(function(){{const o={{v:0}},e=document.getElementById("{n}n");tl.to(o,{{v:{g["to"]},duration:{min(2.2,d*.45):.2f},ease:"power2.out",onUpdate:()=>e.textContent=fmt(o.v,{dg})}},{a+.2:.2f});}})();')
        tw(f'#{n}k',{'scale':.7,'opacity':0},{'scale':1,'opacity':1},a+.1,.5,'back.out(1.6)'); tw(f'#{n}u',{'scaleX':0},{'scaleX':1},a+.4,.8); tw(f'#{n}l',{'y':40,'opacity':0},{'y':0,'opacity':1},a+.7,.5)
    elif y=='bars':
        mx=max(v[1] for v in it); h=ti+''.join(f'<div class="bar"><div class="row"><span>{esc(l)}</span><b id="{n}v{q}">{esc(z)}</b></div><div class="tr"><i id="{n}b{q}" style="width:{100*v/mx:.1f}%"></i></div></div>' for q,(l,v,z) in enumerate(it))
        for q in range(len(it)): at=a+.5+q*min(.9,step); tw(f'#{n}b{q}',{'scaleX':0},{'scaleX':1},at,1); tw(f'#{n}v{q}',{'opacity':0},{'opacity':1},at+.5,.4)
    elif y in ('list','steps'):
        h=ti+('<div class="line"><i id="%sz"></i></div>'%n if y=='steps' else '')+''.join(f'<div id="{n}i{q}" class="it"><em>{esc(v[0]) if y=="steps" else num(q+1)}</em><span>{esc(v[1] if y=="steps" else v)}</span></div>' for q,v in enumerate(it)); h=f'<div class="ls">{h}</div>'
        for q in range(len(it)): tw(f'#{n}i{q}',{'x':-90,'opacity':0},{'x':0,'opacity':1},a+.5+q*step,.5,'back.out(1.3)')
        if y=='steps': tw(f'#{n}z',{'scaleY':0},{'scaleY':1},a+.5,max(.5,step*(len(it)-1)),'none')
    elif y=='versus':
        h=''.join(f'<div id="{n}{q}" class="card {q}"><h3>{esc(g[q][0])}</h3><p>{esc(g[q][1])}</p></div>' for q in 'ab'); h=f'<div class="vs">{h}</div>'; k='y' if short else 'x'
        tw(f'#{n}a',{k:-160,'opacity':0},{k:0,'opacity':1},a+.2,.6); tw(f'#{n}b',{k:160,'opacity':0},{k:0,'opacity':1},a+min(d*.4,3),.6)
    elif y=='map':
        h=f'<div id="{n}m" class="map">{mapsvg(g,i)}</div>'; tw(f'#{n}m',{'scale':.86,'opacity':0},{'scale':1,'opacity':1},a+.1,.7); tw(f'#{n}m .on',{'opacity':.25},{'opacity':1},a+.7,.6); tw(f'#{n}m svg',{'scale':1},{'scale':1.1},a+.8,max(1,d-.9),'sine.inOut')
        if g.get('path'): T.append(f'tl.to("#r{i}",{{strokeDashoffset:0,duration:{min(2.5,d*.4):.2f},ease:"power1.inOut",autoRound:false}},{a+1.3:.2f});')
        for q in range(len(g.get('pins',[]))): tw(f'#p{i}_{q}',{'scale':0,'opacity':0,'transformOrigin':'50% 100%'},{'scale':1,'opacity':1},a+1+q*.7,.45,'back.out(2)')
    else: raise SystemExit(f'unknown gfx type {y}')
    clip(n,a,d,'gfx',f'<div class="in">{h}</div>',4)
def page():
    for i,s in enumerate(SC):
        if s.get('bumper'): continue
        a,d=s['t0'],s['d']; words(i,s,a,len(vo[i])/SR)
        if s.get('gfx'): gfx(i,s['gfx'],a,d)
        elif s.get('big'):
            w=s['big'].split(); k=min(d,3.6); clip(f't{i}',a,k,'big','<h1>'+' '.join(f'<span class="m"><span id="t{i}_{q}">{esc(x)}</span></span>' for q,x in enumerate(w))+f'</h1><i id="t{i}u"></i>',4)
            for q in range(len(w)): tw(f'#t{i}_{q}',{'y':'110%'} if i else {'y':'0%','scale':1.12},{'y':'0%','scale':1},a+(q*.07+.08 if i else 0),.45,'power4.out')   # the first frame already shows the hook
            tw(f'#t{i}u',{'scaleX':0},{'scaleX':1},a+.3,.5); T.append(f'tl.to("#t{i} h1,#t{i}u",{{opacity:0,duration:.25}},{a+k-.27:.2f});')
    b=[(s['t0'],s['d']) for s in SC if not s.get('bumper')]; lab=esc(spec.get('label') or '')
    if lab:
        for q,(a,d) in enumerate(b): clip(f'l{q}',a,d,'lab0',lab,5)
    F=''.join(f"@font-face{{font-family:Mk;font-weight:{w};src:url('assets/Mukta-{n}.ttf')}}" for n,w in (('SemiBold',600),('Bold',700),('ExtraBold',800)))
    css=F+(f'.shade{{background:linear-gradient(180deg,rgba(0,0,0,.30),transparent 26%,transparent 56%,rgba(0,0,0,.42) 72%,rgba(0,0,0,.15))!important}}.big{{bottom:auto!important;top:{205 if short else 90}px!important}}'+('.cap{top:1235px!important}' if short else '') if STORY else '')+f'''*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000}}#root{{position:relative;width:{W}px;height:{Hh}px;overflow:hidden;font-family:Mk;color:#fff}}#bg{{position:absolute;left:0;top:0;width:{W}px;height:{Hh}px;object-fit:cover}}
.clip{{position:absolute}}.shade{{inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),transparent 22%,transparent {'45%' if short else '58%'},rgba(0,0,0,.72) {'64%' if short else '92%'},rgba(0,0,0,.55))}}
.cap{{left:{110 if short else 200}px;right:{190 if short else 200}px;{'top:1075px;height:190px' if short else 'bottom:70px;height:150px'};display:flex;align-items:{'center' if short else 'flex-end'};justify-content:center;text-align:center;font-weight:800;font-size:{66 if short else 58}px;line-height:1.3;text-shadow:0 0 10px #000,0 4px 8px #000,0 0 26px rgba(0,0,0,.8)}}
.big{{left:{90 if short else 130}px;right:{90 if short else 500}px;{'bottom:880px' if short else 'top:300px'};text-align:{'center' if short else 'left'}}}.big h1{{font-weight:800;font-size:{118 if short else 122}px;line-height:1.28;color:{ACC};text-shadow:0 6px 26px rgba(0,0,0,.85),0 0 6px #000}}.big .m{{display:inline-block;overflow:hidden;padding:12px 6px 0;vertical-align:top}}.big .m span{{display:inline-block}}.big i{{display:block;height:12px;width:260px;margin:{'14px auto 0' if short else '14px 0 0'};background:{ACC2};transform-origin:{'center' if short else 'left'}}}
.st{{left:44px;bottom:{36 if short else 24}px;font-size:24px;font-weight:600;color:#ddd;text-shadow:0 1px 4px #000}}.mus{{right:44px;bottom:{76 if short else 24}px;font-size:{22 if short else 24}px;font-weight:600;color:#ddd;text-shadow:0 1px 4px #000}}.lab0{{left:44px;top:{120 if short else 36}px;font-size:34px;font-weight:800;letter-spacing:2px;color:{ACC};text-shadow:0 2px 6px #000}}
.gfx{{left:{90 if short else 160}px;right:{90 if short else 160}px;top:{290 if short else 110}px;height:{770 if short else 730}px}}.in{{height:100%;display:flex;flex-direction:column;justify-content:center;gap:{30 if short else 26}px}}h2{{font-size:{70 if short else 74}px;line-height:1.3;font-weight:800;color:{ACC}}}
.num{{text-align:center;font-weight:800;font-size:{190 if short else 260}px;line-height:1.15;color:{ACC};white-space:nowrap}}.num b{{font-weight:800}}.rule{{height:12px;width:45%;margin:0 auto;background:{ACC2}}}.lab{{text-align:center;font-weight:700;font-size:{56 if short else 60}px;line-height:1.35}}
.row{{display:flex;justify-content:space-between;font-size:{48 if short else 46}px;font-weight:700}}.row b{{color:{ACC}}}.tr{{height:{46 if short else 44}px;border-radius:8px;background:rgba(255,255,255,.14)}}.tr i{{display:block;height:100%;border-radius:8px;background:linear-gradient(90deg,{ACC2},{ACC});transform-origin:left}}
.ls{{position:relative;display:flex;flex-direction:column;gap:{30 if short else 28}px}}.it{{display:flex;align-items:center;gap:30px;font-size:{60 if short else 62}px;line-height:1.3;font-weight:700;background:rgba(0,0,0,.42);border-radius:18px;padding:16px 34px 16px 16px}}.it em{{font-style:normal;font-weight:800;color:#06131c;background:{ACC};min-width:92px;padding:0 18px;height:92px;border-radius:14px;display:flex;align-items:center;justify-content:center}}.line{{position:absolute;left:58px;top:130px;bottom:50px;width:8px}}.line i{{display:block;height:100%;background:{ACC2};transform-origin:top}}
.vs{{display:flex;flex-direction:{'column' if short else 'row'};gap:{36 if short else 50}px;height:{'auto' if short else '56%'}}}.card{{flex:1;border-radius:26px;padding:{34 if short else 50}px;background:rgba(3,16,28,.86);border-top:14px solid {ACC}}}.card.b{{border-color:{ACC2}}}.card h3{{font-size:{46 if short else 48}px;line-height:1.35;font-weight:700;color:{ACC}}}.card.b h3{{color:{'#5fe3f0' if BR=='kina' else '#e0a868'}}}.card p{{font-size:{66 if short else 72}px;line-height:1.3;font-weight:800;margin-top:10px}}
.map{{height:100%;display:flex;align-items:center;justify-content:center;overflow:hidden;border-radius:26px;background:#052338}}.map svg{{width:100%;height:100%}}.land{{fill:#1d4258;stroke:#0a2a3c;stroke-width:2}}.on{{fill:{ACC2};stroke:#fff;stroke-width:3}}.route{{fill:none;stroke:{ACC};stroke-width:9;stroke-linecap:round;stroke-dasharray:100 120;stroke-dashoffset:110}}circle{{fill:#ff4d3d;stroke:#fff;stroke-width:4}}text{{font:800 {52 if short else 44}px Mk;fill:#fff;text-anchor:middle;paint-order:stroke;stroke:#021;stroke-width:10px}}'''
    for q,(a,d) in enumerate(b): clip(f'sh{q}',a,d,'shade','',2)
    js=f'''const D="०१२३४५६७८९",fmt=(v,d)=>{{let s=v.toFixed(d);{'return s.replace(/[0-9]/g,c=>D[c])' if LANG=='ne' else 'return Number(s).toLocaleString("en-US",{minimumFractionDigits:d})'}}};window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'''
    open(f'{tmp}/index.html','w').write(f'<!doctype html><html lang="{LANG}"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={Hh}"><script src="assets/gsap.min.js"></script><style>{css}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{Hh}" data-fps="{FPS}"><video id="bg" class="clip" muted playsinline src="assets/bg.mp4" data-start="0" data-duration="{TOTAL}" data-track-index="0" style="z-index:1"></video>{"".join(B)}</div><script>{js}{"".join(T)}window.__timelines["main"]=tl;</script></body></html>')

# ---------- sound
def sound():
    N=int(TOTAL*SR); v=np.zeros(N,'f4'); fx=np.zeros(N,'f4'); rng=np.random.default_rng(5)
    def add(b,x,at,g=1): a=int(at*SR); x=x[:max(0,N-a)]; b[a:a+len(x)]+=x*g
    tt=np.arange(int(.5*SR))/SR; nz=np.cumsum(rng.standard_normal(len(tt))); nz-=np.convolve(nz,np.ones(90)/90,'same'); nz/=abs(nz).max(); whoosh=(nz*np.exp(-((tt-.2)/.09)**2)).astype('f4'); pop=(np.sin(2*np.pi*(520*tt+260*tt**2))*np.exp(-tt*26)*np.minimum(1,tt/.004)).astype('f4')
    for i,s in enumerate(SC):
        if s.get('bumper'): add(fx,pcm(s['mp4']),s['t0'],.8); continue
        add(v,vo[i],s['t0'])
        if i and not SC[i-1].get('bumper'): add(fx,whoosh,max(0,s['t0']-.12),.16)
        g=s.get('gfx')
        if g: n=len(g.get('items',[])) or 2; st=min(1.6,(s['d']-1.2)/n); [add(fx,pop,s['t0']+.5+q*st,.10) for q in range(n)]
    m=pcm(f'{H}/music/{BR}.mp3','loudnorm=I=-20:TP=-3'); m=np.resize(m,N); env=np.ones(N,'f4')
    for s in SC:
        if s.get('bumper'): env[int(s['t0']*SR):int((s['t0']+s['d'])*SR)]=0   # the intro and the exit have their own sound
    k=int(.35*SR); c=np.cumsum(np.concatenate([np.full(k//2,env[0]),env,np.full(k-k//2,env[-1])])); env=(c[k:]-c[:-k])[:N]/k; sp=np.abs(v)>.02; k=int(.5*SR); c=np.cumsum(np.concatenate([np.zeros(k//2),sp,np.zeros(k-k//2)])); duck=1-.5*np.clip((c[k:]-c[:-k])[:N]/k*2,0,1)
    x=v+fx+m*env*duck*.32; x=np.clip(x,-1,1); w=wave.open(f'{tmp}/mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    q=subprocess.run(['ffmpeg','-hide_banner','-i',f'{tmp}/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(q[q.rindex('{'):])
    run('ffmpeg','-v','error','-y','-i',f'{tmp}/mix.wav','-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},alimiter=limit=0.84:level=0",'-ar',SR,'-ac','2',f'{tmp}/audio.wav')

os.makedirs(f'{tmp}/assets'); [shutil.copy(f'{H}/../fonts/Mukta-{n}.ttf',f'{tmp}/assets') for n in ('SemiBold','Bold','ExtraBold')]; shutil.copy(f'{H}/scenes/qr/assets/gsap.min.js',f'{tmp}/assets')
page(); sound(); print('length',TOTAL,'work folder',tmp,flush=True); shoot()
if os.environ.get('STOP'): sys.exit()
run('node','/root/.claude/skills/hyperframes/scripts/plugin-cli.mjs','render',tmp,'-o',f'{tmp}/pic.mp4','-f',FPS,'--crf','20','-w','4','--quiet')
run('ffmpeg','-v','error','-y','-i',f'{tmp}/pic.mp4','-i',f'{tmp}/audio.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT); shutil.rmtree(tmp)
print('DONE',OUT,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',OUT],capture_output=True,text=True).stdout.strip())

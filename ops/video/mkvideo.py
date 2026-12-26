# Lean narrated video engine (rebuilt 22 Dec). usage: python3 mkvideo.py <script.json> <out.mp4> [short|long] [en|ne]
# script.json: {"brand":"gilded"|"kina","scenes":[{"text":narration,"say":spoken form if it differs, e.g. [[phonemes]] (optional),"big":on-screen text (optional),"img":path (optional),"stamp":credit (optional)}]}
# "img" may also be a .mp4 (AI animation, used when no real photo exists): played muted, slowed up to 2x to fill the scene, then held on its last frame.
# A scene {"bumper":"intro"|"outro"} inserts the channel intro/outro clip there (see bumper.py); if a script has none, the intro goes first and the outro last.
# Each scene: piper TTS in the user's cloned voice (clone.py; it stops rather than fall back to the stock voice) -> slow zoom on the image (or a dark gradient card) + big caption + subtitle line. Output 1080x1920 (short) or 1920x1080 (long).
import sys,json,os,subprocess,wave,tempfile,textwrap,hashlib,shutil
from bumper import bumper
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
H=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(H,'..','fonts')
spec=json.load(open(sys.argv[1])); OUT=sys.argv[2]; FMT=sys.argv[3] if len(sys.argv)>3 else 'short'; LANG=sys.argv[4] if len(sys.argv)>4 else 'en'
W,Hh=(1080,1920) if FMT=='short' else (1920,1080)
VOICE={'en':'/home/user/voices/en_US-ryan-high.onnx','ne':'/home/user/voices/ne_NP-chitwan-medium.onnx'}[LANG]
LS=float(os.environ.get('LS','1.35' if LANG=='ne' else '1.12' if FMT=='short' else '1.30'))   # faster Nepali blurs once cloned (tested 26 Dec)
gold=(232,190,92) if spec.get('brand','gilded')=='gilded' else (255,212,0)
F=lambda w,s:ImageFont.truetype(f'{FD}/Mukta-{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
tmp=tempfile.mkdtemp(dir=os.environ.get('TMPD','/tmp'))
def tts(items):   # [(text, wav)]; cloned lines are cached, so a restarted render does not redo them
    C='/home/user/voices/cache'; os.makedirs(C,exist_ok=True); key=lambda t:f"{C}/{hashlib.sha1(f'{VOICE}|{LS}|{t}'.encode()).hexdigest()}.wav"; todo=[]
    for t in dict.fromkeys(t for t,_ in items):
        if os.path.exists(key(t)): continue
        w=f'{tmp}/t{len(todo)}.wav'; todo.append((w,key(t)))
        subprocess.run([sys.executable,'-m','piper','-m',VOICE,'-f',w,'--length-scale',str(LS),'--sentence-silence','0.25'],input=t.encode(),capture_output=True,check=True)
    ps=[(g,subprocess.Popen(['/home/user/vcenv/bin/python','-W','ignore',f'{H}/clone.py']+[w for w,_ in g],env=dict(os.environ,THREADS='2'),stdout=subprocess.DEVNULL,stderr=open(f'{tmp}/clone{i}.log','w'))) for i,g in enumerate((todo[::2],todo[1::2])) if g]
    for i,(g,p) in enumerate(ps):
        if p.wait(): raise SystemExit('voice clone failed: '+open(f'{tmp}/clone{i}.log').read()[-600:])
        for w,k in g: shutil.copy(w,k+'.part'); os.replace(k+'.part',k)
    for t,f in items: shutil.copy(key(t),f)
def length(f):
    with wave.open(f) as w: return w.getnframes()/w.getframerate()
def bg(img):
    if img and os.path.exists(img):
        im=Image.open(img).convert('RGB'); s=max(W*1.15/im.width,Hh*1.15/im.height); im=im.resize((int(im.width*s)+2,int(im.height*s)+2),Image.LANCZOS)
        im=ImageEnhance.Contrast(im).enhance(1.08); return im
    im=Image.new('RGB',(int(W*1.15),int(Hh*1.15)),(14,12,10)); d=ImageDraw.Draw(im)
    for y in range(im.height): d.line((0,y,im.width,y),fill=(int(14+30*y/im.height),int(12+20*y/im.height),int(10+12*y/im.height)))
    return im
def clip(v,dr):
    os.makedirs(dr); subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-vf',f'fps=25,scale={W}:{Hh}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{Hh}','-q:v','3',f'{dr}/%05d.jpg'],check=True)
    return [f'{dr}/{x}' for x in sorted(os.listdir(dr))]
def wrap(d,t,font,maxw):
    words=t.split(); lines=[]; cur=''
    for w in words:
        if d.textlength((cur+' '+w).strip(),font=font)<=maxw: cur=(cur+' '+w).strip()
        else: lines.append(cur); cur=w
    return lines+[cur] if cur else lines
def overlay(sc):
    o=Image.new('RGBA',(W,Hh),(0,0,0,0)); d=ImageDraw.Draw(o)
    g=Image.new('L',(1,256)); [g.putpixel((0,i),int(200*(i/255)**1.5)) for i in range(256)]; o.paste((0,0,0,255),(0,Hh//2,W,Hh),g.resize((W,Hh-Hh//2)))
    if sc.get('big'):
        f=F('ExtraBold',96 if FMT=='short' else 104); ls=wrap(d,sc['big'],f,W-140); y=(Hh*0.40 if FMT=='short' else Hh*0.42)-len(ls)*f.size/2
        for l in ls: d.text((W/2,y),l,font=f,fill=gold,anchor='mt',stroke_width=6,stroke_fill=(0,0,0)); y+=f.size*1.05
    sf=F('SemiBold',50 if FMT=='short' else 46); ls=wrap(d,sc['text'],sf,W-160)[:4]; y=Hh-(560 if FMT=='short' else 250)
    for l in ls: d.text((W/2,y),l,font=sf,fill=(255,255,255),anchor='mt',stroke_width=3,stroke_fill=(0,0,0)); y+=sf.size*1.15
    if sc.get('stamp'): d.text((40,Hh-40),sc['stamp'],font=F('Medium',26),fill=(220,220,220),anchor='ls')
    lab=spec.get('label');
    if lab: d.text((40,40 if FMT=='long' else 80),lab,font=F('Bold',34),fill=gold,anchor='lt',stroke_width=2,stroke_fill=(0,0,0))
    return o
kinds=[x.get('bumper') for x in spec['scenes']]   # every video gets both (user, 26 Dec)
if 'intro' not in kinds: spec['scenes'].insert(0,{'bumper':'intro'})
if 'outro' not in kinds: spec['scenes'].append({'bumper':'outro'})
parts=[]; tts([(sc.get('say') or sc['text'],f'{tmp}/a{i}.wav') for i,sc in enumerate(spec['scenes']) if not sc.get('bumper')])
for i,sc in enumerate(spec['scenes']):
    if sc.get('bumper'): parts.append(bumper(spec.get('brand','gilded'),sc['bumper'],W,Hh,f'{tmp}/v{i}.mp4')); continue
    a=f'{tmp}/a{i}.wav'; dur=length(a)+0.35; cl=clip(sc['img'],f'{tmp}/c{i}') if (sc.get('img') or '').endswith('.mp4') else None; im=None if cl else bg(sc.get('img')); ov=overlay(sc); fr=f'{tmp}/f{i}'; os.makedirs(fr)
    n=int(dur*25); z0,z1=(1.0,1.08) if i%2==0 else (1.08,1.0)
    for k in range(0,n):
        if cl: f=Image.open(cl[min(len(cl)-1,int(k*max(.5,min(1,len(cl)/n))))]).convert('RGBA'); f.alpha_composite(ov); f.convert('RGB').save(f'{fr}/{k:05d}.jpg',quality=88); continue
        z=z0+(z1-z0)*k/max(1,n-1); cw,ch=int(im.width/z/1.15*1.0),int(im.height/z/1.15*1.0)
        x=(im.width-cw)//2; y=(im.height-ch)//2; f=im.crop((x,y,x+cw,y+ch)).resize((W,Hh),Image.BILINEAR).convert('RGBA'); f.alpha_composite(ov); f.convert('RGB').save(f'{fr}/{k:05d}.jpg',quality=88)
    v=f'{tmp}/v{i}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','25','-i',f'{fr}/%05d.jpg','-i',a,'-af','apad','-t',f'{dur:.2f}','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-ac','2',v],check=True)
    subprocess.run(['rm','-rf',fr,f'{tmp}/c{i}']); parts.append(v); print('scene',i,round(dur,1),flush=True)
open(f'{tmp}/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/l.txt','-c','copy','-movflags','+faststart',OUT],check=True)
print('DONE',OUT,subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',OUT],capture_output=True,text=True).stdout.strip())

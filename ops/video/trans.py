# Join bulletin parts with a news transition (sweep, next headline, music sting) between two stories (user, 31 Dec). usage: python3 trans.py out.mp4 part1.mp4 part2.mp4 ...
# The headline is "title" in <part>.json; no transition before the last part (the goodbye). Prints the YouTube chapters: "m:ss title", one per part.
import sys,os,json,subprocess,tempfile,wave
import numpy as np
from PIL import Image,ImageDraw
from bumper import F,FPS,ground,disc,ease,ramp,paste,text
W,H,DUR,SR=1920,1080,2.6,44100
run=lambda *a: subprocess.run(a,check=True)
length=lambda f: float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True,check=True).stdout)
def sting(f):
    t=np.arange(int(SR*DUR))/SR; nz=np.random.default_rng(3).standard_normal(len(t)); nz=np.convolve(nz,np.ones(6)/6,'same')
    def note(a,fr,g,k): u=np.clip(t-a,0,None); return (t>=a)*sum(np.sin(2*np.pi*fr*h*u)/h**1.6 for h in (1,2,3))*np.exp(-u*k)*np.minimum(1,u/.008)*g
    def drum(a,g): u=np.clip(t-a,0,None); return (t>=a)*np.sin(2*np.pi*(48*u+4.5*(1-np.exp(-u*28))))*np.exp(-u*9)*g
    x=sum(nz*np.exp(-((t-c)/w)**2)*.5 for c,w in ((.22,.13),(2.4,.12)))
    x+=drum(.3,.6)+drum(.66,.4)+drum(.84,.4)+drum(1.02,.65)
    x+=note(.3,392,.13,4)+note(.66,392,.11,7)+note(.84,440,.11,7)+sum(note(1.02,fr,.1,1.5) for fr in (293.7,440,587.3,740))+note(.3,98,.16,2)+note(1.02,146.8,.18,1.4)
    x=np.tanh(x/np.abs(x).max()*2.6)*.78*np.minimum(1,(DUR-t)/.12)
    with wave.open(f,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
def wrap(s,f,mw):   # one or two lines, as even as possible
    if f.getlength(s)<=mw: return [s]
    w=s.split(); return min(([' '.join(w[:i]),' '.join(w[i:])] for i in range(1,len(w))),key=lambda p:max(map(f.getlength,p)))
def card(title,n,total):
    f=F('Mukta-Bold',104); ls=wrap(title,f,1640)
    while max(map(f.getlength,ls))>1640: f=F('Mukta-Bold',f.size-6); ls=wrap(title,f,1640)
    dv=lambda v:str(v).translate(str.maketrans('0123456789','०१२३४५६७८९')); tg=F('Mukta-Bold',50); s=f'{"मुख्य" if n==1 else "अर्को"} समाचार  {dv(n)}/{dv(total)}'; w=int(tg.getlength(s)+70)
    tag=Image.new('RGBA',(w,84),(226,30,42,255)); ImageDraw.Draw(tag).text((w/2,43),s,font=tg,fill='white',anchor='mm')
    return ground(W,H,W/2,H*.45,(0,66,92),(1,10,22)),disc('kina',190),tag,[text(l,f,(255,255,255,255) if i==0 else (255,212,0,255),1) for i,l in enumerate(ls)]
def sweep(a,b,u):   # b covers a behind a slanted edge with a yellow and a red bar
    if u<=0: return a
    if u>=1: return b
    x=-300+(W+600)*u; q=lambda d:[(-900,0),(x+d+120,0),(x+d-120,H),(-900,H)]
    im=a.copy(); d=ImageDraw.Draw(im); d.polygon(q(110),fill=(255,212,0)); d.polygon(q(60),fill=(226,30,42)); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(q(0),fill=255); im.paste(b,(0,0),m); return im
def trans(prev,nxt,title,n,total,out,td):
    run('ffmpeg','-v','error','-y','-sseof','-0.2','-i',prev,'-update','1',f'{td}/a.png'); run('ffmpeg','-v','error','-y','-i',nxt,'-frames:v','1',f'{td}/b.png'); A,B=(Image.open(f'{td}/{c}.png').convert('RGB').resize((W,H)) for c in 'ab')
    bg,lo,tag,ls=card(title,n,total); sting(f'{td}/s.wav')
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{td}/s.wav','-t',str(DUR),'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar',str(SR),'-ac','2',out],stdin=subprocess.PIPE)
    for i in range(round(DUR*FPS)):
        t=i/FPS; c=bg.copy(); paste(c,lo,W/2,250,ramp(t,.3,.15)); z=ease(t,.4,.3); paste(c,tag,W/2,430+30*(1-z),z)
        for j,l in enumerate(ls): z=ease(t,.5+.14*j,.35); paste(c,l,W/2-140*(1-z),590+j*150,z)
        w=int(520*ease(t,.8,.5)); y=690+150*(len(ls)-1); ImageDraw.Draw(c).rectangle((W/2-w/2,y,W/2+w/2,y+8),fill=(0,190,210)) if w>2 else None
        p.stdin.write((sweep(A,c,ramp(t,0,.45)) if t<1 else sweep(c,B,ramp(t,DUR-.45,.41))).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError('transition failed')
if __name__=='__main__':
    out,*P=sys.argv[1:]; assert len(P)>2,'needs at least 3 parts'; T=[json.load(open(p[:-4]+'.json'))['title'] for p in P]
    with tempfile.TemporaryDirectory(dir=os.environ.get('TMPD')) as td:
        L=[]; at=0; ch=[]
        for i,p in enumerate(P):
            if 0<i<len(P)-1: x=f'{td}/t{i}.mp4'; trans(P[i-1],p,T[i],i,len(P)-2,x,td); L.append(x)
            else: x=None
            ch.append(f'{int(at)//60}:{int(at)%60:02d} {T[i]}'); at+=(length(x) if x else 0)+length(p); L.append(os.path.abspath(p))
        open(f'{td}/l','w').write(''.join(f"file '{x}'\n" for x in L))
        # encoded again: the parts and the transitions come from different encoders, plain copying could break the picture
        run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{td}/l','-c:v','libx264','-preset','veryfast','-crf','20','-r',str(FPS),'-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out)
    assert abs(length(out)-at)<2,f'length {length(out)} instead of {at}'; print('\n'.join(ch))

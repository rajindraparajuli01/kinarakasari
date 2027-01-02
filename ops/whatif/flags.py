# "The colours are gone. Name the flag": waving cloth, countdown, the colours run back in. python3 flags.py -> clips/flag_*.mp4 + flags.json. Flags: flagcdn.com (public domain)
import json,subprocess,sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/user/blend/'; W,H,F=1080,1920,25; ft=lambda s:ImageFont.truetype('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',s)
Q=[('ca','CANADA','Number one. A warm-up.','Canada. That leaf gave it away.'),('br','BRAZIL','Number two. Look at the stars.','Brazil. Every star on it is a real star in the sky.'),('jm','JAMAICA','Number three. No text, no stars, just a cross.','Jamaica. Its flag has no red, no white and no blue.'),('ke','KENYA','Number four. It has a shield and two spears.','Kenya. The shield is from the Maasai people.'),('sz','ESWATINI','Number five. Almost nobody gets this one.','Eswatini! A small kingdom in the south of Africa.')]
sm=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
def sky():
    y=np.linspace(0,1,H)[:,None,None]; a=np.array([28,74,140.]); b=np.array([150,196,232.]); im=np.repeat(a+(b-a)*y**.8,W,1); n=np.zeros((H,W),np.float32); r=np.random.default_rng(4)
    for k,g in ((4,1),(9,.55),(20,.3),(44,.16)): n+=g*cv2.resize(r.random((k*2,k)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    n=(n-n.min())/(n.max()-n.min()); c=sm((n-.52)/.35)[...,None]*.75; return (im*(1-c)+np.array([244,248,252.])*c).astype(np.uint8)
BG=cv2.GaussianBlur(sky(),(0,0),5); FW,FH=930,620; X0,Y0=92,470; N=np.random.default_rng(1).normal(0,3,(FH,FW,1))
P={}
X=[('kr',),('za',),('lk',),('bt',)]   # only for the hook, so that no answer is given away
for q in Q+X:
    a=cv2.cvtColor(cv2.imread(f'{D}flags/{q[0]}.png'),cv2.COLOR_BGR2RGB); a=cv2.resize(a,(FW,FH),interpolation=cv2.INTER_AREA).astype(np.float32)+N; g=cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32); lo,hi=np.percentile(g,1),np.percentile(g,99); g=70+(g-lo)/(hi-lo)*165; P[q[0]]=(np.clip(a,0,255).astype(np.float32),np.repeat(np.clip(g,40,245)[...,None],3,2))
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def wave(t):
    u=np.clip((gx-X0)/FW,0,1.05); A=8+34*u**.8; ph=u*9.5-t*5.2+(gy-Y0)/FH*1.1; dz=np.sin(ph)+.45*np.sin(ph*1.9+t*1.7); dy=A*dz*.55; mx=gx-X0+A*.35*np.cos(ph); my=gy-Y0-dy-10*u*u*3; sh=1+.30*u**.4*(np.cos(ph)+.45*1.9*np.cos(ph*1.9+t*1.7))/1.6; return mx,my,sh
def flag(q,t,c):   # c: share of the colours that is back, from the pole outwards
    col,gr=P[q[0]]; mx,my,sh=wave(t); k=sm((c*1.25-np.linspace(0,1,FW))/.22)[None,:,None]; im=gr*(1-k)+col*k; f=cv2.remap(im.astype(np.float32),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=((mx>=0)&(mx<FW)&(my>=0)&(my<FH)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1)[...,None]; o=BG*(1-m)+np.clip(f*sh[...,None],0,255)*m
    p=np.clip(1-np.abs(gx-(X0-14))/15,0,1)[...,None]*(gy>Y0-60)[...,None]; s=np.clip(.45+.55*np.cos((gx-(X0-19))/15*1.5),.2,1)[...,None]; o=o*(1-(p>0))+np.array([226,228,232.])*s*(p>0); return np.clip(o,0,255).astype(np.uint8)
def text(f,s,y,size,col,k=1):
    im=Image.fromarray(f); d=ImageDraw.Draw(im)
    while ft(size).getlength(s)>W-120: size-=4
    d.text((W/2,y),s,font=ft(max(8,int(size*k))),fill=col,anchor='mm',stroke_width=9,stroke_fill=(4,12,30)); return np.array(im)
def ask(i,q,n=5*F):
    for k in range(n):
        t=k/F; f=text(flag(q,t+i,0),f'{i+1} / 5',150,64,(255,255,255))
        if t>=2:
            u=t-2; c=3-int(u); fr=u%1; im=Image.fromarray(f); d=ImageDraw.Draw(im); d.ellipse((W/2-98,206,W/2+98,402),fill=(4,12,30)); d.arc((W/2-88,216,W/2+88,392),-90,-90+360*(1-fr),fill=(255,196,0),width=16); f=text(np.array(im),str(c),304,126,(255,255,255),1+.25*(1-sm(fr*5)))
        yield f
def tell(i,q,n=5*F):
    for k in range(n): yield text(text(flag(q,5+i+k/F,k/F/.9),f'{i+1} / 5',150,64,(255,255,255)),q[1],304,150,(255,214,0),.6+.4*sm(k/5)+.12*np.sin(np.pi*min(1,k/9)))
def hook(n=6*F):
    for k in range(n): j=k//18; q=X[j%4]; yield text(text(flag(q,k/F,1.2-2*(k%18)/18 if k>17 else 1-k/12),'WHO STOLE',185,112,(255,255,255)),'THE COLORS?',318,140,(255,214,0))
def write(n,frames):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',f'{D}clips/flag_{n}.mp4'],stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); assert p.wait()==0
if len(sys.argv)>1:
    R=[list(hook())[4],list(hook(60))[50]]+[list(ask(i,q,70))[60] for i,q in enumerate(Q[:1])]+[next(ask(i,q)) for i,q in enumerate(Q)]+[list(tell(4,Q[4],14))[13]]; Image.fromarray(np.hstack([cv2.resize(r,(270,480)) for r in R])).save(D+'sf.jpg'); sys.exit()
S=[dict(text='Somebody stole the colors from these five flags. Can you still name them?',img=[D+'clips/flag_h.mp4'],stamp='Computer animation')]; write('h',hook())
for i,q in enumerate(Q):
    write(f'{i}a',ask(i,q)); write(f'{i}b',tell(i,q)); S+=[dict(text=q[2],min=5,img=[f'{D}clips/flag_{i}a.mp4'],stamp='Computer animation'),dict(text=q[3],img=[f'{D}clips/flag_{i}b.mp4'],stamp='Computer animation')]
S.append(dict(text='How many did you get? Write your score, and send this to the friend who knows every flag.',img=[D+'clips/flag_h.mp4'],stamp='Computer animation'))
json.dump(dict(brand='gilded',label='',scenes=S),open(D+'flags.json','w'),indent=1)

# "Guess the country from space": real NASA satellite pictures (GIBS Blue Marble), a countdown, then the answer. python3 geo.py -> clips/geo_*.mp4 + geo.json
import json,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/user/blend/'; W,H,F=1080,1920,25; ft=lambda s:ImageFont.truetype('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',s)
Q=[('italy',.50,.44,'ITALY','Number one. This one should be easy.','Italy. Nobody can miss that boot.'),
('iceland',.52,.42,'ICELAND','Number two. Look closely at the ice.','Iceland. The white part is a giant glacier.'),
('madagascar',.48,.50,'MADAGASCAR','Number three. It is a huge island.','Madagascar. It is bigger than France.'),
('srilanka',.47,.50,'SRI LANKA','Number four. Now it gets tricky.','Sri Lanka, just off the coast of India.'),
('cyprus',.45,.42,'CYPRUS','Number five. This is the brutal one.','Cyprus! Look at that long, thin finger.')]
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def view(im,x,y,z):   # x,y: point of the picture that sits at 50 % / 34 % of the screen
    h,w=im.shape[:2]; s=w/W/z; M=np.float32([[s,0,x*w-W/2*s],[0,s,y*h-H*.34*s]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
def write(n,frames):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p',f'{D}clips/geo_{n}.mp4'],stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); assert p.wait()==0
P={}
for q in Q: a=cv2.cvtColor(cv2.imread(f'{D}geo/{q[0]}.jpg'),cv2.COLOR_BGR2RGB); P[q[0]]=cv2.convertScaleAbs(a,alpha=1.35,beta=8)
def text(f,s,y,size,col,k=1):
    im=Image.fromarray(f); d=ImageDraw.Draw(im)
    while ft(size).getlength(s)>W-120: size-=4
    d.text((W/2,y),s,font=ft(max(8,int(size*k))),fill=col,anchor='mm',stroke_width=9,stroke_fill=(4,12,30)); return np.array(im)
def ask(i,q,n=5*F):
    for k in range(n):
        t=k/F; f=view(P[q[0]],q[1],q[2],1.0+.22*k/n); f=text(f,f'{i+1} / 5',150,64,(255,255,255))
        if t>=2:
            u=t-2; c=3-int(u); fr=u%1; im=Image.fromarray(f); d=ImageDraw.Draw(im); d.ellipse((W/2-118,212,W/2+118,448),fill=(4,12,30)); d.arc((W/2-108,222,W/2+108,438),-90,-90+360*(1-fr),fill=(255,196,0),width=18); f=text(np.array(im),str(c),326,150,(255,255,255),1+.25*(1-sm(fr*5)))
        yield f
def tell(i,q,n=5*F):
    for k in range(n): f=view(P[q[0]],q[1],q[2],1.22+.16*sm(k/F)+.02*k/n); f=text(f,f'{i+1} / 5',150,64,(255,255,255)); yield text(f,q[3],325,170,(255,214,0),.6+.4*sm(k/5)+.12*np.sin(np.pi*min(1,k/9)))
def hook(n=6*F):
    for k in range(n): j=(k//13)%5; q=Q[(j+2)%5]; f=view(P[q[0]],q[1],q[2],1.15+.1*(k%13)/13); yield text(text(f,'GUESS THE',235,130,(255,255,255)),'COUNTRY',375,190,(255,214,0))
S=[dict(text='Can you name all five of these countries from space? The last one is brutal.',img=[D+'clips/geo_h.mp4'],stamp='Satellite pictures: NASA')]; write('h',hook())
for i,q in enumerate(Q):
    write(f'{i}a',ask(i,q)); write(f'{i}b',tell(i,q)); S+=[dict(text=q[4],min=5,img=[f'{D}clips/geo_{i}a.mp4'],stamp='Satellite pictures: NASA'),dict(text=q[5],img=[f'{D}clips/geo_{i}b.mp4'],stamp='Satellite pictures: NASA')]
S.append(dict(text='How many did you get? Be honest, and write your score in the comments.',img=[D+'clips/geo_h.mp4'],stamp='Satellite pictures: NASA'))
json.dump(dict(brand='gilded',label='',scenes=S),open(D+'geo.json','w'),indent=1)

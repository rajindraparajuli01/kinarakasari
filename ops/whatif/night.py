# "Guess the country at night": NASA Black Marble (GIBS layer VIIRS_Black_Marble), a countdown, then the answer. python3 night.py -> clips/night_*.mp4 + night.json
import json,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/user/blend/'; W,H,F=1080,1920,25; ft=lambda s:ImageFont.truetype('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',s)
Q=[('italy',.52,.42,'ITALY','Number one. You know this shape.','Italy. Even in the dark, nobody can miss that boot.'),
('egypt',.58,.38,'EGYPT','Number two. Follow the river of light.','Egypt. That glowing line is the Nile. Almost the whole country lives along it.'),
('japan',.58,.42,'JAPAN','Number three. A long chain of islands.','Japan. The brightest spot is Tokyo.'),
('uk',.58,.56,'UNITED KINGDOM','Number four. The biggest light is in the south.','The United Kingdom. And that big light is London.'),
('korea',.60,.40,'SOUTH KOREA','Number five. It looks like an island, but it is not.','South Korea! The dark land above it is North Korea.')]
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def view(im,x,y,z):   # x,y: point of the picture that sits at 50 % / 34 % of the screen
    h,w=im.shape[:2]; s=w/W/z; M=np.float32([[s,0,x*w-W/2*s],[0,s,y*h-H*.34*s]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT,borderValue=(5,5,16))
def write(n,frames):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p',f'{D}clips/night_{n}.mp4'],stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); assert p.wait()==0
P={}
for q in Q: a=cv2.cvtColor(cv2.imread(f'{D}night/{q[0]}.jpg'),cv2.COLOR_BGR2RGB); P[q[0]]=cv2.convertScaleAbs(a,alpha=1.5,beta=0)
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
S=[dict(text='Can you name these five countries, only by their lights at night? The last one is a trap.',img=[D+'clips/night_h.mp4'],stamp='Night lights: NASA')]; write('h',hook())
for i,q in enumerate(Q):
    write(f'{i}a',ask(i,q)); write(f'{i}b',tell(i,q)); S+=[dict(text=q[4],min=5,img=[f'{D}clips/night_{i}a.mp4'],stamp='Night lights: NASA'),dict(text=q[5],img=[f'{D}clips/night_{i}b.mp4'],stamp='Night lights: NASA')]
S.append(dict(text='How many did you get? Be honest, and write your score in the comments.',img=[D+'clips/night_h.mp4'],stamp='Night lights: NASA'))
json.dump(dict(brand='gilded',label='',scenes=S),open(D+'night.json','w'),indent=1)

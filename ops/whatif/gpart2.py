# finishing of the channel art: space background, glow, tagline -> ops/assets/gp_logo.png, gp_watermark.png, gp_banner.jpg
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A='/home/user/kinarakasari/ops/assets/'; F='/home/user/kinarakasari/ops/fonts/Poppins-Bold.ttf'
def finish(k,W,H,blobs,stars,seed=5):
    rng=np.random.default_rng(seed); y,x=np.mgrid[0:H,0:W]/H; b=np.zeros((H,W,3))+np.array([10,6,32])
    for cx,cy,r,c,a in blobs: b+=np.exp(-((x-cx*W/H)**2+(y-cy)**2)/r**2)[...,None]*np.array(c)*a
    cl=np.asarray(Image.fromarray(rng.integers(0,255,(7,7*W//H)).astype('uint8')).resize((W,H),Image.BICUBIC),float)*.6+np.asarray(Image.fromarray(rng.integers(0,255,(18,18*W//H)).astype('uint8')).resize((W,H),Image.BICUBIC),float)*.4
    b*=(.62+.62*cl/255)[...,None]; im=Image.fromarray(np.clip(b+rng.normal(0,1.2,(H,W,1)),0,255).astype('uint8')).convert('RGBA')
    st=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(st)
    for _ in range(stars): px,py,s=rng.random()*W,rng.random()*H,rng.choice([.8,1.2,1.8,2.8],p=[.5,.3,.15,.05])*H/1000; d.ellipse((px-s,py-s,px+s,py+s),fill=(*((255,255,255),(190,210,255),(255,215,190))[rng.integers(3)],int(rng.integers(90,255))))
    im.alpha_composite(st.filter(ImageFilter.GaussianBlur(H/250))); im.alpha_composite(st)
    fg=Image.open(f'out/gpart_{k}.png').convert('RGBA').resize((W,H),Image.LANCZOS)
    halo=fg.filter(ImageFilter.GaussianBlur(H/32)); halo.putalpha(halo.getchannel('A').point(lambda v:int(v*.5))); im.alpha_composite(halo); im.alpha_composite(fg)
    a=np.asarray(im.convert('RGB'),float); hi=Image.fromarray(np.clip((a-150)*1.5,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(H/70)); return Image.fromarray(np.clip(a+np.asarray(hi,float)*.26,0,255).astype('uint8'))
V,P,T=(84,40,190),(190,30,130),(10,110,150)
l=finish('logo',1000,1000,[(.5,.33,.42,V,.95),(.15,.85,.4,T,.6),(.9,.8,.4,P,.6)],130); l.save(A+'gp_logo.png')
m=Image.new('L',(4000,4000)); ImageDraw.Draw(m).ellipse((16,16,3984,3984),fill=255); w=l.copy(); w.putalpha(m.resize((1000,1000),Image.LANCZOS)); w.resize((300,300),Image.LANCZOS).save(A+'gp_watermark.png')
b=finish('banner',2560,1440,[(.5,.5,.42,V,1),(.08,.3,.55,T,.75),(.93,.45,.55,P,.75),(.5,1,.5,(30,50,170),.6),(.55,.05,.4,P,.35)],520)
d=ImageDraw.Draw(b); f=ImageFont.truetype(F,40); s='MARBLES  •  MUSIC  •  PHYSICS'; w=d.textlength(s,font=f); cy=885; d.rounded_rectangle((1280-w/2-34,cy-34,1280+w/2+34,cy+34),34,fill=(18,10,52),outline=(255,196,46),width=3); d.text((1280,cy),s,font=f,fill='white',anchor='mm')
b.save(A+'gp_banner.jpg',quality=94)

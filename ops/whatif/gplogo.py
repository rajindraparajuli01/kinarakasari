# Gravity Plays logo: gold ball bouncing down three keys -> assets/gp_logo.png (profile, 1024) and assets/gp_watermark.png (YouTube watermark, 300, see-through outside the circle)
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
N=2048; Y,X=np.mgrid[0:N,0:N]/N
bg=np.zeros((N,N,3)); q=np.clip(np.hypot(X-.5,Y-.38)/.75,0,1)[...,None]; bg=np.array([74,38,130])*(1-q)+np.array([14,8,34])*q; im=Image.fromarray(bg.astype('uint8')).convert('RGBA')
g=Image.new('RGBA',(N,N)); d=ImageDraw.Draw(g); S=lambda *v:[int(x*N) for x in v]
K=[(.16,.565,(38,222,205)),(.39,.655,(255,92,190)),(.62,.745,(120,104,255))]
for x,y,c in K:
    d.rounded_rectangle(S(x,y,x+.22,y+.105),int(.03*N),fill=tuple(int(v*.55) for v in c)); d.rounded_rectangle(S(x,y,x+.22,y+.078),int(.03*N),fill=c); d.rounded_rectangle(S(x+.025,y+.012,x+.195,y+.026),int(.007*N),fill=tuple(int(v+(255-v)*.55) for v in c))
r=.175
arc=[(.20+.30*k,.50-.52*k+.37*k*k) for k in np.linspace(0,1,13)[:-3]]
for i,(x,y) in enumerate(arc): s=.012+.022*i/len(arc); d.ellipse(S(x-s,y-s,x+s,y+s),fill=(255,214,90,int(60+150*i/len(arc))))
glow=g.filter(ImageFilter.GaussianBlur(40)); im.alpha_composite(glow); im.alpha_composite(g)
cx,cy=.53,.345; D=np.hypot(X-cx,Y-cy)/r; h=np.clip(np.hypot(X-cx+.045,Y-cy+.05)/(r*1.55),0,1)[...,None]; col=np.array([255,232,130])*(1-h)+np.array([226,120,8])*h; a=np.clip((1-D)*r*N/2,0,1)
b=np.dstack([col,a*255]).astype('uint8'); B=Image.fromarray(b,'RGBA'); hl=Image.new('RGBA',(N,N),(255,255,235,0)); ImageDraw.Draw(hl).ellipse(S(cx-.10,cy-.115,cx-.03,cy-.06),fill=(255,255,235,225)); halo=Image.new('RGBA',(N,N)); ImageDraw.Draw(halo).ellipse(S(cx-r*1.15,cy-r*1.15,cx+r*1.15,cy+r*1.15),fill=(255,180,40,150))
for l in (halo.filter(ImageFilter.GaussianBlur(70)),B,hl.filter(ImageFilter.GaussianBlur(7))): im.alpha_composite(l)
im.convert('RGB').resize((1024,1024),Image.LANCZOS).save('assets/gp_logo.png')
m=Image.new('L',(N,N)); ImageDraw.Draw(m).ellipse([8,8,N-8,N-8],fill=255); w=im.copy(); w.putalpha(m); w.resize((300,300),Image.LANCZOS).save('assets/gp_watermark.png')

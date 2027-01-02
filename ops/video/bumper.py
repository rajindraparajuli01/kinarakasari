# Channel intro/outro clips, rebuilt on 26 Dec from the user's own older videos. bumper(brand, kind, W, H, out)
# kina: teal, logo pops in, name, light sweep, fade (2.5 s) | exit card with FOLLOW (4 s). gilded: gold seal, rings, title wipe, white flash (1.6 s tall, 3 s wide) | FOLLOW -> FOLLOWING click (4 s).
# Wide videos say SUBSCRIBE; the wide Gilded exit lasts 10 s and keeps the right half free for YouTube end-screen buttons.
import os,math,random,subprocess,wave,tempfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
H0=os.path.dirname(os.path.abspath(__file__)); FPS=25
def F(n,s,w=None):
    f=ImageFont.truetype(f'{H0}/../fonts/{n}.ttf',int(s),layout_engine=ImageFont.Layout.RAQM)
    if w: f.set_variation_by_axes([w])
    return f
ramp=lambda t,a,d:min(1,max(0,(t-a)/d))
ease=lambda t,a,d:1-(1-ramp(t,a,d))**3
def pop(t,a,d,b=1.9): u=ramp(t,a,d)-1; return u*u*((b+1)*u+b)+1   # overshoots a little, then settles
def duration(brand,kind,tall): return (2.5 if brand=='kina' else 1.6 if tall else 3.0) if kind=='intro' else (10.0 if brand=='gilded' and not tall else 4.0)
def sound(f,brand,kind,dur):
    sr=44100; t=np.arange(int(sr*dur))/sr; rng=np.random.default_rng(3); x=np.zeros_like(t); nz=rng.standard_normal(len(t))
    def whoosh(c,w,g): return nz*np.exp(-((t-c)/w)**2)*g
    def note(a,fr,g,k): u=np.clip(t-a,0,None); return (t>=a)*np.sin(2*np.pi*fr*u)*np.exp(-u*k)*np.minimum(1,u/.006)*g
    if brand=='kina':
        x+=whoosh(.28,.14,.07); seq=((.62,523.3),(.74,659.3),(.86,784),(.98,1046.5)) if kind=='intro' else ((.5,659.3),(.62,1046.5))
        x+=sum(note(a,fr,.17,2.2) for a,fr in seq)+sum(note(.62,fr,.05,.9) for fr in (130.8,196))
    else:
        x+=whoosh(.14,.09,.09)+note(.2,55,.5,3)+note(.2,82.4,.2,3)+sum(note(.24,fr,.07,1.1) for fr in (220,277.2,329.6,440))
        if kind=='intro': x+=whoosh(dur-.15,.2,.1)
        else: x+=(np.abs(t-CLICK)<.012)*nz*.12+note(CLICK+.02,880,.14,7)+note(CLICK+.1,1318.5,.12,5)
        if dur>5: x+=sum(np.sin(2*np.pi*fr*t) for fr in (110,164.8,220))*.022*np.minimum(1,t/1.5)
    x=np.clip(x,-.9,.9)*np.minimum(1,(dur-t)/.25)
    with wave.open(f,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())
CLICK=1.75
def disc(brand,q):
    im=Image.open(f"{H0}/../assets/{'logo_v6' if brand=='kina' else 'gilded_seal'}.jpg").convert('RGB')
    if brand=='gilded': w=im.width; c=int(w*.036); im=im.crop((c,c,w-c,w-c))
    im=im.resize((q,q),Image.LANCZOS); m=Image.new('L',(q*2,q*2),0); ImageDraw.Draw(m).ellipse((3,3,q*2-4,q*2-4),fill=255); im.putalpha(m.resize((q,q),Image.LANCZOS)); return im
def ground(W,H,cx,cy,mid,edge):
    y,x=np.mgrid[0:H,0:W]; r=np.clip(np.hypot((x-cx)/(W*.62),(y-cy)/(H*.72)),0,1)[...,None]**1.15
    return Image.fromarray((np.array(mid)*(1-r)+np.array(edge)*r+np.random.default_rng(1).random((H,W,1))).astype('uint8'))
def glow(q,col,a):
    n=int(q*1.6); g=Image.new('L',(n,n),0); o=(n-q)//2; ImageDraw.Draw(g).ellipse((o,o,n-o,n-o),fill=a); im=Image.new('RGBA',(n,n),(*col,0)); im.putalpha(g.filter(ImageFilter.GaussianBlur(q*.09))); return im
def gold(lines,font,k):   # gradient gold title with black edge and glow; also returns the letter mask for the glint
    w=int(max(font.getlength(l) for l in lines)+90*k); lh=int(font.size*1.2); h=lh*len(lines)+int(60*k); m=Image.new('L',(w,h),0); e=m.copy()
    for i,l in enumerate(lines):
        p=(w/2,30*k+i*lh); ImageDraw.Draw(m).text(p,l,font=font,fill=255,anchor='mt'); ImageDraw.Draw(e).text(p,l,font=font,fill=255,anchor='mt',stroke_width=max(2,int(4*k)))
    g=np.zeros((h,w,3),'uint8'); v=((np.arange(h)-30*k)%lh/lh)[:,None]; g[:]=(np.array([255,224,110])*(1-v)+np.array([205,140,40])*v)[:,None,:].astype('uint8')
    o=Image.new('RGBA',(w,h),(230,140,40,0)); o.putalpha(e.filter(ImageFilter.GaussianBlur(14*k)).point(lambda a:int(a*.6))); b=Image.new('RGBA',(w,h),(12,7,2,0)); b.putalpha(e); o.alpha_composite(b); f=Image.fromarray(g).convert('RGBA'); f.putalpha(m); o.alpha_composite(f); return o,m
def paste(im,a,x,y,al=1.0):
    if al<=0: return
    if al<1: a=a.copy(); a.putalpha(a.getchannel('A').point(lambda v:int(v*al)))
    im.paste(a,(int(x-a.width/2),int(y-a.height/2)),a)
def text(t,f,col,k):
    w=int(f.getlength(t)+20*k); a=Image.new('RGBA',(w,int(f.size*1.7)),(*col[:3],0)); ImageDraw.Draw(a).text((w/2,a.height/2),t,font=f,fill=col,anchor='mm'); return a
def pill(t,f,bg,fg,k,tick=False):
    w,h=int(f.getlength(t)+(150 if tick else 110)*k),int(118*k); S=3; a=Image.new('RGBA',(w*S,h*S),(*bg,0)); ImageDraw.Draw(a).rounded_rectangle((0,0,w*S-1,h*S-1),h*S//2,fill=bg); a=a.resize((w,h),Image.LANCZOS)
    d=ImageDraw.Draw(a); x=w/2-(24*k if tick else 0); d.text((x,h/2),t,font=f,fill=fg,anchor='mm')
    if tick: x+=f.getlength(t)/2+22*k; d.line([(x,h*.52),(x+13*k,h*.65),(x+38*k,h*.34)],fill=fg,width=int(7*k),joint='curve')
    return a
def bumper(brand,kind,W,H,out):
    tall=H>W; intro=kind=='intro'; dur=duration(brand,kind,tall); k=1.0 if tall else .82; G=brand=='gilded'
    cx=W*.27 if dur>5 else W/2; q=int((480 if G else 640) if intro else (440 if G else 360)); q=int(q*(1 if tall else .8)); cy=H*(.36 if G else .42) if tall and intro else H*.27 if tall else H*(.36 if intro else .26)
    bg=ground(W,H,cx if G else W/2,H*.48,(44,24,10) if G else (0,60,80),(10,6,3) if G else (1,10,20)); lo=disc(brand,q); gl=glow(q,(255,150,40) if G else (0,190,210),190 if intro or G else 60)
    rng=random.Random(5); dust=[(rng.random()*W,rng.random()*H,rng.uniform(1,3.4)*k,rng.uniform(8,34),rng.random()*6) for _ in range(110)] if G else []
    y0=cy+q/2; word='FOLLOW' if tall else 'SUBSCRIBE'
    if G:
        ti,mask=gold(['THE GILDED','HOURGLASS'] if tall and intro else ['THE GILDED HOURGLASS'] if intro else [word+' FOR MORE'],F('Anton-Regular',(150 if intro else 136 if tall else 122)*k),k); gy=y0+(110 if intro else 80)*k+ti.height/2
        if intro: subs=[(text('WHAT IF  •  REAL  •  UNBELIEVABLE',F('Montserrat',44*k,700),(240,185,80,255),k),gy+ti.height/2+40*k,.75)]
        else:
            by=gy+ti.height/2+90*k; fb=F('Montserrat',50*k,800); b1=pill(word,fb,(254,44,85),(255,255,255),k); b2=pill('FOLLOWING' if tall else 'SUBSCRIBED',fb,(66,66,66),(255,255,255),k,True)
            subs=[(text('NEW VIDEOS EVERY DAY',F('Montserrat',44*k,700),(255,240,215,255),k),by+130*k,.8),(text('@thegildedhourglass',F('Montserrat',46*k,700),(240,185,80,255),k),by+205*k,.9)]
    elif intro: subs=[(text('KINA RA KASARI',F('Poppins-ExtraBold',86*k),(255,255,255,255),k),y0+100*k,.7),(text('HISTORY  •  MYSTERY  •  TRUE STORIES',F('Poppins-SemiBold',42*k),(245,166,50,255),k),y0+172*k,.78)]
    else:
        by=y0+235*k; b1=pill(word,F('Poppins-ExtraBold',66*k),(255,255,255),(8,10,14),k)
        subs=[(text('भिडियो मन पर्‍यो? लाइक र सेयर गर्नुहोस्',F('Mukta-Bold',66*k),(255,255,255,255),k),y0+100*k,.5),(text('Facebook · Instagram · YouTube: Kina Ra Kasari',F('Poppins-SemiBold',36*k),(165,215,232,255),k),by+130*k,.68),(text('TikTok: @kina.ra.kassari',F('Poppins-SemiBold',36*k),(165,215,232,255),k),by+185*k,.76)]
    td=tempfile.mkdtemp(dir=os.environ.get('TMPD','/tmp')); sound(f'{td}/a.wav',brand,kind,dur)
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{td}/a.wav','-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-ac','2',out],stdin=subprocess.PIPE)
    for i in range(round(dur*FPS)):
        t=i/FPS; im=bg.copy(); d=ImageDraw.Draw(im,'RGBA')
        for x,y,r,v,p in dust: yy=(y-v*t*3)%H; d.ellipse((x-r,yy-r,x+r,yy+r),fill=(255,190,90,int(130+110*math.sin(t*4+p))))
        if G:
            for a in (.45,.62,.8) if intro else (.6,1.0):
                u=ramp(t,a,1.1)
                if 0<u<1: r=q*(.5+.75*u); d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(255,200,100,int(170*(1-u))),width=max(2,int(3*k)))
        s=(.35+.65*pop(t,0,.5)) if not G else 1.12-.12*ease(t,0,.5); a=ramp(t,0,.12); rot=(-14*(1-ease(t,0,.45))) if not G and intro else 0
        g2=gl.resize((int(gl.width*s),)*2,Image.BILINEAR); paste(im,g2,cx,cy,a*(.85+.15*math.sin(t*5)))
        l2=lo.resize((max(2,int(q*s)),)*2,Image.LANCZOS); paste(im,l2.rotate(rot,Image.BICUBIC) if rot else l2,cx,cy,a)
        if G:
            w=ramp(t,.4,.4)
            if w>0:
                tt=ti.copy(); gp=ramp(t,.95 if intro else 1.2,.5)
                if 0<gp<1: band=Image.new('L',ti.size,0); x=gp*ti.width*1.2-ti.width*.1; ImageDraw.Draw(band).polygon([(x,0),(x+80*k,0),(x+30*k,ti.height),(x-50*k,ti.height)],fill=210); wh=Image.new('RGBA',ti.size,(255,252,235,0)); wh.putalpha(ImageChops.multiply(band.filter(ImageFilter.GaussianBlur(9*k)),mask)); tt.alpha_composite(wh)
                if w<1: cut=np.clip((w*ti.width*1.15-np.arange(ti.width))/(ti.width*.12),0,1); tt.putalpha(Image.fromarray((np.array(tt.getchannel('A'))*cut[None,:]).astype('uint8')))
                paste(im,tt,cx,gy)
        for tx,y,a in subs: z=ease(t,a,.3); paste(im,tx,cx,y+24*k*(1-z),z)
        if not intro:
            if G:
                done=t>=CLICK; z=pop(t,.5,.4,1.4); b=b2 if done else b1; s=1-.09*math.exp(-((t-CLICK)/.07)**2)
                paste(im,b.resize((int(b.width*s),int(b.height*s)),Image.LANCZOS),cx,by+200*k*(1-z),ramp(t,.5,.12))
                m=ease(t,.95,.7); px,py=cx+(420*(1-m)+40)*k,by+(420*(1-m)+14)*k
                if t>CLICK: r=170*k*ramp(t,CLICK,.45); f=1-ramp(t,CLICK,.45); d.ellipse((px-r,py-r,px+r,py+r),outline=(255,255,255,int(230*f)),width=max(2,int(4*k))) if f>0 else None
                if .95<t<CLICK+1.1: c=[(0,0),(0,58),(14,46),(24,68),(34,63),(24,42),(42,42)]; d.polygon([(px+x*k,py+y*k) for x,y in c],fill=(255,255,255),outline=(20,20,20))
            else: s=pop(t,.55,.35)*(1+.045*math.sin(max(0,t-1)*5.2)); paste(im,b1.resize((max(2,int(b1.width*s)),max(2,int(b1.height*s))),Image.LANCZOS),cx,by,ramp(t,.55,.1))
        if not G and intro and 1.25<t<2.05:
            x=W*(-.15+1.35*(t-1.25)/.8); sw=Image.new('L',(W//4,H//4),0); ImageDraw.Draw(sw).polygon([(x/4+H*.022,0),(x/4+H*.022+W*.028,0),(x/4-H*.022+W*.028,H/4),(x/4-H*.022,H/4)],fill=95); im.paste((225,240,245),(0,0),sw.filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BILINEAR))
        e=dur-1/FPS-t
        if G and intro and e<.2: im=Image.blend(im,Image.new('RGB',(W,H),(245,240,232)),1-e/.2)
        elif G and not intro and t<.2: im=Image.blend(Image.new('RGB',(W,H),(245,240,232)),im,t/.2)
        elif e<.3 and not (G and intro): im=im.point(lambda v,z=max(0,e/.3):int(v*z))
        pr.stdin.write(im.tobytes())
    pr.stdin.close()
    if pr.wait(): raise RuntimeError('bumper render failed')
    subprocess.run(['rm','-rf',td]); return out
if __name__=='__main__':
    import sys; b,k,f,o=sys.argv[1:5]; bumper(b,k,*((1920,1080) if f=='long' else (1080,1920)),o)

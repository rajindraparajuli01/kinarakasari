# Channel intro/outro clips. bumper(brand, kind, W, H, out): gilded intro 3 s, gilded outro 10 s (right side left empty for YouTube end-screen buttons), 2 s sign-off for Shorts/Reels.
import os,math,subprocess,wave,tempfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H0=os.path.dirname(os.path.abspath(__file__)); GOLD=(232,190,92)
F=lambda w,s:ImageFont.truetype(f'{H0}/../fonts/Mukta-{w}.ttf',int(s),layout_engine=ImageFont.Layout.RAQM)
ease=lambda t,a,d:1-(1-min(1,max(0,(t-a)/d)))**3
def sound(f,dur):
    sr=44100; t=np.arange(int(sr*dur))/sr; x=np.zeros_like(t)
    for a,fr in ((0,220),(.12,329.6),(.24,440),(.4,659.3)):
        u=np.clip(t-a,0,None); x+=(t>=a)*np.sin(2*np.pi*fr*u)*np.exp(-u*1.6)*.16
    if dur>5: x+=sum(np.sin(2*np.pi*fr*t) for fr in (110,164.8,220))*.03*np.minimum(1,t/1.5)
    x*=np.minimum(1,(dur-t)/.5)
    with wave.open(f,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes())
def hourglass(s,p):
    k=3; im=Image.new('RGBA',(int(s*.7)*k,int(s)*k),(0,0,0,0)); d=ImageDraw.Draw(im); w,h=im.size; c=w/2; m=h/2; r=w*.36; n=w*.03; top=h*.1; lw=int(w*.03)
    half=lambda q:n+(r-n)*math.sin(min(1,q)*math.pi/2)
    pts=[(q/30,half(q/30)) for q in range(31)]
    up=[(c-x,m-(m-top)*q) for q,x in pts]; ur=[(c+x,m-(m-top)*q) for q,x in pts]
    lv=.8*(1-p)
    if lv>.02:
        sp=[(q*lv/20,half(q*lv/20)*.9) for q in range(21)]
        d.polygon([(c-x,m-(m-top)*q) for q,x in sp]+[(c+x,m-(m-top)*q) for q,x in sp[::-1]],fill=GOLD)
    hi=(m-top)*(.12+.45*p); b=h-top; d.polygon([(c-r*.88,b),(c+r*.88,b),(c+r*.2,b-hi),(c,b-hi*1.1),(c-r*.2,b-hi)],fill=GOLD)
    d.line((c,m,c,b-hi),fill=GOLD,width=max(2,lw//2))
    for side in (up,ur): d.line(side,fill=(255,236,180),width=lw,joint='curve'); d.line([(x,h-y) for x,y in side],fill=(255,236,180),width=lw,joint='curve')
    for y in (top,b): d.rounded_rectangle((c-r*1.25,y-w*.045,c+r*1.25,y+w*.045),w*.04,fill=GOLD)
    return im.resize((w//k,h//k),Image.LANCZOS)
def bumper(brand,kind,W,H,out):
    tall=H>W; full=brand=='gilded' and not tall; dur={'intro':3.0,'outro':10.0}[kind] if full else 2.0
    td=tempfile.mkdtemp(dir=os.environ.get('TMPD','/tmp')); sound(f'{td}/a.wav',dur)
    glow=Image.new('RGB',(W,H),(10,9,8)); cx=W*.25 if full and kind=='outro' else W/2; R=int(min(W,H)*.42)
    ImageDraw.Draw(glow).ellipse((cx-R,H*.4-R,cx+R,H*.4+R),fill=(62,46,16)); glow=glow.filter(ImageFilter.GaussianBlur(R//2))
    logo=None
    if brand=='kina':
        L=Image.open(f'{H0}/../assets/logo_v6.jpg').convert('RGB'); q=int(min(W,H)*.5); logo=L.resize((q,q),Image.LANCZOS); mask=Image.new('L',(q*2,q*2),0); ImageDraw.Draw(mask).ellipse((0,0,q*2,q*2),fill=255); logo.putalpha(mask.resize((q,q),Image.LANCZOS))
        rows=[('KINA RA KASARI','ExtraBold',104,(255,212,0)),('समाचार, सजिलो भाषामा' if kind=='intro' else 'थप भिडियोका लागि फलो गर्नुहोस्','SemiBold',58,(255,255,255))]
    elif kind=='outro' and full: rows=[('THE GILDED HOURGLASS','ExtraBold',72,GOLD),('Thank you for watching','SemiBold',46,(255,255,255)),('A new mystery every day','Medium',40,(205,200,190))]
    else: rows=[('THE GILDED HOURGLASS','ExtraBold',116 if full else 82,GOLD),('Real mysteries, told with care' if full else 'Full story on the channel','Medium',50,(235,230,220))]
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-i',f'{td}/a.wav','-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-ac','2',out],stdin=subprocess.PIPE)
    for i in range(int(dur*25)):
        t=i/25; im=glow.copy(); e=ease(t,0,.6); s=.85+.15*e+.02*t/dur
        art=logo if logo else hourglass(int(H*(.3 if tall else .42)),t/dur)
        a=art.resize((int(art.width*s),int(art.height*s)),Image.LANCZOS); a.putalpha(a.getchannel('A').point(lambda v:int(v*e)))
        im.paste(a,(int(cx-a.width/2),int(H*.38-a.height/2)),a); o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o); y=H*(.55 if tall else .63)
        for j,(tx,wt,sz,col) in enumerate(rows):
            z=ease(t,.25+.15*j,.5); d.text((cx,y+36*(1-z)),tx,font=F(wt,sz),fill=(*col,int(255*z)),anchor='mt'); y+=sz*1.35
        im.paste(o,(0,0),o); k=min(1,(dur-1/25-t)/.3)
        pr.stdin.write((im if k>=1 else im.point(lambda v:int(v*max(0,k)))).tobytes())
    pr.stdin.close()
    if pr.wait(): raise RuntimeError('bumper render failed')
    subprocess.run(['rm','-rf',td]); return out
if __name__=='__main__':
    import sys; b,k,f,o=sys.argv[1:5]; bumper(b,k,*((1920,1080) if f=='long' else (1080,1920)),o)

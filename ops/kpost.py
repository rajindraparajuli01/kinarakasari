# Kina Ra Kasari post design v3 (dark), rebuilt 22 Dec. usage: python3 kpost.py spec.json outbase  -> outbase.jpg (1080x1350) + outbase_story.jpg (1080x1920)
# spec: photo, fy (0-1 vertical focus), tag, kicker, head [line1, "*yellow line*"], sub (with ^red^ parts)
import sys,json,re,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D=os.path.dirname(os.path.abspath(__file__)); F=lambda w,s:ImageFont.truetype(f'{D}/fonts/Mukta-{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
BG=(12,12,14); Y=(255,212,0); R=(230,32,42); W=(255,255,255)
def cover(im,w,h,fy):
    s=max(w/im.width,h/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=(im.width-w)//2; y=int((im.height-h)*fy); return im.crop((x,y,x+w,y+h))
def grade(im):
    im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.12)
    w,h=im.size; v=Image.new('L',(w,h),0); d=ImageDraw.Draw(v); d.ellipse((-w*.25,-h*.25,w*1.25,h*1.25),fill=255); v=v.filter(ImageFilter.GaussianBlur(w//6))
    return Image.composite(im,Image.new('RGB',(w,h),(0,0,0)),v.point(lambda p:int(140+p*115/255)))
def fit(d,txt,w,maxs,wt):
    s=maxs
    while s>30 and d.textlength(txt,font=F(wt,s))>w: s-=2
    return F(wt,s)
def rich(d,cx,y,txt,font,base,hl):
    parts=re.split(r'(\^[^^]+\^)',txt); tw=sum(d.textlength(p.strip('^'),font=font) for p in parts); x=cx-tw/2
    for p in parts:
        c=hl if p.startswith('^') else base; p=p.strip('^'); d.text((x,y),p,font=font,fill=c,anchor='ls'); x+=d.textlength(p,font=font)
def render(s,W_,H_,photoH,y0):
    c=Image.new('RGB',(W_,H_),BG); ph=grade(cover(Image.open(s['photo']).convert('RGB'),W_,photoH,s.get('fy',0.5))); c.paste(ph,(0,0))
    g=Image.new('L',(1,256)); [g.putpixel((0,i),min(255,int(255*(i/255)**1.6))) for i in range(256)]
    fade=g.resize((W_,int(photoH*0.42))); c.paste(Image.new('RGB',fade.size,BG),(0,photoH-fade.height),fade)
    d=ImageDraw.Draw(c)
    lg=Image.open(f'{D}/assets/logo_v6.jpg').convert('RGB').resize((96,96),Image.LANCZOS); c.paste(lg,(36,32))
    kf=F('Bold',36); kw=d.textlength(s['kicker'],font=kf); d.rounded_rectangle((150,52,150+kw+40,108),12,fill=(0,0,0)); d.text((170,80),s['kicker'],font=kf,fill=Y,anchor='lm')
    tf=F('ExtraBold',46); tw=d.textlength(s['tag'],font=tf); d.rectangle((W_/2-tw/2-22,y0,W_/2+tw/2+22,y0+70),fill=R); d.text((W_/2,y0+35),s['tag'],font=tf,fill=W,anchor='mm')
    y=y0+190
    for ln in s['head']:
        col=Y if ln.startswith('*') else W; ln=ln.strip('*'); f=fit(d,ln,W_-100,116,'ExtraBold'); d.text((W_/2,y),ln,font=f,fill=col,anchor='ms'); y+=f.size*0.98
    sf=fit(d,s['sub'].replace('^',''),W_-110,48,'SemiBold'); rich(d,W_/2,y-6,s['sub'],sf,W,R)
    fy_=H_-60; d.line((70,fy_,330,fy_),fill=R,width=8); d.text((360,fy_),'@kasarikinara',font=F('Medium',32),fill=(150,150,150),anchor='lm')
    c.paste(lg.resize((64,64)),(650,fy_-32)); d.text((726,fy_),'Kina Ra Kasari',font=F('Bold',38),fill=W,anchor='lm')
    return c
s=json.load(open(sys.argv[1])); o=sys.argv[2]
render(s,1080,1350,760,676).save(o+'.jpg',quality=92)
render(s,1080,1920,1100,1080).save(o+'_story.jpg',quality=92); print('ok',o)

# Kina Ra Kasari post design v4 (dark, topic colours, 3-5 line summary; user, 28 Dec). usage: python3 kpost.py spec.json outbase  -> outbase.jpg (1080x1350) + outbase_story.jpg (1080x1920)
# spec: photo, fy (0-1 vertical focus), tag, kicker, head [line1, "*coloured line*"], theme (a key of T), sum (2-3 full sentences, 25-45 words, key facts marked ^colour 1^ and ~colour 2~)
import sys,json,re,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D=os.path.dirname(os.path.abspath(__file__)); F=lambda w,s:ImageFont.truetype(f'{D}/fonts/Mukta-{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
W=(255,255,255); Y=(255,212,0)
# theme: tag box, big line, ^colour 1^, ~colour 2~, background
T={'alert':((230,32,42),Y,(255,86,86),Y,(20,7,9)),            # crime, accident, war, disaster
 'money':((0,140,76),(255,208,60),(64,224,136),(255,208,60),(5,20,13)),   # prices, bank, jobs, market
 'politics':((34,84,196),(255,196,46),(118,176,255),(255,196,46),(8,12,30)), # government, court, parliament
 'tech':((0,112,214),(72,214,255),(72,214,255),(255,220,90),(5,13,30)),   # tech, science, space, weather
 'sport':((222,84,0),(255,158,36),(255,158,36),(142,232,92),(22,11,4)),
 'nature':((44,132,52),(192,240,92),(150,230,100),(255,214,80),(7,19,8)), # farming, animals, environment, travel
 'joy':((214,36,116),(255,192,64),(255,124,178),(255,192,64),(24,7,20))}   # film, music, festival, feel-good
s=json.load(open(sys.argv[1])); o=sys.argv[2]
R,HC,C1,C2,BG=T[s['theme']]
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
def para(d,x,y,w,h,txt):
    # left-aligned summary in the largest size that fits the box
    ws=[]; col=W
    for p in re.split(r'([\^~])',txt):
        if p in '^~' and p: n=C1 if p=='^' else C2; col=W if col==n else n
        else: ws+=[(k,col,g) for k,g in re.findall(r'(\S+)(\s*)',p)] if not p[:1].isspace() else [(' ',col,'')]+[(k,col,g) for k,g in re.findall(r'(\S+)(\s*)',p)]
    for z in range(54,29,-1):
        f=F('SemiBold',z); sp=d.textlength(' ',font=f); lines=[[]]; cx=0; word=[]
        def put(word):
            nonlocal cx
            ln=sum(d.textlength(k,font=f) for k,_ in word)
            if cx and cx+ln>w: lines.append([]); cx=0
            for k,c in word: lines[-1].append((cx,k,c)); cx+=d.textlength(k,font=f)
            cx+=sp
        for k,c,g in ws:
            if k==' ':
                if word: put(word); word=[]
                continue
            word.append((k,c))
            if g: put(word); word=[]
        if word: put(word)
        if len(lines)*z*1.36<=h: break
    else: raise SystemExit('sum is too long, shorten it')
    for n,l in enumerate(lines):
        for a,k,c in l: d.text((x+a,y+(n+.8)*z*1.36),k,font=f,fill=c,anchor='ls')
def render(s,W_,H_,photoH,y0):
    c=Image.new('RGB',(W_,H_),BG); ph=grade(cover(Image.open(s['photo']).convert('RGB'),W_,photoH,s.get('fy',0.5))); c.paste(ph,(0,0))
    g=Image.new('L',(1,256)); [g.putpixel((0,i),min(255,int(255*(i/255)**1.6))) for i in range(256)]
    fade=g.resize((W_,int(photoH*0.42))); c.paste(Image.new('RGB',fade.size,BG),(0,photoH-fade.height),fade)
    d=ImageDraw.Draw(c)
    lg=Image.open(f'{D}/assets/logo_v6.jpg').convert('RGB').resize((96,96),Image.LANCZOS); c.paste(lg,(36,32))
    kf=F('Bold',36); kw=d.textlength(s['kicker'],font=kf); d.rounded_rectangle((150,52,150+kw+40,108),12,fill=(0,0,0)); d.text((170,80),s['kicker'],font=kf,fill=Y,anchor='lm')
    tf=F('ExtraBold',46); tw=d.textlength(s['tag'],font=tf); d.rectangle((W_/2-tw/2-22,y0,W_/2+tw/2+22,y0+70),fill=R); d.text((W_/2,y0+35),s['tag'],font=tf,fill=W,anchor='mm')
    y=y0+166
    for ln in s['head']:
        col=HC if ln.startswith('*') else W; ln=ln.strip('*'); f=fit(d,ln,W_-100,100,'ExtraBold'); d.text((W_/2,y),ln,font=f,fill=col,anchor='ms'); y+=f.size*0.98
    y-=34; d.rectangle((60,y,W_-60,y+4),fill=R); y+=18
    para(d,60,y,W_-120,H_-112-y if H_<1900 else 420,s['sum'])
    fy_=H_-60; d.line((70,fy_,330,fy_),fill=R,width=8); d.text((360,fy_),'@kasarikinara',font=F('Medium',32),fill=(150,150,150),anchor='lm')
    c.paste(lg.resize((64,64)),(650,fy_-32)); d.text((726,fy_),'Kina Ra Kasari',font=F('Bold',38),fill=W,anchor='lm')
    return c
render(s,1080,1350,690,590).save(o+'.jpg',quality=92)
render(s,1080,1920,1060,1000).save(o+'_story.jpg',quality=92); print('ok',o)

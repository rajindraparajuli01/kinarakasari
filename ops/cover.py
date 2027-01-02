# Tall cover (thumbnail) for a Reel, 1080x1920. usage: python3 cover.py <photo.jpg | clip.mp4@seconds> <dir>/<name>_cover.jpg "small tag" "white line" "yellow line" [focus 0-1, left to right]
# reel.py puts it on YouTube, Facebook and Instagram; TikTok only takes a frame of the video, so there it is the last 0.2 s. Best: a real photo of the person or a strong clip WITHOUT text; 2-4 words a line.
# Everything sits inside y 420-1500, the square that Instagram and TikTok grids never cut.
import sys,subprocess,io
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance
src,out,tag,l1,l2=sys.argv[1:6]; fx=float(sys.argv[6]) if len(sys.argv)>6 else .5; W,H=1080,1920
if '.mp4@' in src:
    f,t=src.rsplit('@',1); src=io.BytesIO(subprocess.run(['ffmpeg','-v','error','-ss',t,'-i',f,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout)
F=lambda s:ImageFont.truetype(__file__.rsplit('/',1)[0]+'/fonts/Mukta-ExtraBold.ttf' if '/' in __file__ else 'fonts/Mukta-ExtraBold.ttf',s,layout_engine=ImageFont.Layout.RAQM)
im=ImageOps.fit(Image.open(src).convert('RGB'),(W,H),centering=(fx,.4)); im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.08)
g=Image.new('L',(1,H)); [g.putpixel((0,y),int(min(1,max(0,(y-780)/420))*215)) for y in range(H)]; im.paste((8,8,12),(0,0,W,H),g.resize((W,H)))
d=ImageDraw.Draw(im)
def rows(t):   # the split into 1 or 2 rows that allows the biggest letters
    w=t.split(); best=(0,[t])
    for r in [[t]]+[[' '.join(w[:i]),' '.join(w[i:])] for i in range(1,len(w))]:
        s=min(190 if len(r)==1 else 170,int(100*(W-110)/max(d.textlength(x,font=F(100)) for x in r))); best=max(best,(s*(1 if len(r)==1 else .93),r),key=lambda b:b[0])
    s=best[0]; return [(x,int(s)) for x in best[1]]
L=[(x,s,'white') for x,s in rows(l1)]+[(x,s,(255,212,0)) for x,s in rows(l2)]; hs=[int(s*1.12) for _,s,_ in L]; y=1480-sum(hs)
w=d.textlength(tag,font=F(56)); d.rounded_rectangle((W/2-w/2-34,y-112,W/2+w/2+34,y-18),18,fill=(230,32,42)); d.text((W/2,y-46),tag,font=F(56),fill='white',anchor='ms')
for (x,s,c),h in zip(L,hs): y+=h; d.text((W/2,y-h*.22),x,font=F(s),fill=c,anchor='ms',stroke_width=8,stroke_fill='black')
im.save(out,quality=92)

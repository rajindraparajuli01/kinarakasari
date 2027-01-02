# 1280x720: Earth above, bigfin squid in the dark below, huge words
import subprocess as s
from PIL import Image,ImageDraw,ImageFont,ImageFilter
s.run('ffmpeg -v error -y -ss 0.2 -i clips/fall_1.mp4 -frames:v 1 t1.png; ffmpeg -v error -y -ss 48.0 -i sea/bigfin.mp4 -frames:v 1 t2.png',shell=True,check=True)
W,H=1280,720; a=Image.open('t1.png').convert('RGB'); b=Image.eval(Image.open('t2.png').convert('RGB'),lambda v:min(255,int(v*1.25))); im=Image.new('RGB',(W,H))
b=b.resize((W,W*b.height//b.width)); im.paste(b.crop((0,0,W,H)),(0,0)); im.paste(b.crop((150,0,W,H)).resize((1130*5//4,900)),(380,-60)); e=a.resize((W,W*a.height//a.width))
m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(0,0),(700,0),(500,H),(0,H)],fill=255); m=m.filter(ImageFilter.GaussianBlur(3)); im.paste(e.crop((330,0,330+W,H)) if e.width>=330+W else Image.eval(e,lambda v:v).crop((0,0,W,H)),(0,0),m)
d=ImageDraw.Draw(im); d.line([(702,-5),(500,H+5)],fill='#FFD23C',width=10)
f=ImageFont.truetype('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',150)
def t(x,y,w,c,f=f): d.text((x,y),w,font=f,fill=c,stroke_width=12,stroke_fill='black')
t(40,470,'SPACE','#FFFFFF'); g=ImageFont.truetype(f.path,120); t(780,410,'7 MILES','#FFD23C',g); t(850,540,'DOWN','#FFD23C',g); im.save('journey_thumb.jpg',quality=93)

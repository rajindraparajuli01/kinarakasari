# 1280x720: Venus ground, three planets in its sky with the survival time under each
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H=1280,720; F='/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf'
im=ImageEnhance.Contrast(Image.open('out/planets_4/0030.jpg').convert('RGB').resize((W,H))).enhance(1.15)
im=Image.blend(im,Image.new('RGB',(W,H),'#1a0800'),.25)
d=0
for shot,cx,t,c in((3,225,'1 SEC','#FF3B30'),(5,640,'2 MIN','#FFD23C'),(6,1055,'???','#FFFFFF')):
    a=Image.open(f'out/planets_{shot}/0030.jpg').convert('RGB'); g=a.convert('L').point(lambda v:255 if v>40 else 0).filter(ImageFilter.MedianFilter(9)); b=g.getbbox()
    r=max(b[2]-b[0],b[3]-b[1]); a=a.crop((b[0],b[1],b[0]+r,b[1]+r)).resize((390,390),3); a=ImageEnhance.Brightness(a).enhance(1.25)
    m=Image.new('L',(1560,1560),0); ImageDraw.Draw(m).ellipse((16,16,1544,1544),fill=255); m=m.resize((390,390),3)
    gl=Image.new('L',(W,H),0); ImageDraw.Draw(gl).ellipse((cx-215,25,cx+215,455),fill=130); im.paste('#fff2d0',(0,0),gl.filter(ImageFilter.GaussianBlur(18)))
    im.paste(a,(cx-195,45),m); ImageDraw.Draw(im).text((cx,565),t,font=ImageFont.truetype(F,138),fill=c,stroke_width=13,stroke_fill='black',anchor='mm')
im.save('survive_thumb.jpg',quality=93)

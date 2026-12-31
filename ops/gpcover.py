# Gravity Plays cover from a clean frame: python3 gpcover.py <frame.jpg> <out.jpg> <y of line 1, 0-1920> "white" "yellow"
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
f,o,y,*T=sys.argv[1:]; im=ImageEnhance.Brightness(Image.open(f).convert('RGB').resize((1080,1920),3)).enhance(1.12); d=ImageDraw.Draw(im)
for k,(t,c) in enumerate(zip(T,('#fff','#ffd23c'))):
    s=170
    while (ft:=ImageFont.truetype('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',s)).getlength(t)>960: s-=4
    d.text((540,int(y)+k*175),t,font=ft,fill=c,anchor='mm',stroke_width=12,stroke_fill='#0c0a1c')
im.save(o,quality=92)

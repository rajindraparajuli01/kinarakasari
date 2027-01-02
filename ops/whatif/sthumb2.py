# 1280x720: last warm house on the frozen Earth
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
import subprocess
W,H=1280,720; F='/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf'
def fr(c,t): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'clips/{c}.mp4','-frames:v','1','fr/t.png'],check=True); return Image.open('fr/t.png').convert('RGB').resize((W,H))

im=ImageEnhance.Contrast(ImageEnhance.Brightness(fr('sunw_4',3)).enhance(1.7)).enhance(1.15)
d=ImageDraw.Draw(im)
for t,y,s,c in(('DAY 365',95,140,'white'),('NO SUN',235,190,'#FFD23C')): d.text((640,y),t,font=ImageFont.truetype(F,s),fill=c,stroke_width=14,stroke_fill='black',anchor='mm')
d.rounded_rectangle((800,560,1240,690),18,fill='#D5121E'); d.text((1020,628),'-100 °F',font=ImageFont.truetype(F,112),fill='white',anchor='mm')
im.save('sunlong_thumb.jpg',quality=93)

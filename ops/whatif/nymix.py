# sound + glow + words for ny.py. python3 nymix.py [en] -> ny.mp4 (Nepali wish, cloned voice, exit) / ny_en.mp4 (no voice, English words, for Gravity Plays)
import sys,json,re,subprocess,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
V=sys.path.insert(0,'/home/user/kinarakasari/ops/video'); from music import hz,lp,pad,pluck,kick
EN=sys.argv[1:]==['en']; SR=44100; DUR=16.0; N=int(DUR*SR); rng=np.random.default_rng(4); mus,fx,vo=[np.zeros(N) for _ in range(3)]; O='/home/user/kinarakasari/ops'
def add(y,at,x,g=1): i=int(at*SR); x=x[:max(0,N-i)]; y[i:i+len(x)]+=x*g
q=60/120
for b in range(7):   # bright bells from the moment the 7 lands
    c=[[60,64,67,72],[67,71,74,79],[57,60,64,69],[65,69,72,77],[60,64,67,72],[65,69,72,77],[60,64,67,72]][b]; at=2.9+b*4*q; add(mus,at,pad(c,4*q,1300,.34)); add(mus,at,pluck(c[0]-12,1.6,.30,2.5,(1,.4,.1)))
    for e,n in enumerate((0,2,1,3,2,3,1,2)): add(mus,at+e*q/2,pluck(c[n]+12,1.2,.20,3.2,(1,.3,.35,.15)))
    for e in range(4): add(mus,at+e*q,kick(.35))
for k,m in enumerate((55,59,62,65)): add(mus,.15+k*.35,pluck(m+12,1.0,.16,3))
t=np.arange(SR)/SR; noise=rng.standard_normal(SR*3)
add(fx,2.3,lp(noise[:SR],1500)*np.exp(-t*5)*np.minimum(1,t/.02),.75); add(fx,2.9,kick(1.0),1.1); add(fx,2.9,pluck(84,2,.5,2,(1,.5,.5,.3)))   # splash, landing
for t0,x,z in [(float(a),float(b),float(c)) for a,b,c in re.findall(r'\((\d+\.\d),(-?\d+),\d+,(\d+),\d+,\d\)',open('ny.py').read())]:
    w=np.arange(int(.8*SR))/SR; add(fx,max(0,t0-.8),np.sin(2*np.pi*(700*w+600*w*w))*np.minimum(1,w/.3)*np.clip((.8-w)/.1,0,1),.018)
    p=np.arange(2*SR)/SR; n_=rng.standard_normal(2*SR); add(fx,t0+.05,lp(n_,420)*np.exp(-p*4.5)*np.minimum(1,p/.004),1.0); add(fx,t0+.55,np.diff(n_,prepend=0)*(rng.random(2*SR)>.994)*np.exp(-p*2.4),.11)
VO=[(.1,0),(3.45,1),(11.1,2)]
if not EN:
    L=json.load(open('ny_say.json'))
    for at,i in VO: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',L[i][1],'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<i2')/32768; add(vo,at,x/np.abs(x).max()*.9)
e=np.convolve(np.abs(vo),np.ones(8820)/8820,'same'); duck=1-.62*np.clip(e*14,0,1); y=vo+(mus/np.abs(mus).max()*.62+fx*.55)*duck; fade=np.clip((DUR-np.arange(N)/SR)/.7,0,1); y=np.tanh(y*1.1)*fade*.9
subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','44100','-ac','2','ny.wav'],input=(y*32767).astype('<i2').tobytes(),check=True)
F=lambda n,s:ImageFont.truetype(f'{O}/fonts/{n}.ttf',s)
def words(f,rows):
    im=Image.new('RGBA',(1080,1920)); sh=Image.new('RGBA',im.size); d,e=ImageDraw.Draw(im),ImageDraw.Draw(sh)
    for y_,s,font,sz,c in rows: [k.text((540,y_+90),s,font=F(font,sz),fill=col,anchor='mm',stroke_width=w,stroke_fill=col) for k,col,w in ((e,(10,5,30,230),10),(d,c,0))]
    sh=sh.filter(ImageFilter.GaussianBlur(9)); sh.alpha_composite(im); sh.save(f)
G,W_=(255,206,60),(255,255,255); H_,B_=('Poppins-ExtraBold',)*2 if EN else ('Mukta-ExtraBold',)*2
words('ny_a.png',[(250,'GOODBYE 2026' if EN else 'बिदा २०२६!',H_,104 if EN else 130,W_)])
words('ny_b.png',[(235,'HAPPY' if EN else 'नयाँ वर्ष २०२७ को',H_,150 if EN else 112,W_),(385,'NEW YEAR' if EN else 'हार्दिक शुभकामना!',B_,150 if EN else 124,G)])
words('ny_c.png',[(235,'ONE WISH' if EN else 'यो वर्षको सबैभन्दा',H_,140 if EN else 104,W_),(375,'FOR 2027?' if EN else 'ठूलो सपना के हो?',B_,140 if EN else 124,G)])
out='ny_en.mp4' if EN else 'ny_0.mp4'
fl="[0]scale=1080:1920:flags=lanczos,unsharp=5:5:.3,format=gbrp,split[a][g];[g]curves=all='0/0 0.55/0 1/1',gblur=sigma=14[h];[a][h]blend=all_mode=screen:all_opacity=.8[v0]"
for i,(a,b) in enumerate(((.15,1.9),(3.3,10.9),(11.0,16))): fl+=f";[{i+2}]format=rgba,fade=in:st={a}:d=0.25:alpha=1,fade=out:st={b-.25}:d=0.25:alpha=1[t{i}];[v{i}][t{i}]overlay=0:'if(lt(t,{a+.35}),30*(1-(t-{a})/.35),0)':enable='between(t,{a},{b})'[v{i+1}]"
subprocess.run(['ffmpeg','-v','error','-y','-framerate','25','-i','out/ny/%04d.jpg','-i','ny.wav',*sum((['-loop','1','-t','16','-framerate','25','-i',f'ny_{k}.png'] for k in 'abc'),[]),'-filter_complex',fl,'-map','[v3]','-map','1:a','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','16','-movflags','+faststart',out],check=True)
if not EN:
    from bumper import bumper; bumper('kina','outro',1080,1920,'ny_x.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i','ny_0.mp4','-i','ny_x.mp4','-filter_complex','[0:v]fps=25,setsar=1[a];[1:v]fps=25,setsar=1,format=yuv420p[b];[0:a]aresample=44100[c];[1:a]aresample=44100[d];[a][c][b][d]concat=n=2:v=1:a=1[v][w]','-map','[v]','-map','[w]','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','ny.mp4'],check=True)

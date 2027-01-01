# flag pictures for flag.py (system python, PIL)
import math; from PIL import Image,ImageDraw
from flaggeo import *
SS=3; PX=300; X0,Y0,X1,Y1=-.25,-.25,3.75,4.75; wpx,hpx=int((X1-X0)*PX),int((Y1-Y0)*PX)
z=lambda p:((p[0]-X0)*PX*SS,(Y1-p[1])*PX*SS)
CR,BL,WH,GN=(214,10,44),(0,40,140),(255,255,255),(20,110,50)
def circ(d,c,r,f): a,b=z((c[0]-r,c[1]+r)),z((c[0]+r,c[1]-r)); d.ellipse([*a,*b],fill=f)
def star(c,ro,ri,n,a0,a1): return [z((c[0]+math.sin(a)*q,c[1]+math.cos(a)*q)) for k in range(2*n+1) for a,q in [(a0+(a1-a0)*k/(2*n),ri if k%2==0 else ro)]]
def moon(d,bg):
    # crescent: lower half of the circle round M, minus the circle round L
    h=math.asin(rM/rL); d.polygon([z((M[0]-rM*math.cos(t*math.pi/60),M[1]-rM*math.sin(t*math.pi/60))) for t in range(61)]+[z((L[0]+rL*math.sin(h-2*h*t/60),L[1]-rL*math.cos(h-2*h*t/60))) for t in range(61)],fill=WH); circ(d,T,rT2,WH); d.polygon(star(T,rT,rT2,8,-math.pi/2,math.pi/2)+[z(T)],fill=WH)
def sun(d): d.polygon(star(W,r2,r1,12,math.pi/12,2*math.pi+math.pi/12),fill=WH); circ(d,W,r1,WH)
def face(d,c,r,shut=0,ink=(120,6,26)):
    for q in (-1,1):
        x=c[0]+q*r*.40; y=c[1]+r*.18; a,b=z((x-r*.20,y+r*.13)),z((x+r*.20,y-r*.13))
        if shut: d.arc([*a,*b],0,180,fill=ink,width=int(r*.06*PX*SS))
        else: d.ellipse([*a,*b],outline=ink,width=int(r*.05*PX*SS),fill=(255,255,255)); circ(d,(x,y),r*.085,ink)
        a,b=z((x-r*.26,y+r*.42)),z((x+r*.26,y+r*.10)); d.arc([*a,*b],200,340,fill=ink,width=int(r*.06*PX*SS))
    d.line([z((c[0],c[1]+r*.12)),z((c[0]-r*.10,c[1]-r*.20)),z((c[0]+r*.06,c[1]-r*.20))],fill=ink,width=int(r*.055*PX*SS),joint='curve')
    a,b=z((c[0]-r*.34,c[1]-r*.18)),z((c[0]+r*.34,c[1]-r*.64)); d.arc([*a,*b],20,160,fill=ink,width=int(r*.07*PX*SS))
def flag(name,edge=BL,f=None,w=TN,poly=RED,m=1,s=1,emb=1):
    im=Image.new('RGBA',(wpx*SS,hpx*SS),edge+(0,)); d=ImageDraw.Draw(im); d.polygon([z(p) for p in off(poly,w)],fill=edge); d.polygon([z(p) for p in poly],fill=CR)
    if m: moon(d,CR)
    if s: sun(d)
    if f is not None: face(d,(T[0],T[1]+.01),rT2*.95,f); face(d,W,r1,f)
    im.resize((wpx,hpx),Image.LANCZOS).save(f'ftex/{name}.png')
def rect(name,fn,w=900,h=600): im=Image.new('RGBA',(w,h),(255,255,255,255)); fn(ImageDraw.Draw(im),w,h); im.save(f'ftex/{name}.png')
def tri(a,b,c_,hor=0): return lambda d,w,h:[d.rectangle([0,i*h/3,w,(i+1)*h/3] if hor else [i*w/3,0,(i+1)*w/3,h],fill=x) for i,x in enumerate((a,b,c_))]
def disc(bg,fg,cx=.5): return lambda d,w,h:(d.rectangle([0,0,w,h],fill=bg),d.ellipse([w*cx-h*.3,h*.2,w*cx+h*.3,h*.8],fill=fg))
def cro(bg,fg): return lambda d,w,h:(d.rectangle([0,0,w,h],fill=bg),d.rectangle([w*.3,0,w*.42,h],fill=fg),d.rectangle([0,h*.41,w,h*.59],fill=fg))
if __name__=='__main__':
    flag('np'); flag('old',f=0); flag('old2',f=1); flag('green',GN,0); flag('fat',w=TN*2.3)
    flag('pm',poly=[F,G,C],s=0); flag('ps',poly=[A,B,D],m=0); flag('plain',poly=[A,B,D],m=0,s=0)
    rect('fr',tri((0,35,149),(255,255,255),(237,41,57))); rect('it',tri((0,146,70),(255,255,255),(206,43,55))); rect('de',tri((20,20,20),(221,0,0),(255,206,0),1)); rect('jp',disc((255,255,255),(188,0,45))); rect('bd',disc((0,106,78),(244,42,65),.45)); rect('se',cro((0,106,167),(254,204,2))); rect('fi',cro((255,255,255),(0,53,128))); rect('nl',tri((174,28,40),(255,255,255),(33,70,139),1)); rect('ie',tri((22,155,98),(255,255,255),(255,136,62))); rect('dk',cro((198,12,48),(255,255,255))); rect('ng',tri((0,135,81),(255,255,255),(0,135,81))); rect('at',tri((237,41,57),(255,255,255),(237,41,57),1)); rect('sea1',lambda d,w,h:(d.rectangle([0,0,w,h],fill=(240,235,220)),d.polygon([(0,0),(w*.45,h/2),(0,h)],fill=(190,40,40)))); rect('sea2',lambda d,w,h:[d.rectangle([0,i*h/5,w,(i+1)*h/5],fill=((35,60,130) if i%2==0 else (240,235,220))) for i in range(5)])
    im=Image.new('RGBA',(1800,800),(70,70,80,255))
    for i,n in enumerate(('np','old','green','fat','pm','ps')): q=Image.open(f'ftex/{n}.png').resize((290,362)); im.paste(q,(5+i*298,10),q)
    for i,n in enumerate(('fr','it','de','jp','bd','se','fi','nl')): im.paste(Image.open(f'ftex/{n}.png').resize((210,140)),(5+i*222,430))
    im.save('ftex/_sheet.png')

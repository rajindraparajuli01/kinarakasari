# Flag of Nepal built from the steps in Schedule 1 of the constitution, then shown as waving cloth
import numpy as np,cv2,sys
s2=2**.5; y=lambda v:v; C=4/3; F=1/s2; J=(C+F)/2; M=J+(F-J)*.25; r=(.25+M-1)/s2; N=M-r; L=J; LN=L-N; MQ=(LN**2-(L-M)**2)**.5; a=(2*LN**2-r**2)/(2*LN); T=L-a; TS=(LN**2-a**2)**.5; TM=M-T; TN=T-N; W=F/2
S=2200; m=.2; P=lambda p:np.array([[int(round((x+m)*S)),int(round((C+m-yy)*S))] for x,yy in p]); H,WW=int((C+2*m)*S),int((1+2*m)*S)
im=np.zeros((H,WW,4),'u1'); red,blue=(60,20,220,255),(147,56,0,255); E=(1-F,F); O=[(0,0),(1,0),E,(1,F),(0,C)]
# blue border: the outline grown by TN with sharp corners
def grow(poly,d):
    out=[]; n=len(poly)
    for i in range(n):
        p0,p1,p2=(np.array(poly[k%n],float) for k in (i-1,i,i+1)); u,v=(p1-p0)/np.linalg.norm(p1-p0),(p2-p1)/np.linalg.norm(p2-p1); n1,n2=np.array([u[1],-u[0]]),np.array([v[1],-v[0]]); out.append(p1+np.linalg.solve(np.array([n1,n2]),[d,d]))
    return out
cv2.fillPoly(im,[P(grow(O,TN))],blue); cv2.fillPoly(im,[P(O)],red); w=(255,255,255,255)
def star(cx,cy,ro,ri,n,a0,a1):
    st=(a1-a0)/n
    return P([(cx+q*np.cos(a0+st*k/2),cy+q*np.sin(a0+st*k/2)) for k in range(2*n+1) for q in [ri if k%2==0 else ro]])
cv2.fillPoly(im,[star(.25,W,LN,r,12,np.pi/12,np.pi/12+2*np.pi)],w); cv2.circle(im,tuple(int(v) for v in P([(.25,W)])[0]),int(r*S),w,-1)
cv2.fillPoly(im,[star(.25,T,TS,TM,8,0,np.pi)],w); yy,xx=np.mgrid[0:H,0:WW].astype('f4'); X=xx/S-m; Y=C+m-yy/S
im[((X-.25)**2+(Y-T)**2<TM**2)&(Y>=T-TM)&((X-.25)**2+(Y-L)**2<=LN**2)]=w; im[((X-.25)**2+(Y-M)**2<=MQ**2)&(Y<=M)&((X-.25)**2+(Y-L)**2>=LN**2)]=w
im=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
# scene
w0,h0=2160,2700; gy,gx=np.mgrid[0:h0,0:w0].astype('f4'); u=gy/h0; bg=np.array([150,92,36])*(1-u)[...,None]+np.array([214,196,160])*u[...,None]; rng=np.random.default_rng(4); cl=sum(cv2.resize(rng.random((k,k)).astype('f4'),(w0,h0),interpolation=cv2.INTER_CUBIC)/k**.6 for k in (3,6,12,25,50)); cl=np.clip((cl-cl.mean())/cl.std()*.35+.15,0,1)[...,None]; bg=bg*(1-cl*.75)+245*cl*.75
x0,y0=657,60; k=1.0*im.shape[1]/1002; X=(gx-x0)*k; t=np.clip((gx-800)/830,0,1.3); ph=t*7.2-gy/2700*3; dy=(36*np.sin(ph)*np.clip(t*2.2,0,1)); Y=(gy-y0-dy)*k
f=cv2.remap(im,X.astype('f4'),Y.astype('f4'),cv2.INTER_LINEAR,borderValue=0).astype('f4'); al=f[...,3:]/255; sh=1+.30*np.cos(ph)*np.clip(t*2.2,0,1); weave=1+.012*np.sin(gx*1.6)*np.sin(gy*1.6); out=bg*(1-al)+np.clip(f[...,:3]*(sh*weave)[...,None]+18*np.clip(np.cos(ph)-.6,0,1)[...,None],0,255)*al
px=794; g=np.clip(1-np.abs((gx-px)/16),0,1); pole=(gx>px-16)&(gx<px+16)&(gy>110); out[pole]=(np.array([205,212,216])*(.35+.75*g)[...,None])[pole]; cv2.circle(out,(px,100),30,(70,190,235),-1,cv2.LINE_AA)
cv2.imwrite(sys.argv[1],np.clip(out,0,255).astype('u1'),[1,94])

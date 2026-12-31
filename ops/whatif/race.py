# Four balls, four roads between the same two points. Frictionless: speed = sqrt(2 g drop). The cycloid is the fastest although it is not the shortest.
import math,gp
W,H=5.0,4.0; FPS=25; Y=[0,.95,1.9,2.85]; NM=['RED','BLUE','GREEN','YELLOW']; C=[(1,.07,.05),(.06,.3,1),(.06,.8,.22),(1,.62,.02)]
def road(k,n=1500):
    if k==0: return [(W*i/n,-H*i/n) for i in range(n+1)]
    if k==1: return [(W*(1-math.cos(a)**.42),-H*math.sin(a)**.42) for a in (i/n*math.pi/2 for i in range(n+1))]   # drops straight down, then almost flat
    if k==2: return [(W*i/n,-H*(1-(1-i/n)**1.45)) for i in range(n+1)]
    lo,hi=.1,2*math.pi-.01   # cycloid through the end point
    for _ in range(80): q=(lo+hi)/2; lo,hi=(q,hi) if (q-math.sin(q))/(1-math.cos(q))<W/H else (lo,q)
    r=H/(1-math.cos(q)); return [(r*(a-math.sin(a)),-r*(1-math.cos(a))) for a in (i/n*q for i in range(n+1))]
P=[road(k) for k in range(4)]
def times(p,g):
    t=[0]
    for (x0,z0),(x1,z1) in zip(p,p[1:]): v0,v1=math.sqrt(max(0,-2*g*z0)),math.sqrt(max(0,-2*g*z1)); t.append(t[-1]+2*math.hypot(x1-x0,z1-z0)/(v0+v1))
    return t
G=1.0; TT=[times(p,G) for p in P]; f=TT[3][-1]/2.9; TT=[[x/f for x in t] for t in TT]; E=[t[-1] for t in TT]; WIN=min(range(4),key=lambda k:E[k]); assert WIN==3,E
S1=3.2; R1=S1+max(E)+1.7; SL=.5; S2=R1+.7; R2=S2+max(E)/SL; DUR=round(R2+1.6,2)
def pos(k,t):
    t=max(0,min(t,E[k])); T=TT[k]; lo,hi=0,len(T)-1
    while hi-lo>1: m=(lo+hi)//2; lo,hi=(m,hi) if T[m]<=t else (lo,m)
    u=(t-T[lo])/max(1e-9,T[hi]-T[lo]); a,b=P[k][lo],P[k][hi]; return a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u
clock=lambda t: t-S1 if t<R1 else (t-S2)*SL
NT=[60,64,67,76]
def sound(note,add):
    import numpy as np
    for j in range(3): note(S1-1.8+j*.6,69,.22)
    note(S1,81,.3)
    for k in range(4):
        for a in (S1+E[k],S2+E[k]/SL): note(a,NT[k],.34 if k!=WIN else .5); k==WIN and [note(a+.09*j,m,.3) for j,m in enumerate((79,84,88))]
    sr=gp.SR; rng=np.random.default_rng(1)
    for a,sp in ((S1,1),(S2,SL)):
        n=int(max(E)/sp*sr); t=np.arange(n)/sr; w=np.cumsum(rng.standard_normal(n)); w-=np.convolve(w,np.ones(160)/160,'same'); w/=np.abs(w).max(); add(a,w*np.sqrt(np.clip(t*sp/max(E),0,1))*np.clip((n/sr-t)/.2,0,1)*(1+.4*np.sin(t*60*sp)),.10)
def build(g):
    dark=g.mat((.05,.055,.09),.3); steel=g.mat((.75,.78,.85),.25,1); R=.24; o=[]; Z=5.0; g.box((200,200,.2),dark,(0,0,-.1)); gold=g.mat((1,.6,.18),.2,1,.05)
    for k in range(4):
        y=Y[k]; q=[(x-W/2,y,z+Z) for x,z in P[k][::12]+[P[k][-1]]]
        for s in (-.13,.13): g.tube([(a,b+s,c-R*.86) for a,b,c in q]+[(W/2+.7,y+s,Z-H-R*.86)],.045,g.mat(C[k],.3,.1,.35))
        for i in range(0,len(q),14): a,b,c=q[i]; g.cyl(.03,max(.05,c-R),steel,(a,b,(c-R)/2))
        fl=g.box((.10,.62,.95),g.mat(C[k],.3,0,.05),(W/2+.98,y,Z-H+.05)); o.append((g.ball(R,g.mat(C[k],.12,.25,.35)),fl,y))
    g.box((.5,4.1,.14),gold,(-W/2-.32,1.42,Z-.32)); g.light(800,5,(1,.93,.85),(-4,-7,9),(0,1,2)); g.light(600,6,(.5,.6,1),(6,-4,6),(0,1,2)); g.light(500,5,(.8,.5,1),(0,9,8),(0,1,2),False)
    def mv(t):
        c=clock(t)
        for k,(b,fl,y) in enumerate(o):
            x,z=pos(k,c); b.location=(x-W/2,y,z+Z); d=c-E[k]; g.glow(fl,.05 if d<0 else (.9 if k!=WIN else 2.2)+6*math.exp(-d*5)); fl.location.x=W/2+.98+(.06*math.exp(-d*9)*math.cos(d*40) if d>=0 else 0)
        if t<R1: u=g.sm(t/R1); g.look((-3.4+3.0*u,-13.2,8.2),(.25,1.3,2.75),36)
        else: u=g.sm((t-R1)/(DUR-R1)); g.look((6.6-2.6*u,-10.8,5.6+1.4*u),(.25,1.3,2.75),35)
    return mv
gp.run('race',DUR,FPS,sound,build); gp.text('race',[(0,S1,230,120,'#fff','Which ball wins?'),(0,S1,362,84,'#ffd23c','Same start. Same finish.'),(S1+E[3]+.25,R1,290,140,'#ffd23c','YELLOW!'),(R1+.2,DUR,230,86,'#fff','Not the shortest road,'),(R1+.2,DUR,340,96,'#ffd23c','but the fastest!')]); print([round(x,2) for x in E],DUR)

# One ball drops, every hit cuts it in two (volume stays the same): 64 balls land on an 8x8 floor of chimes, then everything runs backwards into one ball.
import math,gp
FPS=25; L=6; H=1.5; T0=.7; D=1.0; TE=T0+L*D; HOLD=2.3; SP=1.9; DUR=round(TE+1.0+HOLD+(TE+1.0)/SP+.5,2); Q=.66; R=lambda k:.46*2**(-k/3)
Z=lambda k:(L-k)*H+.14
def node(k,i):   # place of ball i at level k: the cuts go left-right and front-back in turn
    x=y=0; sx=sy=8*Q
    for j in range(k):
        b=(i>>(k-1-j))&1
        if j%2==0: sx/=2; x+=(b-.5)*sx
        else: sy/=2; y+=(b-.5)*sy
    return x,y
late=[.12*math.hypot(*node(L,i))*1.0 for i in range(64)]
at=lambda k,i:T0+k*D+(late[i] if k==L else 0)
s_=lambda t: t if t<TE+1.0+HOLD*.6 else min(TE+1.0+HOLD*.6,max(0,(TE+1.0)-(t-TE-1.0-HOLD)*SP)) if t>=TE+1.0+HOLD else TE+1.0
def s_(t):
    a=TE+1.0; return t if t<a else (a if t<a+HOLD else max(0,a-(t-a-HOLD)*SP))
CH=[[48,60],[52,64,67],[55,67,72],[57,69,72,76],[53,65,69,77],[55,67,71,79]]; SCL=[60,62,64,67,69,72,74,76,79,81,84,86,88]
def sound(note,add):
    a=TE+1.0
    for k in range(L): [note(at(k,0)+j*.012,m,.22+.03*k,(j%3-1)*.3) for j,m in enumerate(CH[k])]; t=a+HOLD+(a-at(k,0))/SP; [note(t+j*.01,m,.2,(j%3-1)*.3) for j,m in enumerate(CH[k])]
    for i in range(64): x,y=node(L,i); m=SCL[int((x+y+8*Q)/(16*Q)*len(SCL))]; note(at(L,i),m,.10,x/3); note(a+HOLD+(a-at(L,i))/SP,m,.07,x/3)
    [note(TE+.95+.1*j,m,.24) for j,m in enumerate((48,55,60,64,67,72,76,84))]; note(DUR-.48,60,.3); note(DUR-.48,72,.3)
def build(g):
    g.box((200,200,.2),g.mat((.012,.03,.05),.14),(0,0,-.35)); gold=g.mat((1,.6,.18),.2,1,.1); tiles=[]; balls=[g.ball(1,g.mat((1,.5,.05),.14,.5,.5)) for _ in range(64)]
    for i in range(64): x,y=node(L,i); c=g.hue((x+y+8*Q)/(16*Q)*.85,.85); tiles.append(g.box((Q*.9,Q*.9,.16),g.mat(c,.25,0,.05),(x,y,-.08),.04))
    pegs=[(k,i,g.cyl(.10+R(k)*.9,.05,g.mat((.35,.9,1),.15,.2,.1),(*node(k,i),Z(k)-.03))) for k in range(L) for i in range(2**k)]
    for s in (-1,1):
        for q in (-1,1): g.cyl(.05,11.5,gold,(s*(4*Q+.15),q*(4*Q+.15),5.6))
    g.light(1100,6,(1,.95,.88),(-7,-9,13),(0,0,4)); g.light(900,7,(.35,.8,1),(8,-3,6),(0,0,4)); g.light(700,5,(.3,1,.8),(0,10,9),(0,0,4),False)
    def mv(t):
        s=s_(t); k=max(-1,min(L,math.floor((s-T0)/D)))
        for i,b in enumerate(balls):
            K=k
            if K==L and s<at(L,i): K=L-1
            n=max(0,K); 
            if i>=2**min(L,n+(1 if 0<=K<L else 0)): b.location=(0,0,-9); b.scale=(.01,)*3; continue
            if K<0: d=T0-s; p=(0,0,Z(0)+R(0)+.5*9*d*d); r=R(0)
            elif K>=L: x,y=node(L,i); d=s-at(L,i); r=R(L); p=(x,y,r+.35*abs(math.sin(min(d,.9)/.3*math.pi))*math.exp(-d*3.5) if d<.9 else r)
            else:
                x0,y0=node(K,i>>1); x1,y1=node(K+1,i); u=(s-at(K,0))/(at(K+1,i)-at(K,0)); r=R(K)+(R(K+1)-R(K))*min(1,u*6); z0,z1=Z(K)+R(K),(Z(K+1)+R(K+1) if K+1<L else R(L)); h=.55; p=(x0+(x1-x0)*u,y0+(y1-y0)*u,z0+(z1-z0)*u+4*(h+.25)*u*(1-u))
            b.location=p; b.scale=(r,)*3; g.glow(b,.45+.5*max(0,1-abs(s-(T0+K*D))*4))
        for i,o in enumerate(tiles): d=s-at(L,i); g.glow(o,.06 if d<0 else .55+5*math.exp(-d*5)+(1.3*math.exp(-((t-TE-1.0)%.8)*3) if TE+1<t<TE+1+HOLD else 0))
        for q,i,o in pegs: g.glow(o,.12+7*math.exp(-abs(s-at(q,0))*6))
        a=-.55+1.15*g.sm(t/DUR); u=g.sm((s-T0)/(TE-T0)); f=17.5-5.2*u; g.look((math.sin(a)*f,-math.cos(a)*f,10.5+1.5*u),(0,0,6.3-4.7*u),36)
    return mv
gp.run('split',DUR,FPS,sound,build,((.004,.02,.035),(.02,.12,.16))); gp.text('split',[(0,2.6,230,128,'#fff','1 ball.'),(0,2.6,372,104,'#ffd23c','Every hit makes two.'),(TE+.9,TE+1+HOLD,250,170,'#ffd23c','64!')]); print(DUR)

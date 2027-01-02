# A marble plays "In the Hall of the Mountain King": every key drops away after its note, the tune gets faster, and the last fall lands on the first key again (loop).
import math,gp
FPS=25; B='B3 1 C#4 1 D4 1 E4 1 F#4 1 D4 1 F#4 2 F4 1 C#4 1 F4 2 E4 1 C4 1 E4 2 B3 1 C#4 1 D4 1 E4 1 F#4 1 D4 1 F#4 1 B4 1 A4 1 F#4 1 D4 1 F#4 1 A4 4'.split(); R={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
Q=[(12*(int(n[-1])+1)+R[n[:-1]]+o,int(d)) for o in (0,12) for n,d in zip(B[::2],B[1::2])]; Q[-1]=(Q[-1][0],2); Q+=[(83,2),(71,2),(59,3)]
T=[.55]; X=[]; y=0
for i,(m,d) in enumerate(Q): X.append((1.5*math.sin(i*.33),y,(m-(59 if i<len(Q)-3 and i<25 else 71 if i<len(Q)-3 else 71))*.085-.03*i)); y+=.80+.28*d; e=.300-.165*min(1,i/44); T.append(T[-1]+d*e)
N=len(Q); LAST=T[N-1]; FALL=LAST+.75; DUR=round(FALL+.95,2); r=.27; G=26
def sound(note,add):
    import numpy as np
    for i,(m,d) in enumerate(Q): note(T[i],m,.36,.1); note(T[i],m-12,.14,-.15)
    for i in range(0,N,4): note(T[i],35 if (i//4)%2==0 else 42,.26,-.2)
    [note(LAST+.012*j,m,.25) for j,m in enumerate((35,47,54,62))]
    n=int(.9*gp.SR); x=np.arange(n)/gp.SR; w=np.sin(2*np.pi*(900*x-330*x*x))*np.minimum(1,x/.05)*np.clip((.9-x)/.2,0,1); add(FALL,w,.10)
def build(g):
    ks=[]; gold=g.mat((1,.55,.06),.13,.7,.6); b=g.ball(r,gold); BL=(1,3,6,8,10)
    for i,(m,d) in enumerate(Q):
        bk=m%12 in BL; x,y,z=X[i]; o=g.box((1.5,.66+.2*min(d,2),.24),g.mat((.05,.05,.07) if bk else (.95,.93,.88),.16,0,.02),(x,y,z-r-.12),.05); b0=o.active_material.node_tree.nodes['Principled BSDF']; b0.inputs['Emission Color'].default_value=(*g.hue(.08+(m-59)/24*.8,.9),1); ks.append((o,o.location.copy(),b0))
    L=[(g.light(e,s,c,(0,0,0)),p) for e,s,c,p in ((330,4,(1,.9,.78),(-4,-4,6)),(330,5,(.35,1,.6),(5,1,3)),(260,4,(.5,.55,1),(0,8,4)))]
    for k in range(46): a=k*2.4; h=3+(k*7%11)*.9; g.box((1.2+k%3*.5,1.2,h*2),g.mat((.02,.06,.05),.5),((6+k%5*1.5)*(1 if k%2 else -1),k*1.55-4,-9+h*.3),.1)
    def at(t):
        if t<T[0]: q=T[0]-t; return g.V((X[0][0],X[0][1]-.3*q,X[0][2]+.5*G*.55*q*q))
        for i in range(N-1):
            if t<T[i+1]: d=T[i+1]-T[i]; u=(t-T[i])/d; p,q=X[i],X[i+1]; return g.V((p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,p[2]+(q[2]-p[2])*u+G*d*d/2*u*(1-u)))
        d=t-LAST; p=X[N-1]; h=.55*abs(math.sin(math.pi*d/.375))*math.exp(-d*3) if t<FALL else -.5*13*(t-FALL)**2; return g.V((p[0],p[1],p[2]+h))
    def mv(t):
        p=at(t); b.location=p
        for i,(o,l,m) in enumerate(ks):
            d=t-T[i]; f=d-.16 if i<N-1 else t-FALL+.06; c=m.inputs['Emission Color'].default_value; d>0 and setattr(m.inputs['Base Color'],'default_value',c); m.inputs['Emission Strength'].default_value=.02 if d<0 else .3+1.6*math.exp(-d*6); q=.5*15*f*f if f>0 else .07*math.exp(-d*10)*math.sin(min(d,.2)*16) if d>0 else 0; o.location=(l.x,l.y,l.z-q); w=f*(1.6 if i%2 else -1.9) if f>0 else 0; o.rotation_euler=(w*.9,w,0)
        tt=min(t,LAST); i=max(0,sum(1 for a in T[:N] if a<=tt)-1); u=(tt-T[i])/(T[i+1]-T[i]) if t>T[0] else 0; A=X[i]; C=X[min(N-1,i+1)]; cy=A[1]+(C[1]-A[1])*u if t<LAST else X[-1][1]; W=[X[max(0,min(N-1,i+j))][2] for j in range(-5,7)]; W2=[X[max(0,min(N-1,i+1+j))][2] for j in range(-5,7)]; cz=(sum(W)*(1-u)+sum(W2)*u)/12; a=.5*math.sin(t*.35-.4)
        for o,q in L: o.location=(q[0],cy+q[1],cz+q[2]); o.rotation_euler=(g.V((0,cy+1,cz))-g.V(o.location)).to_track_quat('-Z','Y').to_euler()
        g.look((math.sin(a)*7-1.0,cy-7.6,cz+5.0),(0,cy+1.9,cz-.35),31)
    return mv
gp.run('king',DUR,FPS,sound,build,((.004,.014,.012),(.03,.13,.10))); gp.text('king',[(0,2.8,250,112,'#fff','Every key falls away.'),(0,2.8,380,100,'#ffd23c','Will it reach the end?'),(LAST+.1,FALL,300,140,'#ffd23c','Made it!')]); print(DUR)

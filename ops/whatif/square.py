# A square wheel bumps along a flat road, then meets the road made for it: catenary humps, one per quarter turn, keep its axle exactly level. One note of Beethoven per hump.
import math,gp
FPS=25; a=.9; w=a*math.asinh(1); B=.40; J='E E F G G F E D C C D E E D D - E E F G G F E D C C D E D C C -'.split(); N=len(J); M=dict(C=60,D=62,E=64,F=65,G=67); F0=4; P=.62; T1=F0*P; V=2*w/B; T2=T1+N*B; F1=2; DUR=round(T2+F1*P+.15,2); X1=F0*2*a; X2=X1+N*2*w   # T1..T2 on the humps
def pose(t):
    if t<T1 or t>=T2:
        x0,q=(0,t/P) if t<T1 else (X2,(t-T2)/P); k=min(int(q),(F0 if t<T1 else F1)-0); s=q-k; p=math.pi/2*(.30*s+.70*s*s)
        if t>=T2 and k>=F1: k,p=F1,0
        r=a*math.sqrt(2); c=x0+k*2*a+a; return c+r*math.cos(3*math.pi/4-p),r*math.sin(3*math.pi/4-p),k*math.pi/2+p+(0 if t<T1 else (F0+N)*math.pi/2)
    s=(t-T1)/B; k=int(s+.5); u=(s-k)*2*w; return X1+k*2*w+u,a,F0*math.pi/2+k*math.pi/2+math.atan(math.sinh(u/a))
hit=lambda i:T1+(i+.5)*B
for i in range(N): assert abs(pose(hit(i)-1e-6)[2]-pose(hit(i)+1e-6)[2])<1e-3 and abs(pose(hit(i))[1]-a)<1e-9
assert abs(pose(T1-1e-6)[0]-pose(T1)[0])<1e-3 and abs(pose(T2-1e-6)[0]-pose(T2)[0])<1e-3
def sound(note,add):
    import numpy as np
    rng=np.random.default_rng(2); x=np.arange(int(.35*gp.SR))/gp.SR; th=np.sin(2*np.pi*(62*x+14*np.exp(-x*30)))*np.exp(-x*13)+.25*rng.standard_normal(len(x))*np.exp(-x*60)
    for k in range(1,F0+1): add(k*P,th,.75)
    for k in range(1,F1+1): add(T2+k*P,th,.75)
    for i,n in enumerate(J):
        if n!='-': note(hit(i),M[n]+12,.36,.1); note(hit(i),M[n],.16,-.1)
        if i%2==0: note(hit(i),{0:48,1:43}[(i//4)%4==3 or (i//4)%4==2 and 0]+(0 if i%4==0 else 7),.17,-.3)
def build(g):
    bpy=g.bpy; gold=g.mat((1,.6,.18),.2,1,.05); wood=g.mat((.12,.05,.30),.35,0,.06); wd=1.7; n=24
    U=[-w+2*w*i/n for i in range(n+1)]; top=[(u,a-a*math.cosh(u/a)) for u in U]; Zb=-1.3; v=[(x,y,z) for y in (-wd/2,wd/2) for x,z in top+[(w,Zb),(-w,Zb)]]; m=n+3; fc=[tuple(range(m-1,-1,-1)),tuple(range(m,2*m))]+[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]; me=bpy.data.meshes.new('h'); me.from_pydata(v,[],[f[::-1] for f in fc]); me.materials.append(None); hs=[]
    for i in range(N+1):   # hump i stands under the wheel at T1+i*B; the first and last are half hidden in the flat road
        o=bpy.data.objects.new('h',me); g.S.collection.objects.link(o); o.location=(X1+i*2*w,0,0); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=g.mat(g.hue(i/N*1.6,.85),.28,0,.12); hs.append(o)
    g.box((X1+30,wd+.02,1.3),wood,(X1/2-15,0,-.65),.02); g.box((40,wd+.02,1.3),wood,(X2+20,0,-.65),.02); g.box((300,200,.2),g.mat((.05,.02,.06),.15),(X2/2,0,-1.45))
    W=g.box((2*a,.55,2*a),g.mat((1,.16,.42),.18,.1,.25),(0,0,0),.03); W2=g.box((1.15*a,.57,1.15*a),g.mat((1,.75,.85),.3,0,.25),(0,0,0),.05); ax=g.cyl(.13,1.5,gold,(0,0,0),(math.pi/2,0,0)); arms=[g.box((.12,.10,1.75),gold,(0,0,0),.03) for _ in (0,1)]; tray=g.box((1.7,1.5,.12),gold,(0,0,0),.04); rim=[g.box((.1,1.5,.2),gold,(0,0,0),.03) for _ in (0,1)]; bl=[g.ball(.33,g.mat(c,.12,.2,.45)) for c in ((1,.55,.06),(.1,.75,1),(.4,1,.3))]
    L=[(g.light(e,s,c,(0,0,0),(0,0,1)),p) for e,s,c,p in ((600,5,(1,.93,.85),(-5,-7,8)),(600,6,(1,.5,.75),(6,-5,5)),(500,5,(.6,.5,1),(1,8,7)))]
    def mv(t):
        x,z,r=pose(t); W.location=W2.location=(x,0,z); W.rotation_euler=W2.rotation_euler=(0,r,0); ax.location=(x,0,z); [setattr(o,'location',(x,s*.68,z+.85)) for o,s in zip(arms,(-1,1))]; tray.location=(x,0,z+1.74); [setattr(o,'location',(x+s*.82,0,z+1.86)) for o,s in zip(rim,(-1,1))]
        bad=t<T1 or t>T2; q=((t if t<T1 else t-T2)/P)%1
        for i,b in enumerate(bl): h=(.30+.12*i)*abs(math.sin(math.pi*min(1,q*(1.5+.2*i))))*(1 if (t>P*.5 if t<T1 else q<.95) else 0) if bad else 0; b.location=(x-.5+.5*i,(-.25,.2,-.2)[i],z+2.13+h)
        for i,o in enumerate(hs): d=t-hit(i) if i<N else -1; d2=t-hit(i-1) if i else -1; e=max([0]+[math.exp(-y*5) for y in (d,d2) if y>=0]); o.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.10+(.14 if d>0 else 0)+1.5*e
        cx=x if not bad else (V*0+x); cx=a+ (X1-0)*(t/T1) if t<T1 else (x if t<T2 else X2+(t-T2)/P*2*a); [setattr(o,'location',(cx+p[0],p[1],p[2])) for o,p in L]; u=g.sm((t-T1*.7)/3); v=g.sm((t-T2+4)/4); g.look((cx+1.2+2.6*u-3.2*v,-11.2+1.0*u,3.3+1.5*u-.8*v),(cx+.45,0,1.0),36)
    return mv
gp.run('square',DUR,FPS,sound,build,((.03,.01,.04),(.26,.06,.20))); gp.text('square',[(0,T1+.1,270,120,'#fff','A square wheel?'),(0,T1+.1,400,100,'#ffd23c','Terrible idea...'),(T1+.5,T1+3.4,300,104,'#fff','...on the wrong road.'),(T2+.1,DUR,300,110,'#ffd23c','Oh no. Flat again!')]); print(DUR)

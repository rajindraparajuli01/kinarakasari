# 176 dominoes play Bach's Prelude in C, one note each. From close up it is only a line; from above it is a heart.
import math,gp
FPS=25; B='C4 E4 G4 C5 E5|C4 D4 A4 D5 F5|B3 D4 G4 D5 F5|C4 E4 G4 C5 E5|C4 E4 A4 E5 A5|C4 D4 F#4 A4 D5|B3 D4 G4 D5 G5|B3 C4 E4 G4 C5|A3 C4 E4 G4 C5|D3 A3 D4 F#4 C5|G3 B3 D4 G4 B4'.split('|'); R={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
NT=[12*(int(n[-1])+1)+R[n[:-1]] for b in B for n in [b.split()[i] for i in (0,1,2,3,4,2,3,4)]*2]; N=len(NT); DT=.098; T0=.9; END=T0+N*DT; DUR=round(END+3.3,2); HI=.62; TH=.085
def heart(q): s=math.sin(q); return .30*16*s**3,.30*(13*math.cos(q)-5*math.cos(2*q)-2*math.cos(3*q)-math.cos(4*q))
C=[heart(math.pi+2*math.pi*i/6000) for i in range(6001)]; S=[0]
for p,q in zip(C,C[1:]): S.append(S[-1]+math.dist(p,q))
def pt(s):
    s=max(0,min(S[-1],s)); lo,hi=0,6000
    while hi-lo>1: m=(lo+hi)//2; lo,hi=(m,hi) if S[m]<=s else (lo,m)
    u=(s-S[lo])/max(1e-9,S[hi]-S[lo]); return tuple(C[lo][k]+(C[hi][k]-C[lo][k])*u for k in (0,1))
STEP=(S[-1]-.5)/(N-1); PS=[pt(.25+i*STEP) for i in range(N)]; HD=[]
for i in range(N): p,q=pt(.25+(i-1)*STEP),pt(.25+(i+1.2)*STEP); HD.append(math.atan2(q[1]-p[1],q[0]-p[0]))
def sound(note,add):
    import numpy as np
    rng=np.random.default_rng(4); x=np.arange(int(.05*gp.SR))/gp.SR; ck=rng.standard_normal(len(x))*np.exp(-x*160)
    for i,m in enumerate(NT): t=T0+i*DT+.1; note(t,m+12,.17 if i%8 else .24,math.sin(i/N*6.28)*-.4); add(t,ck,.05)
    for j,m in enumerate((36,48,55,60,64,67,72,76,84)): note(END+.35+.05*j,m+(12 if j>1 else 0),.25,(j%3-1)*.3)
def build(g):
    bpy=g.bpy; g.box((200,200,.2),g.mat((.02,.008,.014),.18),(0,0,-.1)); o0=g.box((TH,.40,HI),g.mat((1,1,1)),(0,0,0),.018); me=o0.data
    for v in me.vertices: v.co.x-=TH/2; v.co.z+=HI/2   # the front lower edge is the hinge
    o0.hide_render=True; ob=[]
    for i,(x,y) in enumerate(PS):
        o=o0.copy(); o.hide_render=False; g.S.collection.objects.link(o); o.location=(x,y,0); o.rotation_mode='XYZ'; o.rotation_euler=(0,0,HD[i]); m=g.mat((.9,.86,.8),.22,0,.03); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m; ob.append((o,m.node_tree.nodes['Principled BSDF']))
    gb=g.ball(.24,g.mat((1,.55,.06),.14,.7,.5)); K=g.light(500,4,(1,.93,.85),(0,0,6),(0,0,0),False); g.light(1500,14,(1,.55,.65),(-10,-12,16),(0,0,0),False); g.light(900,14,(.6,.6,1),(12,8,16),(0,0,0),False)
    REST=math.acos(TH/STEP) if TH<STEP else .9
    def mv(t):
        for i,(o,b) in enumerate(ob):
            d=t-T0-i*DT; f=max(0,min(1,d/.32)); o.rotation_euler=(0,(REST if i<N-1 else math.pi/2)*f**1.6,HD[i]); c=(1,.05+.22*(i/N),.16+.35*(1-i/N)); u=min(1,f*2)
            b.inputs['Base Color'].default_value=(*[.9*(1-u)+c[0]*u,.86*(1-u)+c[1]*u,.8*(1-u)+c[2]*u],1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=.02+(.55+3.2*math.exp(-d*4.5) if d>0 else 0)+(2.2*math.exp(-((t-END-.35)%.85)*3.2) if t>END+.35 else 0)
        h=HD[0]; q=max(0,T0-t); r=.26+2.6*q if t<T0 else .26+min(.05,(t-T0)*.2); gb.location=(PS[0][0]-math.cos(h)*(r+TH),PS[0][1]-math.sin(h)*(r+TH),.24)
        s=max(0,min(1,(t-T0)/(N*DT))); k=.25+s*(N-1)*STEP; p=pt(k); K.location=(p[0]-2,p[1]-3,5)
        u=g.sm((t-T0-4.5)/(END-T0-5.0)); l=pt(k+.9); q=pt(k-2.2); A=g.V((l[0]*(1-u),l[1]*(1-u)-.2*u,.2)); hh=math.atan2(l[1]-q[1],l[0]-q[0]); side=(-1.9*math.sin(hh),1.9*math.cos(hh)); near=g.V((q[0]+side[0],q[1]+side[1],2.1)); far=g.V((0,-2.5,20.5)); g.look(near*(1-u)+far*u,A,30+4*u)
    return mv
gp.run('domino',DUR,FPS,sound,build,((.03,.008,.016),(.14,.03,.07))); gp.text('domino',[(0,3.0,250,112,'#fff','176 dominoes'),(0,3.0,380,100,'#ffd23c','draw something. What?'),(END+.5,DUR,250,110,'#fff','Did you guess it?')]); print(DUR,round(STEP,3),round(S[-1],1))

# Machhapuchhre, 3D story, own models. bpyenv python mach.py <shot> <percent> <samples> [u,u,..]  -> out/mach_<shot>[t]/NNNN.jpg ; WH=1080x1920 for the tall Short
import numpy as np,sys
src=open('/home/user/blend/nyata.py').read().replace('nyata_len','mach_len'); cut=lambda a,b: src[src.index(a):src.index(b)]
exec(cut('import bpy','# ---------- the temple')); r.resolution_x,r.resolution_y=1920,1080
WALL=[BR[0],BR[3],mat((.50,.30,.16)),mat((.58,.42,.27)),mat((.36,.17,.09))]; TOWN=E('town')
exec(cut('def house(','TOWN=E(')); exec(cut('def ridge(','ridge(130')); exec(cut('def person(','def crowd(').replace("(WH or '1080x1920')","(WH or '1920x1080')")); exec(cut('def walk(','def shot('))
FPS=8; TALL=r.resolution_y>r.resolution_x
SN=[mat((.80,.86,.95),.85),mat((.70,.78,.90),.85)]; RK=[mat((.17,.145,.14),.95),mat((.235,.20,.185),.95)]; GRN=[mat((.10,.23,.07),1),mat((.075,.18,.06),1),mat((.16,.26,.08),1)]; ICE=mat((.30,.58,.78),.12); WATER=mat((.035,.13,.19),.06); CLD=mat((.95,.93,.95),1,0,.12); ROUTE=mat((1,.10,.05),.5,0,3); YEL=mat((1,.8,.1),.5,0,2.2); ORG=mat((.85,.28,.05)); BLK=mat((.02,.02,.025),.3); BLK2=mat((.05,.055,.08),.8); ROPE=mat((.85,.25,.1)); PAPER=mat((.86,.80,.66),.9); INK=mat((.09,.07,.06),.9); BLUE=mat((.0,.05,.35)); CRIM=mat((.72,.01,.05)); CANE=mat((.45,.28,.10)); FROST=mat((.93,.95,1),1,0,.15); TENT=[mat((.75,.45,.06)),mat((.10,.28,.42))]; PF=[mat(x) for x in ((.05,.15,.6),(.85,.85,.85),(.7,.05,.05),(.06,.4,.12),(.85,.6,.05))]
def vn(x,y,sd):   # smooth lattice noise, -1..1
    g=np.random.RandomState(sd).rand(256,256)*2-1; xi,yi=np.floor(x).astype(int),np.floor(y).astype(int); a,b=x-xi,y-yi; a=a*a*(3-2*a); b=b*b*(3-2*b); G=lambda i,j:g[(xi+i)%256,(yi+j)%256]; return (G(0,0)*(1-a)+G(1,0)*a)*(1-b)+(G(0,1)*(1-a)+G(1,1)*a)*b
def fb(x,y,sd,o=4,rd=0): 
    s=0
    for k in range(o): v=vn(x*2**k+k*7.3,y*2**k-k*3.1,sd+k); s=s+(1-2*np.abs(v) if rd else v)*.5**k
    return s
TERR=[]
def field(fn,x0,x1,y0,y1,n,pick,loc=(0,0,0),sc=1,smooth=0,rz=0):   # height field, one material per facet chosen by pick(nz,z,noise)
    X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n)); d=(x1-x0)/n; X=X+vn(X*3.1,Y*3.1,5)*d*.35; Y=Y+vn(X*2.7,Y*2.7,6)*d*.35; Z=fn(X,Y); v=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange(n*n).reshape(n,n); a,b,c_,e=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel(); f=np.concatenate([np.stack([a,b,c_],1),np.stack([a,c_,e],1)])
    N=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); N/=np.linalg.norm(N,axis=1)[:,None]; C=v[f].mean(1); ms,ix=pick(N[:,2],C[:,2],fb(C[:,0]*.3,C[:,1]*.3,40,3)); me=bpy.data.meshes.new('t'); me.from_pydata(v.tolist(),[],f.tolist()); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',ix.astype(np.int32)); me.polygons.foreach_set('use_smooth',[bool(smooth)]*len(f)); o=bpy.data.objects.new('t',me); o.location=loc; o.scale=(sc,)*3; o.rotation_euler[2]=rz; S.collection.objects.link(o); return o
def seg(X,Y,P,s,p):
    z=np.full(X.shape,-99.)
    for (ax,ay,az),(bx,by,bz) in zip(P,P[1:]): L=(bx-ax)**2+(by-ay)**2; t=np.clip(((X-ax)*(bx-ax)+(Y-ay)*(by-ay))/L,0,1); d=np.hypot(X-ax-t*(bx-ax),Y-ay-t*(by-ay)); z=np.maximum(z,az+(bz-az)*t-s*d**p)
    return z
MR=[[(0,-3.6,70),(0,-1.5,65.5),(0,.4,62.6),(0,2.2,65.3),(0,3.9,69.3)],[(0,-3.6,70),(-6,-13,50),(-17,-32,27),(-30,-62,8)],[(0,-3.6,70),(8,-13,48),(25,-32,25),(42,-62,8)],[(0,3.9,69.3),(-1,9,56),(-4,22,51),(-10,40,49),(-16,68,42)],[(0,3.9,69.3),(13,9,46),(34,17,25),(62,26,8)],[(0,-2.6,68),(-12,-1,44),(-32,4,23),(-64,10,8)]]
def machh(X,Y):
    z=np.max([seg(X,Y,P,2.0,.87) for P in MR],0); d=np.hypot(X,Y); a=np.clip(d/16,.10,1); return np.maximum(z+fb(X*.16,Y*.16,3,4,1)*2.6*a-1.2*a+fb(X*.6,Y*.6,9,3)*.55*a,2+fb(X*.07,Y*.07,20)*4)
ER=[[(0,0,88.6),(-14,-6,66),(-34,-20,44),(-66,-40,14)],[(0,0,88.6),(16,-5,70),(38,-14,58),(68,-26,20)],[(0,0,88.6),(4,16,64),(8,44,40),(12,68,20)],[(0,0,88.6),(1,-12,62),(-6,-36,30),(-8,-66,10)]]
def ever(X,Y): z=np.max([seg(X,Y,P,1.7,.87) for P in ER],0); d=np.hypot(X,Y); a=np.clip(d/16,.12,1); return np.maximum(z+fb(X*.15,Y*.15,63,4,1)*3*a-1.4*a+fb(X*.6,Y*.6,69,3)*.6*a,2+fb(X*.07,Y*.07,80)*4)
def pk(nz,z,q): sn=(nz+q*.10+np.clip((z-40)/90,0,.25)>.52)&(z>21+q*6); gr=(z<15+q*5)&~sn; k=(q>0).astype(int); return SN+RK+GRN[:2],np.where(sn,k,np.where(gr,4+k,2+k))
snowpk=lambda nz,z,q:(SN,(q>.15).astype(int)); grpk=lambda nz,z,q:(GRN,np.clip((q*2+1.2).astype(int),0,2))
def peak(loc=(0,0,0),sc=1,rz=0,n=300,fn=machh): return field(fn,-72,72,-72,72,n,pk,loc,sc,0,rz)
hz=lambda x,y,fn=machh: float(fn(np.array([[float(x)]]),np.array([[float(y)]]))[0,0])
def clouds(n,R0,R1,z,s=1,seed=3):
    random.seed(seed); L=[]
    for k in range(n):
        a=random.uniform(0,6.283); R=random.uniform(R0,R1); e=E(p=(math.cos(a)*R,math.sin(a)*R,z+random.uniform(-3,3))); L.append((e,e.location.copy())); [ball((random.uniform(-7,7)*s,random.uniform(-4,4)*s,random.uniform(-.6,.6)*s),(random.uniform(4,7)*s,random.uniform(3,5)*s,random.uniform(1.5,2.6)*s),CLD,e) for _ in range(5)]
    return lambda t:[setattr(e,'location',(p.x+t*.45,p.y,p.z)) for e,p in L]
def ring(sn=1): ridge(130,30,HILL,.13,1); ridge(260,85,HILL2,.16,4,SNOW if sn else None)
def climber(p,rz=0,m=None,axe=1,pack=1,lamp=0,par=None,s=1):
    g=person(p,rz,m,par=par,s=s); ball((0,.02,1.80),(.235,.24,.17),m or ORG,g); box((0,-.17,1.70),(.30,.12,.09),BLK,g)
    J=[o for o in g.children if o.type=='MESH' and o.data.materials[0]==(m or o.data.materials[0])][0]; bpy.data.objects.remove(J); mm=m or ORG; cyl((0,0,.58),.30,.21,.50,mm,g,28)
    for q in (-1,1): L=cyl((q*.13,0,.05),.105,.135,.62,BLK2,g,14); L.name='leg%d'%q
    if pack: box((0,.33,1.14),(.42,.30,.62),TENT[1] if m!=TENT[1] else ORG,g); cyl((-.25,.33,1.52),.10,.10,.5,TENT[0],g,12,(0,1.57,0))
    if axe: h=E(p=(.40,-.16,.95),par=g); h.name='axe'; cyl((0,0,-.35),.022,.022,.95,WOOD,h,6); box((0,-.05,.60),(.04,.46,.05),BLK,h)
    if lamp:
        ball((0,-.24,1.86),.05,mat((1,.9,.6),.5,0,30),g); L=bpy.data.lights.new('h','SPOT'); L.energy=700; L.color=(1,.86,.6); L.spot_size=1.1; L.spot_blend=.7; L.shadow_soft_size=.05; o=bpy.data.objects.new('h',L); o.parent=g; o.location=(0,-.35,1.9); o.rotation_euler=(1.15,0,3.1416); S.collection.objects.link(o)
        o.rotation_euler=(V((0,-3,-.6))).to_track_quat('-Z','Y').to_euler()
    return g
def swing(g,t,sp=5): [setattr(o,'rotation_euler',(-.5+.8*max(0,math.sin(t*sp)),0,0)) for o in g.children if o.name.startswith('axe')]
def slope(ang=.75,seed=30,n=170,w=60,am=.55): 
    fn=lambda X,Y:Y*ang+fb(X*.10,Y*.10,seed,4)*am*2.2; field(fn,-w,w,-w,w,n,snowpk,smooth=1); return lambda x,y:hz(x,y,fn)
def flakes(n,box_,seed=4,wind=(-3.5,1,-2.6),s=.035):
    random.seed(seed); L=[(ball((0,0,0),s*random.uniform(.6,1.5),FROST,sm=0),[random.random() for _ in 'xyz'],random.uniform(.8,1.3)) for _ in range(n)]
    def go(c,t,on=1):
        for i,(o,q,v) in enumerate(L): o.location=[c[k]+((q[k]+wind[k]*v*t/box_[k])%1-.5)*box_[k] for k in range(3)]; o.hide_render=i/n>on or (o.location-cam.location).length<4
    return go
def rope(a,b,m=ROPE,r_=.022): a,b=V(a),V(b); d=b-a; o=cyl((0,0,0),1,1,1,m,None,6); o.location=a; o.scale=(r_,r_,max(.01,d.length)); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def rset(o,a,b,r_=.022): a,b=V(a),V(b); d=b-a; o.location=a; o.scale=(r_,r_,max(.01,d.length)); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
def pflags(a,b,n=16,sag=1.1):
    a,b=V(a),V(b); pt=lambda t:a*(1-t)+b*t-V((0,0,sag*4*t*(1-t)))
    for i in range(n): p,q=pt(i/n),pt((i+1)/n); rope(p,q,WHITE,.012); d=(q-p)*.42; m=(p+q)/2; M([tuple(m-d),tuple(m+d),tuple(m+d-V((0,0,.42))),tuple(m-d-V((0,0,.42)))],[(0,1,2,3)],PF[i%5])
def chorten(p,s=1): e=E(p=p); e.scale=(s,)*3; [box((0,0,.25+k*.42),(3.2-k*.6,3.2-k*.6,.42),WHITE,e) for k in range(3)]; ball((0,0,1.7),(1.0,1.0,.85),WHITE,e); box((0,0,2.65),(.6,.6,.4),GOLD,e); cyl((0,0,2.85),.28,.03,1.2,GOLD,e,12); return e
def hut(x,y,z,s=1,rz=0): e=E(p=(x,y,z)); e.rotation_euler[2]=rz; e.scale=(s,)*3; box((0,0,1.2),(5,3.4,2.4),random.choice((STONE,WALL[3])),e); [box((q,-1.72,1.3),(.8,.1,1.0),CARVE,e) for q in (-1.5,1.5)]; box((0,-1.72,.95),(.9,.1,1.9),WOOD,e); M([(-3,-2.3,2.3),(3,-2.3,2.3),(3,2.3,2.3),(-3,2.3,2.3),(-3,0,3.7),(3,0,3.7)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],TILE[1] if random.random()<.4 else BLUE if random.random()<.3 else STONE2,e); return e
def tent(p,m,rz=0): return M([(-1.3,-1.1,0),(1.3,-1.1,0),(1.3,1.1,0),(-1.3,1.1,0),(-1.3,0,1.6),(1.3,0,1.6)],[(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],m,None,p,(0,0,rz))
def tree(x,y,z,s=1): cyl((x,y,z),.22*s,.15*s,2.6*s,WOOD); [ball((x+random.uniform(-.6,.6)*s,y+random.uniform(-.6,.6)*s,z+(2.6+q*.9)*s),random.uniform(1.0,1.5)*s,GRN[k%3],sm=0) for k,q in enumerate((0,1,.4))]
def boat(p,m,rz=0):
    e=E(p=p); e.rotation_euler[2]=rz; n=12; v=[]; 
    for i in range(n+1): t=i/n*2-1; w=.75*(1-t*t)**.6; v+=[(t*3.2,-w,.55+.35*t**4),(t*3.0,-w*.5,.0+.3*t**4),(t*3.0,w*.5,.0+.3*t**4),(t*3.2,w,.55+.35*t**4)]
    f=[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(n) for j in range(3)]; o=M(v,f,m,e); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.07; person((-1.3,0,.1),1.57,par=e,s=.9); person((1.1,0,.1),1.57,par=e,s=.9); rope_=cyl((-1.6,-.6,.1),.03,.03,1.9,WOOD,e,6,(.5,0,0)); return e
def nflag(par,p,s=1):   # Nepal's flag, shape as in the constitution
    e=E(p=p,par=par); e.scale=(s,)*3; g=2.121; P=[(0,0),(3,0),(3-g,g),(3,g),(0,4)]; Q=[(-.16,-.16),(3.42,-.16),(3-g+.46,g-.16+.0),(3.5,g-.16),(-.16,4.28)]
    for K,m,y in ((Q,BLUE,0),(P,CRIM,-.012),(P,CRIM,.012)): M([(a*.3,y,b*.3) for a,b in K],[(0,1,2,4),(2,3,4)],m,e)
    for sy in (-.024,.024):
        st=lambda cx,cz,R,r0,n:M([(cx*.3,sy,cz*.3)]+[((cx+math.sin(k*math.pi/n)*(R if k%2==0 else r0))*.3,sy,(cz+math.cos(k*math.pi/n)*(R if k%2==0 else r0))*.3) for k in range(2*n)],[(0,1+k,1+(k+1)%(2*n)) for k in range(2*n)],WHITE,e)
        st(.80,1.0,.56,.36,12); st(.80,2.62,.24,.17,8); M([((.80+math.cos(a)*R)*.3,sy,(2.74+dz+math.sin(a)*R)*.3) for R,dz,rg in ((.52,0,range(0,13)),(.50,.14,range(12,-1,-1))) for a in [math.pi+k/12*math.pi for k in rg]],[(k,k+1,24-k,25-k) for k in range(12)],WHITE,e)
    cyl((-.06,0,-1.6),.03,.03,3.0,WOOD,e,8); return e
def ujack(par,p,s=1):
    e=E(p=p,par=par); e.scale=(s,)*3; box((.75,0,.45),(1.5,.02,.9),BLUE,e); a=math.atan2(.9,1.5)
    for q in (-1,1): box((.75,0,.45),(1.60,.030,.17),WHITE,e,(0,q*a,0)); box((.75,0,.45),(1.60,.036,.06),CRIM,e,(0,q*a,0))
    for sz,m,y in (((1.5,.30),WHITE,.042),((1.5,.18),CRIM,.050)): box((.75,0,.45),(sz[0],y,sz[1]),m,e)
    for sz,m,y in (((.30,.9),WHITE,.043),((.18,.9),CRIM,.051)): box((.75,0,.45),(sz[0],y,sz[1]),m,e)
    cyl((-.04,0,-1.6),.03,.03,2.6,WOOD,e,8); return e
dawn=lambda: light((1,.58,.36),(.20,.30,.62),(1,.66,.40),4.2,(68,0,-70)); noon=lambda: light((.62,.80,.98),(.10,.28,.70),(1,.93,.82),4.0,(48,0,-48),.8); glare=lambda: light((.50,.70,.95),(.06,.20,.58),(1,.92,.80),2.3,(64,0,-58),.52); dusk=lambda: light((1,.42,.24),(.16,.14,.40),(1,.50,.28),3.6,(74,0,-62)); grey=lambda k=1: light(mix((.62,.80,.98),(.62,.66,.72),k),mix((.10,.28,.70),(.40,.44,.52),k),(1,.95,.9),4.0-2.7*k,(48,0,-48),.8); night=lambda: light((.05,.09,.20),(.008,.015,.05),(.45,.60,1),.55,(50,0,40),.8)
def stars(n=260,R=300):
    random.seed(12); m=mat((1,1,1),1,0,5)
    for k in range(n): a,b=random.uniform(-.3,3.4),random.uniform(.12,1.2); ball((math.cos(a)*math.cos(b)*R,math.sin(a)*math.cos(b)*R,math.sin(b)*R),random.uniform(.25,.7),m,sm=0)
def shot(k):
    if k in (0,21,24):
        (dawn if k!=21 else dusk)(); peak(n=360); k!=24 and ridge(150,40,HILL2,.2,5,SNOW); o=clouds(34 if k!=24 else 120,26,95 if k!=24 else 150,24 if k!=24 else 36,1.1 if k!=24 else 2)
        if k==21: ball((60,170,150),7,mat((1,.95,.8),1,0,1.6))
        fl=flakes(120,(30,30,20),wind=(-7,2,-.5),s=.06) if k==24 else None
        def mv(u,t,f):
            o(t); a=3.45-.5*u if k==0 else 3.0+.35*u if k==21 else 3.35+.5*u; R=62-10*sm(u) if k==0 else 90+8*u if k==21 else 30+3*u; z=60+7*u if k==0 else 50 if k==21 else 73+3*u
            look((math.cos(a)*R,math.sin(a)*R,z),(0,0,58 if k==0 else 52 if k==21 else 65.5),(38 if k!=24 else 36)*(1.25 if TALL else 1)); fl and fl((0,0,68),t)
    elif k==1:
        noon(); fade=lambda fn: lambda X,Y: (fn(X,Y)+4)*np.clip((72-np.maximum(abs(X),abs(Y)))/24,0,1)**.8-4; peak((-58,0,0),fn=fade(machh)); e=peak((62,0,0),fn=fade(ever)); box((0,60,1.2),(1400,900,2),GRN[1]); ridge(300,34,HILL,.16,1); [box((x,-20,z),(w,.5,.7),YEL) for x,z,w in ((-58,70,60),(62,88.6,60))]; o=clouds(16,80,130,14)
        def mv(u,t,f): o(t); e.scale=(1,1,max(.05,sm((t-.6)/1.8))); look((-14+22*u,-212,64),(2,0,44),40)
    elif k in (2,25):
        (dawn if k==2 else dusk)(); box((0,60,-.1),(500,330,.2),WATER); peak((6,330,0),1.45,.0,300); ridge(235,40,HILL,.16,1); ridge(205,20,GRN[1],.2,3); random.seed(4)
        for j in range(34): x=random.uniform(-150,150); y=150+random.uniform(0,38)-abs(x)*.12; box((x,y,-.4),(16,16,2.2),GRN[j%3]); house(x,y,8,6,random.uniform(5,9),random.uniform(-.4,.4)).location.z=.6
        for j in range(60): x=random.uniform(-170,170); tree(x,138+random.uniform(-6,12)-abs(x)*.12,0,random.uniform(1.6,2.6))
        B=[boat((x,y,0),m,z) for x,y,m,z in ((-7,2,PF[2],.2),(6,14,PF[4],2.9),(-20,34,PF[0],.4),(24,40,PF[3],3.0))]; P=[b.location.copy() for b in B]
        def mv(u,t,f): [(setattr(b,'location',(p.x+t*.35*(1 if i%2==0 else -1),p.y,.05*math.sin(t*2+i))),setattr(b,'rotation_euler',(.03*math.sin(t*1.7+i),0,b.rotation_euler[2]))) for i,(b,p) in enumerate(zip(B,P))]; look((4-5*u,-24-(8*u if k==25 else -3*u),4.2+(7*u if k==25 else 0)),(0,60,17+3*u),40)
    elif k==3:
        noon(); peak(n=340); o=clouds(44,30,90,30,1.1); F=E('fish'); FM=mat((1,.36,.05),.35); ball((0,0,-13),(2.6,5.0,9),FM,F); [ball((q*2.3,-1.2,-18),.55,BLK,F) for q in (-1,1)]; M([(.4,0,-6),(-.4,0,-6),(0,-9.0,10),(0,-1.0,3.6),(0,9.0,10),(0,1.0,3.6)],[(0,2,3),(0,3,5),(0,5,4),(1,3,2),(1,5,3),(1,4,5),(0,1,2),(1,0,4)],FM,F)
        def mv(u,t,f):
            o(t); s=sm((t-.4)/2.4); a=(1-s)*2.6; F.location=(-14,30-8*s,40+26*math.sin(math.pi*min(1,s*1.02))*.8+16*s); F.rotation_euler=(-a,0,.10*math.sin(t*3)); look((-84,4+3*u,60),(0,8,58),38)
    elif k in (4,23):
        dawn() if k==4 else noon(); random.seed(6); g=lambda X,Y:fb(X*.04,Y*.04,33)*1.6+np.maximum(0,(Y-20))*.05; field(g,-70,70,-30,110,110,grpk); peak((0,190,-8),1.25,-1.45,300); ridge(118,24,HILL,.14,1)
        gz=lambda x,y:hz(x,y,g)
        for x,y,q in ((-13,14,.3),(-19,24,.2),(-9,27,.1),(-24,10,.5))+(((14,18,-.3),(21,28,-.3)) if k==4 else ()): hut(x,y,gz(x,y),1.1,q)
        [tree(x,y,gz(x,y),1.2) for x,y in ((-28,30),(27,34),(-6,40),(16,44),(30,20),(-33,18))]; c_=(11,12) if k==4 else (12,13); chorten((*c_,gz(*c_)),1.35); z=gz(*c_); pflags((c_[0],c_[1],z+5.3),(c_[0]-11,c_[1]-3,z+2.4)); pflags((c_[0],c_[1],z+5.3),(c_[0]+11,c_[1]+1,z+3))
        C=[person((x,y,gz(x,y)),q,s=1.15) for x,y,q in ((2.5,4,3.0),(4.0,4.8,3.3),(5.6,3.6,2.9),(7.6,6,2.6),(-6,9,1))]; T_=[climber((x,y,gz(x,y)),q,m,s=1.15) for x,y,q,m in ((-8.5,3,2.4,ORG),(-6.8,3.8,3.0,PF[0]),(-10.4,4.6,2.0,PF[3]))] if k==23 else []
        def mv(u,t,f): [setattr(c_,'rotation_euler',(.10*max(0,math.sin(t*1.3+i)),0,c_.rotation_euler[2])) for i,c_ in enumerate(C)]; look((-3+6*u,-13+2*u,4.6),(0,40,13.5),30)
    elif k in (5,7):
        noon(); random.seed(3)
        if k==5:
            light((.62,.80,.98),(.10,.28,.70),(1,.90,.74),4.6,(46,0,-8),1.2)
            g=lambda X,Y:np.maximum(np.abs(X-3*np.sin(Y*.07))*1.0,0)**1.35*.62+fb(X*.12,Y*.12,31)*1.6*np.clip(np.abs(X)/6,0,1); field(g,-60,60,-20,160,220,lambda nz,z,q:(GRN+RK,np.where(nz<.52+q*.1,3+(q>0),np.clip((q*2+1.2).astype(int),0,2)))); box((0,70,.55),(9,200,.1),WATER); peak((-6,270,0),1.25,-.9,280); W=climber((3.6,0,1.5),math.pi,TENT[1],0,1,s=1.2)
            for _ in range(70): y=random.uniform(0,130); x=random.choice((-1,1))*random.uniform(9,24)+3*math.sin(y*.07); tree(x,y,hz(x,y,g)-.2,random.uniform(.9,1.7))
            for _ in range(60): y=random.uniform(-10,60); ball((3*math.sin(y*.07)+random.uniform(-5,5),y,.6),random.uniform(.2,.7),STONE,sm=0)
            def mv(u,t,f): y=2+t*1.1; x=3*math.sin(y*.07)+4.6; W.location=(x,y,hz(x,y,g)+.05*abs(math.sin(t*4))); walk(W,t); look((x-2.2,y-7.2,W.location.z+2.6+.8*u),(x-1.6,y+14,6.5),28)
        else:
            g=lambda X,Y:(Y+4)*.42+fb(X*.06,Y*.06,31)*1.2; h=lambda X,Y:np.where(np.abs(Y)<1.6,1.7+fb(X*.06,Y*0,31)*1.2,g(X,Y)); field(h,-70,70,-26,60,170,grpk); peak((-20,210,-10),1.25,-1.2,280); L=[]
            for i in range(17): 
                if i in (0,5,6,11): e=climber((0,0,0),1.57,(ORG,PF[0],TENT[0],PF[3])[(0,5,6,11).index(i)],1,1,s=1.15)
                else: e=person((0,0,0),1.57,s=1.1); cyl((0,.42,.72),.20,.42,.85,CANE,e,14); box((0,.42,1.75),(.62,.6,.42),TENT[i%2],e); box((0,-.02,1.87),(.44,.40,.05),WHITE,e)
                L.append(e)
            [tree(x,y,hz(x,y,h),1.1) for x,y in [(random.uniform(-45,45),random.uniform(8,30)) for _ in range(26)]]
            def mv(u,t,f):
                for i,e in enumerate(L): x=-13+i*2.1+t*.95; e.location=(x,0,hz(x,0,h)+.05*abs(math.sin(t*4+i))); walk(e,t+i*.7)
                look((-2+t*.95,-11.5,4.6+1.2*u),(5+t*.95,7,3.7),28)
    elif k==6:
        noon(); peak(n=360); [field(ever,-72,72,-72,72,150,pk,p,s,0,q) for p,s,q in (((-150,70,-14),.95,.4),((-120,-110,-20),.8,1.9),((-60,170,-10),.95,2.6),((-215,-10,-14),.95,1.1))]; o=clouds(12,100,150,60,.8); W=[(-34,-6),(-30,6),(-24,16),(-15,24),(-7,27),(-3.6,22),(-1.6,14),(-1,9),(1.2,7),(.6,5.4),(0,4.1)]; D=[]
        for a,b in zip(W,W[1:]): n=max(2,int(math.hypot(b[0]-a[0],b[1]-a[1])/1.0)); D+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
        D=[ball((x,y,hz(x,y)+.7),.62,ROUTE,sm=0) for x,y in D]
        def mv(u,t,f): o(t); [setattr(d,'hide_render',i/len(D)>sm((t-1.6)/5)) for i,d in enumerate(D)]; look(mix((-96,-14,34),(-88,10,60),sm(u)),mix((0,0,42),(-6,8,46),sm(u)),34)
    elif k==8:
        dusk(); hs=slope(.05,31,120,60,.5); peak((10,150,-30),1.1,-1.57,280); ridge(120,30,HILL2,.2,5,SNOW); [tent((x,y,hs(x,y)),m,q+1.57) for x,y,m,q in ((-5,6,TENT[0],.3),(3.6,8,TENT[1],-.3),(8,5,TENT[0],-.6))]; z=hs(0,0)
        A=person((0,.4,z-.42),-.25,PF[0],s=1.2); box((0,1.0,z+.35),(1.0,.6,.7),TENT[1]); [ball((q,-.35,z+.10),(.14,.62,.14),PF[0],None,(0,0,q*.3)) for q in (-.2,.2)]
        C=[climber((-1.7,.0,z),1.05,ORG,0,0,s=1.2),climber((1.8,.1,z),-1.15,PF[3],0,0,s=1.2),person((3.2,1.6,z),-.7,s=1.15)]; fr=ball((-3.2,-.8,z+.25),(.25,.25,.4),mat((1,.4,.08),1,0,14)); [cyl((-3.2,-.8,z+.05),.06,.06,.9,WOOD,None,6,(1.45,0,q)) for q in (0,1,2)]
        def mv(u,t,f): A.rotation_euler[0]=.10+.05*math.sin(t*1.2); [setattr(c_,'rotation_euler',(.18+.06*math.sin(t*1.4+i),0,c_.rotation_euler[2])) for i,c_ in enumerate(C)]; fr.scale=(.25,.25,.4+.1*math.sin(t*9)); look((-2.4+2.0*u,-6.6+.8*u,z+2.5),(0,2,z+1.45),32)
    elif k==9:
        glare(); hs=slope(.38,32,170,60,.7); peak((14,170,30),1.0,-1.57,280); ridge(130,70,HILL2,.2,5,SNOW)
        A=person((0,0,0),0,CL[1],s=1.2); cyl((0,.46,.62),.24,.50,1.0,CANE,A,16); I=E(p=(0,.50,.95),par=A); I.rotation_euler[2]=math.pi; person((0,0,-.12),0,PF[0],par=I,s=.9); box((0,-.02,1.87),(.44,.40,.05),WHITE,A); C=[person((0,0,0),0,m,s=1.15) for m in (CL[3],CL[2],CL[4],CL[0])]; O_=[(-1.7,1.6),(1.8,1.2),(-2.6,4.2),(2.9,4.4)]
        def mv(u,t,f):
            y=9-t*1.15
            for i,(c_,(x,d)) in enumerate(zip([A]+C,[(0,0)]+O_)): c_.location=(x,y+d,hs(x,y+d)-.05+.06*abs(math.sin(t*4+i))); walk(c_,t+i)
            A.rotation_euler[2]=-.55; look((3.4-2.0*u,y-6.4,hs(0,y-6.4)+2.3),(.1,y+.6,hs(0,y)+1.5),36)
    elif k in (10,11):
        glare(); hs=slope(.72,34,190,60,.8); ridge(150,110,HILL2,.2,5,SNOW); C=[climber((x,y,hs(x,y)-.1),q,m,1,1,s=1.2) for x,y,q,m in ((-1.9,1,.5,ORG),(.1,1.4,-.1,PF[0]),(2.1,.8,-.6,PF[3]))]; random.seed(5); B=[(ball((0,0,0),random.uniform(.25,1.25),random.choice(SN+[CLD]),sm=0),random.uniform(-15,15),random.uniform(0,16),random.uniform(0,6)) for _ in range(330)]
        def mv(u,t,f):
            f0=33-max(0,t-2.6)*4.6 if k==10 else 5-t*7.5; [(setattr(o,'location',(x,f0+d,hs(x,f0+d)+.4+.7*abs(math.sin(t*5+p)))),setattr(o,'rotation_euler',(t*4+p,p,0)),setattr(o,'hide_render',(f0+d<-40) or (k==11 and t>5.4))) for o,x,d,p in B]
            if k==10: [setattr(c_,'rotation_euler',(0,0,c_.rotation_euler[2]+(.0 if t<4.5 else .0))) for c_ in C]; look((-4+2.4*u,-7.0,hs(-3,-7)+3.0),(0,9,hs(0,5)+3.6),29)
            else:
                s=sm((t-.6)/3.4); y=1.4-12.5*s; A=C[1]; A.location=(.1+.7*s,y,hs(.1+.7*s,y)-.1+.25*math.sin(math.pi*s)); A.rotation_euler=(s*6.283*2 if s<1 else 0,.5*math.sin(6.283*s),-.1); look((-6+1.5*u,-19+1.5*u,hs(-4,-19)+5.6),(0,-4.5,hs(0,-4.5)+1.6),34)
    elif k==12:
        glare(); fn=lambda X,Y:np.where(Y<0,Y*2.6+fb(X*.25,Y*.25,35)*.9,-Y*1.6+fb(X*.2,Y*.2,36)*.5)+1.2*fb(X*.12,X*0,37); field(fn,-40,40,-34,24,230,snowpk,smooth=0); ridge(150,60,HILL2,.2,5,SNOW); o=clouds(24,60,120,-34,1.3); top=(0,.0,hz(0,0,fn)); C=[climber((0,0,0),math.pi,m,0,1,s=1.2) for m in (ORG,PF[0])]; T_=[climber((x,.4,hz(x,.4,fn)-.2),0,m,1,0,s=1.2) for x,m in ((-.9,PF[2]),(1.0,PF[3]))]; R=[rope(top,(0,-1,0)) for _ in range(2)]
        def mv(u,t,f):
            for i,(c_,q) in enumerate(zip(C,R)): y=-4.0+i*2.3-t*.36; x=.5*i; z=hz(x,y,fn); c_.location=(x,y-.55,z-.9+.08*abs(math.sin(t*3+i))); c_.rotation_euler=(-.25,.06*math.sin(t*3+i),math.pi); rset(q,(0,-.1,top[2]+.9),(x,y-.75,z+.5))
            look((-11+3*u,-13-1.5*u,top[2]-8),(0,-2.8,top[2]-6.6),31)
    elif k==13:
        glare(); fn=lambda X,Y:np.where(Y>0,np.minimum(Y*4.2,9+fb(X*.3,X*0,38)*1.6),0)+fb(X*.3,Y*.3,39)*.35; field(fn,-34,34,-24,30,220,snowpk,smooth=0); ridge(130,50,HILL2,.2,5,SNOW)
        ho=ball((0,.62,1.35),(1.05,.75,1.35),mat((.03,.10,.20),.4)); [ball((math.cos(a)*1.15,.28,1.35+math.sin(a)*1.4),random.uniform(.2,.36),ICE,sm=0) for a in [i/22*6.283 for i in range(22)]]; A=climber((.1,-1.0,.05),math.pi,PF[2],1,0,s=1.2); B=climber((-2.7,-1.6,.05),-2.2,PF[3],1,0,s=1.2); random.seed(7); Q=[(ball((0,0,0),random.uniform(.05,.14),ICE,sm=0),random.uniform(-1.6,1.6),random.uniform(1,3),random.random()) for _ in range(46)]; [ball((random.uniform(-2.2,2.2),random.uniform(-1.6,-.2),.1),random.uniform(.12,.34),ICE,sm=0) for _ in range(46)]
        def mv(u,t,f): swing(A,t,6); swing(B,t+.5,5); A.rotation_euler[0]=.12*max(0,math.sin(t*6)); [setattr(o,'location',(x*((t*1.3+p)%1),-.2-1.6*((t*1.3+p)%1),1.4+h*((t*1.3+p)%1)-4.2*((t*1.3+p)%1)**2)) for o,x,h,p in Q]; look((4.6-1.6*u,-6.6+.8*u,2.4),(-.3,0,1.55),32)
    elif k==14:
        noon(); n=20; m=34; v=[]; random.seed(9)
        for j in range(m):
            for i in range(n): a=i/n*6.283; R=1.35+random.uniform(-.16,.16); v.append((math.cos(a)*R*.85+.25*math.sin(j*.25),j*.5-2,1.3+math.sin(a)*R))
        IC2=mat((.34,.62,.82),.18,0,.10); M(v,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(m-1) for i in range(n)],IC2); x1=.25*math.sin(33*.25); peak((20,120,-58),1.0,-1.57,280); ridge(150,40,HILL2,.2,5,SNOW)
        L=bpy.data.lights.new('p','POINT'); L.energy=160; L.color=(.75,.9,1); L.shadow_soft_size=.4; o=bpy.data.objects.new('p',L); S.collection.objects.link(o); A=climber((.35,11,.12),-.2,PF[2],1,0,s=.98)
        def mv(u,t,f): y=-1+6.5*sm(u); o.location=(.2,y+3.5,2.0); A.rotation_euler=(0,.05*math.sin(t*2),-.3+.2*math.sin(t)); look((.25*math.sin((y+2)*.5),y,1.35+.04*math.sin(t*5)),(x1*.6,16,1.45),24)
    elif k in (15,16,18):
        (night if k==15 else noon)(); hs=slope(.62,36,190,60,.7); ridge(170,120 if k!=18 else 60,HILL2,.2,5,SNOW); k==15 and stars(); C=[climber((0,0,0),math.pi,m,1,1,k==15,s=1.2) for m in (ORG,PF[0])]; ro=rope((0,0,0),(0,1,1)); fl=flakes(420,(26,24,16)); H=[ball((0,0,0),(.17,.26,.05),mat((.32,.42,.56),1),sm=1) for _ in range(44)]
        def mv(u,t,f):
            sp=.42; y0=2+t*sp if k!=18 else 5
            for i,c_ in enumerate(C): y=y0-i*3.6; x=.5*i; c_.location=(x,y,hs(x,y)-.34); c_.rotation_euler=(-.12,.05*math.sin(t*2.4+i),math.pi); walk(c_,t+i,2.4)
            a,b=C; rset(ro,a.location+V((0,-.1,1.1)),b.location+V((0,.1,1.2)))
            for i,h in enumerate(H): y=y0-.4-i*.45; x=.17*(1 if i%2 else -1)+.5*min(1,(y0-y)/3.6); h.location=(x,y,hs(x,y)+.02); h.rotation_euler[0]=.55; q=1-(sm((t-1.8-(43-i)*.10)/1.6) if k==18 else 0); h.scale=(.17*q+.001,.26*q+.001,.05*q+.001)
            if k==16: q=sm((t-1.2)/3.2); grey(q); fl((0,3,hs(0,3)+3),t,q)
            elif k==18: grey(1); fl((0,-2,hs(0,-2)+4),t,1)
            else: fl((0,0,-90),t,0)
            if k==18: look((5.6-1.0*u,9.0,hs(5,9.0)+5.6),(.2,-3,hs(0,-3)+.2),30)
            else: look((-5.2+2*u,y0-9.2,hs(-3,y0-9.2)+3.0),(.3,y0+3.5,hs(0,y0+1)+2.6),30)
    elif k==17:
        grey(1); fn=lambda X,Y:np.where(Y<0,Y*.75,Y*1.9)+fb(X*.3,Y*.3,41)*.7; crest=lambda X:15+4.5*np.abs(((X+40)*.11)%2-1)+fb(X*.35,X*0,43)*2.6; field(lambda X,Y:np.minimum(fn(X,Y),crest(X)-(Y-9)*1.2),-45,45,-30,30,240,lambda nz,z,q:(SN+[ICE],np.where((z>.5)&(q>-.35),2,(q>.1).astype(int))),smooth=0); ridge(160,60,HILL2,.2,5,SNOW)
        A=climber((0,-.6,-.45),math.pi,ORG,1,1,s=1.2); B=climber((-1.7,-3.4,-2.6),math.pi-.4,PF[0],1,1,s=1.2); fl=flakes(420,(28,26,20)); random.seed(7); Q=[(ball((0,0,0),random.uniform(.03,.08),ICE,sm=0),random.uniform(-1,1),random.uniform(.6,2),random.random()) for _ in range(26)]
        def mv(u,t,f): swing(A,t,4.5); fl((0,0,6),t); [setattr(o,'location',(.4+x*((t+p)%1),-.5-.9*((t+p)%1),1.5+h*((t+p)%1)-4*((t+p)%1)**2)) for o,x,h,p in Q]; look((-6.5+2.5*u,-12.5,1.0),(.5,2,5.4+2.6*sm(u)),27)
    elif k==19:
        grey(.75); hs=slope(.30,44,170,60,.5); ridge(150,60,HILL2,.2,5,SNOW); z=hs(0,0); a=nflag(None,(.35,0,z+1.35),1.05); b=ujack(None,(-1.95,.15,z+1.35),1.0); [ball((random.uniform(-.2,.2)+x,random.uniform(-.3,.3),z),random.uniform(.25,.45),SN[0]) for x in (-1.95,.35) for _ in range(5)]; C=[climber((3.2,1.6,hs(3.2,1.6)-.1),-.6,ORG,1,1,s=1.2),climber((-3.6,1.5,hs(-3.6,1.5)-.1),.6,PF[0],1,1,s=1.2)]; fl=flakes(420,(18,18,11),s=.03)
        def mv(u,t,f): s=sm((t-3.2)/4)*.85; a.location.z=z+1.35-s; b.location.z=z+1.35-s; [setattr(o,'rotation_euler',(0,0,.10*math.sin(t*4+i))) for i,o in enumerate((a,b))]; fl((0,0,z+3),t); look((1.6-1.8*u,-6.6,z+2.0),(0,.6,z+1.65),36)
    elif k==20:
        light((.10,.07,.05),(.03,.03,.05),(1,.72,.42),1.0,(40,0,30),.6); box((0,0,-.2),(30,16,.4),WOOD); L=bpy.data.lights.new('l','AREA'); L.energy=420; L.color=(1,.74,.45); L.size=1.6; o=bpy.data.objects.new('l',L); o.location=(-3.5,2.5,5.5); o.rotation_euler=(V((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
        box((0,0,.08),(6.6,4.4,.12),RED)
        def page(q,par=None): 
            e=E(p=(0,0,.30),par=par); random.seed(int(q)+3); box((q*1.58,0,0),(3.1,4.1,.02),PAPER,e); [box((q*1.58-(0 if (j+1)%5 else .4),1.6-j*.24,.0),(2.4 if (j+1)%5 else 1.6,.055,.026),INK,e) for j in range(14 if q<0 else 6)]; return e
        [box((q*1.58,0,.21),(3.12,4.12,.16),PAPER) for q in (-1,1)]; page(-1); R=page(1); Pg=page(1); Pg.location.z=.33
        for q,h,zz,mm in ((0,1.3,.322,RK[1]),(-.62,.7,.326,RK[0]),(.7,.8,.330,RK[0])): x=1.58+q; M([(x-.75,-1.5,zz),(x+.75,-1.5,zz),(x+.09,-1.5+h,zz),(x,-1.5+h*.86,zz),(x-.09,-1.5+h*.97,zz)],[(0,1,3),(1,2,3),(0,3,4)],mm)
        cyl((-4.6,1.4,0),.5,.55,1.0,WHITE,None,20); box((4.4,-1.4,.09),(.12,2.6,.12),GOLD,None,(0,0,.5)); K=E(p=(4.7,1.6,0)); [cyl((0,0,0),.42,.10,1.2,GOLD,K,16),ball((0,0,1.35),(.16,.16,.34),mat((1,.5,.12),1,0,16),K)]
        def mv(u,t,f): Pg.rotation_euler=(0,-math.pi*.995*sm((t-1.6)/1.5),0); look((.6-1.0*u,-5.9+.9*u,5.0-.5*u),(.2,.0,.1),34)
    elif k==22:
        dusk(); g=lambda X,Y:fb(X*.05,Y*.05,33)*1.2; field(g,-70,70,-30,110,110,grpk); peak((0,180,-6),1.3,-1.45,300); ridge(110,18,HILL,.14,1); z=hz(0,6,g); [cyl((x,6,z-.5),.14,.14,2.6,WOOD) for x in (-4.6,4.6)]; [rope((-4.6,6,z+h),(4.6,6,z+h),RED,.06) for h in (1.0,1.7)]; e=E(p=(0,5.85,z+1.95)); cyl((0,0,0),.92,.92,.08,CRIM,e,19,(1.571,0,0)); box((0,-.10,0),(1.25,.06,.30),WHITE,e); A=climber((-1.0,1.5,hz(-1,1.5,g)),math.pi,ORG,1,1,s=1.2); random.seed(3); [tree(x,y,hz(x,y,g),1.4) for x,y in ((-14,16),(15,18),(-20,26),(22,30),(-11,30))]
        def mv(u,t,f): s=sm((t-3.4)/1.6); A.rotation_euler[2]=math.pi*(1-s); y=1.5-max(0,t-5.0)*.9; A.location=(-1.0,y,hz(-1,y,g)); t>5 and walk(A,t); look((3.2-1.2*u,-7.5,z+2.6),(0,20,z+5.0),29)
    return mv
SF=f'mach_{SH}'+('t' if TALL else ''); mv=shot(SH); T_=(json_:=__import__('json')).load(open('/home/user/blend/mach_len.json'))['t' if TALL else 'w'].get(str(SH),8); N=int(T_*FPS)+1; os.makedirs(f'/home/user/blend/out/{SF}',exist_ok=True); fs=[int(float(x)*(N-1)) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
for f in fs:
    p=f'/home/user/blend/out/{SF}/{f:04d}.jpg'
    if len(sys.argv)<5 and os.path.exists(p): continue
    q=time.time(); mv(f/(N-1),f/FPS,f); r.filepath=p; bpy.ops.render.render(write_still=True); print('shot',SH,f,'of',N,round(time.time()-q,1),flush=True)

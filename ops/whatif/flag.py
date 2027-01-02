# Nepal's flag, 3D story, own models. bpyenv python flag.py <shot> <percent> <samples> [u,u,..] -> out/flag_<shot>[t]/NNNN.jpg ; WH=1080x1920 for the tall Short
import sys; sys.path.insert(0,'/home/user/blend'); import flaggeo as G
src0=open('/home/user/blend/mach.py').read().replace('mach_len','flag_len'); src0=src0[:src0.index('def shot(k):')].replace("replace('nyata_len','flag_len')","replace('nyata_len','flag_len')"); exec(src0)
c.transparent_max_bounces=24; TEX={}
def tex(n,em=0):
    if (n,em) in TEX: return TEX[n,em]
    m=mat((1,1,1),.8); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/user/blend/ftex/{n}.png'); t.extension='CLIP'; b=m.node_tree.nodes['Principled BSDF']; k=m.node_tree.links; k.new(t.outputs['Color'],b.inputs['Base Color']); k.new(t.outputs['Alpha'],b.inputs['Alpha']); em and (k.new(t.outputs['Color'],b.inputs['Emission Color']),b.inputs['Emission Strength'].__setattr__('default_value',em)); TEX[n,em]=m; m['img']=1; return m
def cloth(n,p=(0,0,0),s=1,par=None,sx=1,sz=1,rect=0,amp=1,ph=0,em=0,rz=0):   # a waving cloth; origin = lower corner at the pole
    nx,nz=34,30; x0,z0,x1,z1=(0,0,1.5,1) if rect else (-.25,-.25,3.75,4.75); gx,gz=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(z0,z1,nz)); k=1 if rect else 1/3
    i=np.arange(nx*nz).reshape(nz,nx); f=np.stack([i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel()],1); me=bpy.data.meshes.new('c'); me.from_pydata(np.stack([gx.ravel()*k,gx.ravel()*0,gz.ravel()*k],-1).tolist(),[],f.tolist()); me.materials.append(tex(n,em)); uv=me.uv_layers.new(); U=np.stack([(gx-x0)/(x1-x0),(gz-z0)/(z1-z0)],-1).reshape(-1,2); uv.data.foreach_set('uv',U[f.ravel()].ravel().astype(np.float32)); me.polygons.foreach_set('use_smooth',[True]*len(f))
    o=bpy.data.objects.new('c',me); o.location=p; o.scale=(s*sx,s,s*sz); o.rotation_euler[2]=rz; o.parent=par; S.collection.objects.link(o); X=gx.ravel()*k; Z=gz.ravel()*k
    def wv(t): a=np.clip(X,0,None); y=amp*(.11*a*np.sin(5.2*a-3.4*t+ph+Z*.9)+.035*a*np.sin(9.5*a-5.2*t+ph*2+Z*2.1)); me.vertices.foreach_set('co',np.stack([X*(1-.04*amp),y,Z-.05*amp*a*a],-1).ravel().astype(np.float32)); me.update()
    wv(0); o['k']=1; return o,wv
def pole(p,h,r_=.05,par=None,m=WOOD): cyl(p,r_,r_*.8,h,m,par,10); ball((p[0],p[1],p[2]+h+r_),r_*2.2,GOLD,par)
REDC=mat((.68,.004,.026),.8); REDD=mat((.36,.01,.03),.9); BLUC=mat((0,.021,.26),.8); CHALK=mat((1,1,.95),.5,0,1.6); YL=mat((1,.72,.08),.5,0,2.4); CY=mat((.1,.85,1),.5,0,2.0); CREAM=mat((.80,.74,.62),.9); WH2=mat((.95,.95,.95),.7)
def poly(P,m,par=None,z=0): return M([(x,y,z) for x,y in P],[tuple(range(len(P)))],m,par)
def fan(P,cn,m,par=None,z=0): n=len(P); return M([(cn[0],cn[1],z)]+[(x,y,z) for x,y in P],[(0,1+i,1+(i+1)%n) for i in range(n)],m,par)
ang=lambda c_,r_,a,b,n=40:[(c_[0]+r_*math.cos(a+(b-a)*i/n),c_[1]+r_*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
h_=math.asin(G.rM/G.rL); CRES=ang(G.M,G.rM,math.pi,2*math.pi)+ang(G.L,G.rL,-math.pi/2+h_,-math.pi/2-h_)
ray=lambda c_,ro,ri,n,a0,a1:[(c_[0]+math.sin(a0+(a1-a0)*k/(2*n))*(ri if k%2==0 else ro),c_[1]+math.cos(a0+(a1-a0)*k/(2*n))*(ri if k%2==0 else ro)) for k in range(2*n+1)]
def strip(A_,B_,m,par,z): n=len(A_); return M([(x,y,z) for x,y in A_]+[(x,y,z) for x,y in B_],[(i,i+1,n+i+1,n+i) for i in range(n-1)],m,par)
def moon3(par,z): 
    e=E(p=(G.T[0],G.T[1],z),par=par); i=E(p=(-G.T[0],-G.T[1],0),par=e); n=41; A_=ang(G.M,G.rM,math.pi,2*math.pi); B_=ang(G.L,G.rL,-math.pi/2-h_,-math.pi/2+h_); strip(A_,B_,WH2,i,0); fan(ang(G.T,G.rT2,0,2*math.pi)[:-1],G.T,WH2,i,.002); fan(ray(G.T,G.rT,G.rT2*.98,8,-math.pi/2,math.pi/2),G.T,WH2,i,.004); return e
def sun3(par,z): e=E(p=(G.W[0],G.W[1],z),par=par); fan(ray((0,0),G.r2,G.r1,12,math.pi/12,math.pi*25/12)[:-1],(0,0),WH2,e); return e
class Draw:   # glowing lines that grow in order
    def __init__(s,par,z,w=.014): s.p,s.z,s.w,s.L=par,z,w,[]
    def ln(s,a,b,t0,t1,m=CHALK,w=1): d=V((*b,0))-V((*a,0)); o=cyl((a[0],a[1],s.z),1,1,1,m,s.p,8); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); q=s.w*w; s.L.append((t0,t1,lambda u:setattr(o,'scale',(q,q,max(.0001,d.length*u))),[o]))
    def arc(s,c_,r_,a,b,t0,t1,m=CHALK,n=48,w=1):
        P=ang(c_,r_,a,b,n); O=[]
        for p,q in zip(P,P[1:]): d=V((*q,0))-V((*p,0)); o=cyl((p[0],p[1],s.z),1,1,1,m,s.p,6); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.scale=(s.w*w,s.w*w,d.length*1.05); O.append(o)
        s.L.append((t0,t1,lambda u:[setattr(o,'hide_render',i>=u*n) for i,o in enumerate(O)],O))
    def dot(s,p,t0,m=YL,r_=3.2): o=ball((p[0],p[1],s.z),1,m,s.p); s.L.append((t0,t0+.05,lambda u:setattr(o,'scale',(max(.0001,s.w*r_*u),)*3),[o]))
    def at(s,u):
        for a,b,f,O in s.L: q=sm((u-a)/(b-a)); f(q); [setattr(o,'hide_render',True) for o in O] if q<=0 else len(O)==1 and setattr(O[0],'hide_render',False)
def steps(D,k,a=0,b=1):   # the constitution's lines of part k, drawn while u goes from a to b
    T_=lambda x:a+(b-a)*x; A,B,C,Dp,E_,F,g,H,I,J,K,L_,M_,N_=G.A,G.B,G.C,G.D,G.E,G.F,G.G,G.H,G.I,G.J,G.K,G.L,G.M,G.N
    if k==0: D.ln(A,B,T_(.02),T_(.34),w=1.5); D.dot(A,T_(0)); D.dot(B,T_(.34)); D.ln(A,C,T_(.5),T_(.92),w=1.5); D.dot(C,T_(.92))
    if k==1: D.dot(Dp,T_(0)); D.ln(B,Dp,T_(.02),T_(.26)); D.arc(B,3,math.pi,math.pi*.75,T_(.2),T_(.36),CY,w=.7); D.dot(E_,T_(.36)); D.ln(F,g,T_(.38),T_(.56),w=1.5); D.dot(g,T_(.56)); D.ln(C,g,T_(.56),T_(.74),w=1.5)
    if k==2: D.ln(H,I,T_(0),T_(.12),w=.7); D.ln(J,K,T_(.08),T_(.18),w=.7); D.ln(J,g,T_(.14),T_(.24),w=.7); D.dot(L_,T_(.18)); D.arc(L_,G.rL,-math.pi/2-1.2,-math.pi/2+1.2,T_(.24),T_(.38),CY); D.dot(M_,T_(.24)); D.arc(M_,G.rM,math.pi,2*math.pi,T_(.36),T_(.5),YL); D.dot(N_,T_(.34)); D.arc(N_,G.rN,-.3,math.pi+.3,T_(.46),T_(.58),CY); D.arc(G.T,G.rT,0,math.pi,T_(.56),T_(.66),YL)
    if k==3: D.ln(G.U,(3-G.U[1],G.U[1]),T_(0),T_(.16),w=.7); D.dot(G.W,T_(.16)); D.arc(G.W,G.r1,0,2*math.pi,T_(.2),T_(.42),CY); D.arc(G.W,G.r2,0,2*math.pi,T_(.36),T_(.6),YL)
def text(s_,p,sz,m,par=None,rot=(1.5708,0,0)):
    cu=bpy.data.curves.new('t','FONT'); cu.body=s_; cu.size=sz; cu.extrude=sz*.05; cu.font=bpy.data.fonts.load('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',check_existing=True); cu.materials.append(m); o=bpy.data.objects.new('t',cu); o.location=p; o.rotation_euler=rot; o.parent=par; S.collection.objects.link(o); return o
def pagoda(p,s=1):
    e=E(p=p); e.scale=(s,)*3; [box((0,0,.3+k*.6),(9-k*1.3,9-k*1.3,.6),BR[k],e) for k in range(3)]
    for i,(h,a) in enumerate(((2.3,4.3),(1.5,3.0))): z=1.8+i*3.4; box((0,0,z+1.1),(2*h,2*h,2.2),BR[i],e); box((0,-h-.05,z+.9),(1.1,.1,1.7),CARVE,e); box((0,-h-.10,z+.9),(.8,.1,1.5),DARK,e); frus(a+.05,a-.05,z+2.0,z+2.2,CARVE,e,.3); frus(a,(1.5 if i==0 else .1)+.1,z+2.15,z+3.7+.4*i,TILE[i],e,.3)
    cyl((0,0,8.9),.2,.03,1.3,GOLD,e,10); return e
def ship(p,s,n,rz):
    e=E(p=p); e.rotation_euler[2]=rz; e.scale=(s,)*3; v=[]; n_=14
    for i in range(n_+1): t=i/n_*2-1; w=1.15*(1-abs(t)**2.6)**.7+.02; h=1.5+.9*t**2; v+=[(t*5,-w,h),(t*4.5,-w*.75,.3),(t*4.3,0,-.5),(t*4.5,w*.75,.3),(t*5,w,h)]
    M(v,[(5*i+j,5*i+j+1,5*i+j+6,5*i+j+5) for i in range(n_) for j in range(4)]+[(5*i,5*i+5,5*i+9,5*i+4) for i in range(n_)],CARVE,e); box((0,0,1.35),(8.6,2.34,.14),GOLD,e)
    for x,H in ((-2.7,6),(.1,7.6),(2.8,6.2)):
        cyl((x,0,1),.10,.06,H,WOOD,e,8)
        for q,(z,w,h) in enumerate(((2.2,2.1,2.2),(4.7,1.6,1.7))):
            z=z*H/7; P=[(x+.15+.65*math.sin(math.pi*b/6),(a/6*2-1)*w*(1-.15*b/6),z+h*b/6) for b in range(7) for a in range(7)]; M(P,[(7*b+a,7*b+a+1,7*b+a+8,7*b+a+7) for b in range(6) for a in range(6)],CREAM,e,smooth=1)
    f,wv=cloth(n,(.1,0,8.0),1.15,e,rect=1,rz=math.pi); pole((-4.7,0,2.2),2.4,.05,e); g,wg=cloth(n,(-4.7,0,3.5),1.3,e,rect=1,rz=math.pi); return e,lambda t:(wv(t),wg(t))
def npflag(p,s,h,n='np',amp=1,ph=0,rz=0,**k): pole(p,h,.05*max(1,s*.55)); return cloth(n,(p[0]+.06*math.cos(rz),p[1]+.06*math.sin(rz),p[2]+h-1.47*s*k.get('sz',1)),s,amp=amp,ph=ph,rz=rz,**k)
def room():
    light((.62,.52,.42),(.35,.32,.34),(1,.86,.66),2.2,(50,0,-40),.5); box((0,0,-.1),(14,12,.2),WOOD); [box((x,0,.005),(.02,12,.01),DARK) for x in range(-6,7)]; box((0,3.6,2.5),(14,.2,5),mat((.55,.47,.34),.95)); box((-2.6,3.48,2.4),(2.1,.1,2.3),WOOD); box((-2.6,3.44,2.4),(1.85,.1,2.05),mat((.62,.80,.95),1,0,1.3)); [box((-2.6,3.38,2.4),s_,WOOD) for s_ in ((.07,.06,2.05),(1.85,.06,.07))]
    box((3.4,3.3,1.5),(1.6,.5,3),WOOD); random.seed(2); [box((2.75+.16*i,3.05,.75+.9*j),(.11,.25,.55+.1*random.random()),PF[random.randrange(5)]) for i in range(9) for j in range(3)]
    t=E(p=(.3,1.2,1.25)); t.rotation_euler=(.75,0,0); box((0,0,0),(2.9,2.0,.08),WALL[3],t); box((0,0,.05),(2.6,1.75,.02),CREAM,t); [cyl((x,1.2+y,0),.05,.05,1.1,WOOD) for x in (-.9,1.5) for y in (-.35,.45)]
    L=bpy.data.lights.new('l','AREA'); L.energy=70; L.color=(1,.78,.48); L.size=.5; o=bpy.data.objects.new('l',L); o.location=(1.3,1.0,3.3); o.rotation_euler=(V((.3,1.2,1.3))-o.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); cyl((1.3,1.0,3.3),.30,.08,.3,GOLD,None,16); cyl((1.3,1.0,3.5),.02,.02,2.0,BLK); return t
def town(z=0,seed=5):
    random.seed(seed)
    for a in range(11): q=-1.25+a*.25; R=random.uniform(30,36); house(math.sin(q)*R,math.cos(q)*R-2,random.uniform(7,9),7,random.uniform(7,11),-q)
def book(tx):
    light((.10,.07,.05),(.03,.03,.05),(1,.72,.42),1.0,(40,0,30),.6); box((0,0,-.2),(30,16,.4),WOOD); L=bpy.data.lights.new('l','AREA'); L.energy=480; L.color=(1,.78,.52); L.size=1.6; o=bpy.data.objects.new('l',L); o.location=(-3.5,1.5,5.5); o.rotation_euler=(V((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); box((0,0,.08),(6.6,4.4,.12),mat((.05,.10,.20)))
    def page(q,n): 
        e=E(p=(0,0,.30)); random.seed(q+3); box((q*1.58,0,0),(3.1,4.1,.02),PAPER,e); [box((q*1.58-(0 if (j+1)%5 else .4),1.6-j*.24,.0),(2.4 if (j+1)%5 else 1.6,.055,.026),INK,e) for j in range(n)]; return e
    [box((q*1.58,0,.21),(3.12,4.12,.16),PAPER) for q in (-1,1)]; page(-1,14); page(1,1); P=page(1,14); P.location.z=.33; f,w=cloth(tx,(.62,-1.75,.325),2.2,amp=0); f.rotation_euler=(-math.pi/2,0,0); K=E(p=(4.7,1.6,0)); cyl((0,0,0),.42,.10,1.2,GOLD,K,16); ball((0,0,1.35),(.16,.16,.34),mat((1,.5,.12),1,0,16),K); cyl((-4.6,1.4,0),.5,.55,1.0,WHITE,None,20); return P
def shot(k):
    W=1.25 if TALL else 1
    if k==0:
        dusk(); box((0,0,-3.2),(900,900,.1),GRN[1]); peak((30,230,-26),1.6,-1.45,280); ridge(130,24,HILL2,.16,1); [tree(x,60+abs(x)*.3,-3.2,2.2) for x in range(-60,61,9)]; f,w=npflag((-1.3,0,-3),3.1,9.3,'old'); m=f.data.materials[0]; im=[bpy.data.images.load(f'/home/user/blend/ftex/{n}.png') for n in ('old','old2')]; nd=[x for x in m.node_tree.nodes if x.type=='TEX_IMAGE'][0]
        def mv(u,t,f_): w(t); nd.image=im[1 if f_%18 in (11,12) else 0]; look((.2+.5*u,(-8.6 if TALL else -7.9)+2.2*u,3.0+.5*u),((.10 if TALL else -.5)+.3*u,0,3.7),33/(1.25 if TALL else 1))
    elif k==1:
        noon(); box((0,0,-.05),(600,600,.1),GRN[1]); ridge(150,20,HILL,.16,1); N_=['fr','jp','de','se','it','bd','nl','fi','ie','dk','ng','at']; F=[]
        for j in range(5):
            for i in range(-5,6):
                x,y=i*2.5+(j%2)*1.25,j*3.0
                if (i,j)==(0,1): continue
                pole((x,y,0),3.0,.04); F.append(cloth(N_[(i*5+j*7)%12],(x+.05,y,2.05),.95,rect=1,ph=i+j*2))
        g,wg=npflag((1.25,3,0),1.55,5.0); F.append((g,wg))
        def mv(u,t,f): [w(t) for _,w in F]; s=sm((t-3.2)/2.2); g.location.z=5.0-1.47*1.55; look(mix((-5.5+2*u,-8,2.9),(.5,-6.0,3.6),s),mix((0,4,2.3),(1.7,3,3.4),s),30)
    elif k==2:
        dawn(); box((0,0,-.05),(600,600,.1),BR[1]); ridge(130,30,HILL,.13,1); ridge(260,85,HILL2,.16,4,SNOW); pagoda((0,16,0),1.35); random.seed(8); [house(x,y,8,6,random.uniform(6,9),q) for x,y,q in ((-19,20,.5),(19,20,-.5),(-27,10,1),(28,9,-1),(-12,30,0),(13,31,0))]; F=[]
        for i,(x,y,n,s) in enumerate(((-5,6,'plain',2.1),(4.2,6,'plain',2.1),(-9,11,'ps',1.9),(8.4,11,'pm',1.9))): pole((x,y,0),6.2,.07); F.append(cloth(n,(x+.07,y,3.3-(.9 if n=='pm' else 0)),s,ph=i*1.7))
        C=[person((x,y,0),q,s=1.1) for x,y,q in ((-2,3,2.9),(-.8,3.6,3.2),(1.6,2.6,3.4),(3,4.4,2.8),(-3.6,5,3))]
        def mv(u,t,f): [w(t) for _,w in F]; [setattr(c_,'rotation_euler',(.12*max(0,math.sin(t*1.5+i)),0,c_.rotation_euler[2])) for i,c_ in enumerate(C)]; look((-5+7*u,-11+1.5*u,2.6+1.4*u),(0,10,5.0),30)
    elif k==3:
        light((.95,.78,.60),(.20,.38,.66),(1,.80,.58),3.6,(60,0,-50),.8); SE=field(lambda X,Y:fb(X*.10,Y*.16,51)*.5,-130,130,-40,220,200,lambda nz,z,q:([WATER],np.zeros(len(z),int)),smooth=1); ridge(200,14,HILL2,.2,5); Q=[ship((x,y,0),s,n,r_) for x,y,s,n,r_ in ((-6,10,1.1,'sea1',.15),(13,30,1.1,'sea2',.25),(-26,48,1.1,'sea2',.1),(36,70,1.2,'sea1',.2))]; P=[e.location.copy() for e,_ in Q]; o=clouds(10,160,230,40,1.6)
        def mv(u,t,f): o(t); [(w(t),setattr(e,'location',(p.x+t*.8,p.y+t*.1,.12*math.sin(t*1.5+i)+.1)),setattr(e,'rotation_euler',(.05*math.sin(t*1.2+i),.03*math.sin(t*1.5+i),e.rotation_euler[2]))) for i,((e,w),p) in enumerate(zip(Q,P))]; look((-11+6*u,-13,3.6+.8*u),(1+2*u,16,5.0),29)
    elif k in (4,25):
        noon() if k==4 else dawn(); h=lambda X,Y:np.maximum(0,15-.028*(X**2+(Y-14)**2)**.93)+fb(X*.05,Y*.05,33)*1.6; field(h,-90,90,-30,120,170,grpk); top=hz(0,14,h); peak((-20,230,-14),1.5,-1.45,300); [field(ever,-72,72,-72,72,130,pk,p,1.2,0,q) for p,q in (((110,240,-24),.4),((-150,250,-22),1.9))]; ridge(150,24,HILL,.14,1); random.seed(6); o=clouds(16,90,170,30,1.2)
        f,w=npflag((0,14,top-.3),3.4,9.0)
        for a in range(13):
            if k==25 and 2<a<11: continue
            q=-1.9+a*.32; x,y=math.sin(q)*26,14-math.cos(q)*13; hut(x,y,hz(x,y,h)-.15,1.1,random.uniform(-.3,.3))
        for a in range(40): x,y=random.uniform(-50,50),random.uniform(-6,60); abs(x)>7 and tree(x,y,hz(x,y,h)-.1,random.uniform(.9,1.5))
        C=[person((x,y,hz(x,y,h)),q,s=1.15) for x,y,q in ((-3,11,2.6),(-2,10,2.9),(2.4,10.4,3.4),(3.6,11.4,3.7))]
        def mv(u,t,f_): o(t); w(t); look((-15+14*u,-24+4*u,8+5*u) if k==4 else mix((7,-4,top+1.5),(-3,-13,top+5),sm(u)),(1,14,top+(2 if k==4 else 4.6)),27)
    elif k==5:
        dawn(); field(lambda X,Y:fb(X*.06,Y*.06,33)*.5,-90,90,-30,120,120,grpk); ridge(120,24,HILL,.14,1); ridge(240,80,HILL2,.16,4,SNOW); s=2.6; Z=1.9; a=E(); b=E(); pole((0,0,-.2),Z+1.0*s+.5,.07,a); fa,wa=cloth('ps',(.08,0,Z),s,a); pole((0,0,-.2),Z+1.36*s+.5,.07,b); fb_,wb=cloth('pm',(.08,0,Z),s,b); pa,pb=person((-.5,-.1,0),-.5,CL[0],par=a,s=1.2),person((-.5,-.1,0),-.5,CL[1],par=b,s=1.2); pb.location=(-.3,-.75,0); H_=[person((x,y,0),q,s=1.1) for x,y,q in ((-7,5,2.3),(-8.2,4.4,2.2),(7.5,5,-2.4),(8.6,4.2,-2.3),(6.6,6.3,-2.6))]
        def mv(u,t,f): q=sm((t-.8)/3.4); a.location=(-1.5-3.6*(1-q),0,0); b.location=(-1.5+3.9*(1-q),-.07,0); q<1 and (walk(pa,t),walk(pb,t)); wa(t); wb(t); wa(t) ; look((.2-1.0*u,-13.0+2.4*u,2.7),(.15,0,3.55),33)
    elif k==6:
        dusk(); g=lambda X,Y:(Y+4)*.34+fb(X*.06,Y*.06,31)*1.0; h=lambda X,Y:np.where(np.abs(Y)<1.7,1.5+fb(X*.06,Y*0,31),g(X,Y)); field(h,-80,80,-26,70,170,grpk); peak((-30,210,-10),1.25,-1.2,260); zz=hz(10,34,h); [box((10+x,34+y,zz),s_,STONE) for x,y,s_ in ((0,-5,(18,1,7.6)),(-9,0,(1,11,7.6)),(9,0,(1,11,7.6)))]; [box((1.5+i*1.9,29,zz+4.1),(1.1,1.02,.9),STONE2) for i in range(10)]; pg=pagoda((10,36,zz+1),.95); L=[]; F=[]
        for i in range(13):
            e=person((0,0,0),1.57,(PF[2],CL[2],CL[3])[i%3],s=1.15); L.append(e)
            if i in (2,6,10): cyl((.36,-.25,.5),.035,.03,3.6,WOOD,e,8); q=E(p=(.36,-.25,2.6),par=e); q.rotation_euler[2]=-1.57+math.pi; F.append(cloth(('plain','pm','ps')[(2,6,10).index(i)],(0,0,-.7 if i==6 else 0),1.35,q,ph=i))
            else: cyl((.36,-.25,.3),.03,.03,2.4,WOOD,e,6); cyl((.36,-.25,2.7),.07,.0,.35,STONE2,e,6)
        fl,wf=npflag((10,29.5,zz+3),2.4,7.5,'old2')
        def mv(u,t,f):
            wf(t); [w(t) for _,w in F]
            for i,e in enumerate(L): x=-9+i*1.9+t*.9; e.location=(x,0,hz(x,0,h)+.05*abs(math.sin(t*4+i))); walk(e,t+i*.7)
            look((-1+t*.9,-10.5,4.0+1.0*u),(4.5+t*.9,8,4.9),28)
    elif k==7:
        P=book('green')
        def mv(u,t,f): P.rotation_euler=(0,-math.pi*.995*sm((t-1.0)/1.4),0); q=sm((t-2.6)/3); look(mix((.4,-6.0,5.0),(1.5,-3.3,4.2),q),mix((.2,0,.1),(1.35,.05,.3),q),34)
    elif k==8:
        noon(); box((0,0,-.05),(600,600,.1),GRN[1]); ridge(130,26,HILL,.15,1); ridge(250,80,HILL2,.16,4,SNOW); town(); F=[npflag((-6.9,5,0),2.0,6.0,'old',ph=0,sx=1.5,sz=.8),npflag((-2.6,5,0),1.8,6.4,'old2',ph=2,sx=.72,sz=1.45),npflag((.6,5,0),1.7,5.6,'fat',ph=4,sx=1.1),npflag((4.6,5,0),1.9,6.1,'green',ph=5,sx=.95,sz=1.12)]; C=[person((x,y,0),q,s=1.15) for x,y,q in ((-5,2.5,2.8),(-1.2,2.2,3.1),(.2,2.6,3.5),(4,2,3.1),(5.4,2.6,3.6))]
        def mv(u,t,f): [w(t) for _,w in F]; [setattr(c_,'rotation_euler',(0,0,c_.rotation_euler[2]+.02*math.sin(t*2+i))) for i,c_ in enumerate(C)]; look((-3.5+4.5*u,-6.2,2.7),(-.7+.9*u,5,4.0),29)
    elif k in (9,24):
        t_=room(); b=E(p=(-.72,-.78,.065),par=t_); b.scale=(.36,)*3; D=Draw(b,0,.02); INKB=mat((.05,.10,.35),.6); P=person((.1,-.15,0),math.pi,mat((.16,.20,.28)),s=1.12) if k==9 else None
        if k==9: ball((.1,-.13,1.99),(.235,.235,.16),BLK2); [steps(D,j,.1+.28*j,.36+.28*j) for j in range(3)]; [[o.data.materials.__setitem__(0,INKB) for o in O] for _,_,_,O in D.L]; A=cyl((.42,-.32,1.35),.06,.05,.62,SKIN,None,10,(-1.1,0,-.3))
        else:
            f,w=cloth('np',(0,0,0),3,b,amp=0); f.rotation_euler=(-math.pi/2,0,0); box((1.5,-.2,.55),(.7,.7,.08),WOOD); [cyl((1.5+x,-.2+y,0),.035,.035,.55,WOOD) for x in (-.28,.28) for y in (-.28,.28)]; box((1.5,-.5,1.0),(.7,.06,.8),WOOD); random.seed(3)
            [ball((x*.13-.1,2.6+.05*math.sin(x),1.02),.07,(YEL,ORG)[x%2]) for x in range(-5,6)]; L2=E(p=(-1.3,.9,0)); cyl((0,0,0),.28,.28,.9,WOOD,L2,16); cyl((0,0,.9),.13,.10,.08,GOLD,L2,16); fl=ball((0,0,1.08),(.04,.04,.10),mat((1,.5,.12),1,0,16),L2); [ball((1.3+x*.18,-.2+.1*(x%2),.64),.06,(YEL,ORG,RED)[x%3]) for x in range(3)]
        def mv(u,t,f):
            if k==9: D.at(u); P.rotation_euler[2]=math.pi+.05*math.sin(t*1.3); A.rotation_euler=(-1.1+.12*math.sin(t*3),0,-.3+.25*math.sin(t*1.7)); look((-2.6+1.3*u,-3.0+.5*u,2.75),(.2,1.2,1.35),31)
            else: fl.scale=(.04,.04,.10+.03*math.sin(t*9)); look((.9+.7*u,-4.4+.8*u,2.9) if TALL else (-.9+1.0*u,-4.6+1.2*u,2.3),(.1,1.2,1.35),27 if TALL else 33)
    elif k==10:
        light((.98,.66,.42),(.16,.22,.50),(1,.76,.50),3.6,(56,0,-58)); n=24; o=clouds(50,28,90,-3,1.2,5)
        for i in range(n): box((0,i*.85,i*.42-2),(3.4,.9,4.4),STONE if i%2 else WHITE); i%2 and box((0,i*.85-.46,i*.42+.02),(3.4,.04,.30),REDC)
        zt=n*.42; box((0,n*.85+1.6,zt-2),(6,4,4.4),WHITE); f,w=npflag((-.6,n*.85+1.6,zt+.2),2.6,5.8); P=person((0,0,0),math.pi,mat((.16,.20,.28)),s=1.15); ball((0,.02,1.78),(.235,.235,.16),BLK2,P)
        for i in (0,5,11,17,23): text(str(i+1).translate(str.maketrans('0123456789','०१२३४५६७८९')),(-1.45,i*.85-.50,i*.42-.33),.5,YL)
        def mv(u,t,f_): w(t); o(t); q=sm(u*1.02)*(n-.5); i=int(q); s=sm((q-i)*1.6); y=(i+s)*.85; zc=(i+s)*.42+.2+.12*math.sin(math.pi*s); P.location=(.5,y,zc); walk(P,t); look((-6.5+2*u,y-9.0,zc+2.8),(0,y+4.5,zc+2.2+.9*u),27)
    elif k in (11,12,13,14,15):
        light((.80,.78,.74),(.30,.34,.44),(1,.92,.80),3.2,(38,0,-35),.8); R=E(); R.scale=(3,)*3; j=k-11; box((1.5,2,-.06),(7.4,6.4,.1),CREAM,R); [box((1.5,2+y*.5,-.008),(7.4,.006,.004),WALL[3],R) for y in range(-6,7)]; [box((1.5+x*.5,2,-.008),(.006,6.4,.004),WALL[3],R) for x in range(-7,8)]
        base=poly([(-.3,-.3),(3.5,-.3),(3.5,4.4),(-.3,4.4)],REDD,R,0); D=Draw(R,.02,.013); [steps(D,q,-9,-8) for q in range(min(j,2)) if j<4]; steps(D,j) if j<4 else None
        shp=M([(x,y,.008) for x,y in G.RED],[(0,1,2,4),(2,3,4)],REDC,R); mo=moon3(R,.016); su=sun3(R,.016); ed=None; PE=[climber((0,0,0),q,m,0,0,s=1.0) if 0 else person((0,0,0),q,m,s=1.0) for q,m in ((-.6,CL[0]),(.8,CL[3]))]
        BO=M([(x,y,.004) for x,y in G.BLUE],[(0,1,2,4),(2,3,4)],BLUC,R); BO.hide_render=j!=4; pos={0:((9.9,-1.6),(-1.6,6)),1:((9.9,9.5),(-1.6,11)),2:((9.5,12.5),(-1.5,8.2)),3:((9.4,5.2),(-1.5,3)),4:((9.9,8),(-1.7,6))}[j]
        def mv(u,t,f):
            j<4 and D.at(u); shp.hide_render=j<1 or (j==1 and u<.78); base.hide_render=False
            if j==1: z=sm((u-.78)/.14); shp.location.z=.05*math.sin(math.pi*z); base.scale=(1,1,1)
            base.hide_render=j>=2 or (j==1 and u>.80)
            mo.hide_viewport=su.hide_viewport=False; q=sm((u-.66)/.2) if j==2 else float(j>2); mo.scale=(max(.0001,q),)*3; mo.rotation_euler[2]=0; q=sm((u-.6)/.22) if j==3 else float(j>3); su.scale=(max(.0001,q),)*3; su.rotation_euler[2]=(1-q)*1.5
            if j==4: P_=G.off(G.RED,G.TN*max(.001,sm((u-.30)/.34))); [setattr(v,'co',(*p,.004)) for v,p in zip(BO.data.vertices,P_)]; BO.data.update()
            for i,(e,(x,y)) in enumerate(zip(PE,pos)): e.location=(x,y,0); e.rotation_euler=(.10*max(0,math.sin(t*1.6+i*2)),0,(-1.2 if i==0 else 1.2)+.1*math.sin(t+i))
            A_={0:((3.0+2*u,-6.6,10.4),(4.3,5.0,0)),1:((7.0-3*u,-5.4,11.4),(4.3,5.9,0)),2:((4.8-2.0*u,1.2,10.2),(3.2,8.2,0)),3:((1.2+2.6*u,-4.0,8.4),(3.2,3.6,0)),4:((8.0-4.5*u,-5.8,11.6),(4.3,5.9,0))}[j]; 
            if TALL: A_=(mix(A_[1],A_[0],1.55 if j in (2,3) else 1.28),A_[1])
            look(*A_,31 if j!=4 else 32)
        if j==4: Dx=Draw(R,.03,.016); Dx.ln(G.T,G.N,.04,.16,YL,1.6); Dx.dot(G.T,.02); Dx.dot(G.N,.16); mv0=mv; mv=lambda u,t,f:(mv0(u,t,f),Dx.at(u if u<.9 else 1))
    elif k==16:
        light((.10,.14,.34),(.02,.03,.10),(.75,.82,1),2.4,(40,0,-30),.9); stars(200); field(lambda X,Y:fb(X*.06,Y*.06,33)*.4,-90,90,-30,160,80,lambda nz,z,q:([HILL2],np.zeros(len(z),int))); s='१.२१९०१०३३७८२९४५२१८४५७००२४८६९९३०९८८५६६५९५०१२३३३३१९५६४५७३७१७०९५५९८१२६७३८९३'; f,w=npflag((-2.6,0,0),3.2,6.8); q=E(p=(1.7,.5,2.2)); O=[text(ch,(0,0,0),2.9,YL if i<6 else CY,q,(1.5708,0,-.0)) for i,ch in enumerate(s)]; D=E(p=(-2.55,-.2,6.8-1.47*3.2),par=None); k_=3.2/3; x1=max(p[0] for p in G.BLUE); y0,y1=min(p[1] for p in G.BLUE),max(p[1] for p in G.BLUE); [box(p,z_,YL,D) for p,z_ in (((-.45,0,(y0+y1)/2*k_),(.05,.05,(y1-y0)*k_)),((x1/2*k_,0,(y0-.3)*k_),((x1+.13)*k_,.05,.05)))]
        def mv(u,t,f_):
            w(t*.4)
            for i,o in enumerate(O): x=i*1.85-(.6 if i>1 else 0); o.location=(x*.96,max(0,x-15)*1.1,.22*math.sin(x*.35-t*1.5)); o.hide_render=i>1+75*max(0,(u-.28)/.72)**1.3
            s=sm((u-.3)/.7); look((.6+6.6*s,-10.2-1.6*s,3.9),(1.0+6.6*s,1,3.6),29)
    elif k==17:
        dawn(); box((0,0,-.05),(600,600,.1),GRN[1]); ridge(130,26,HILL,.15,1); peak((10,220,-16),1.4,-1.45,260); s=3.4; f,w=npflag((-2.2,0,0),s,7.3); z0=7.3-1.47*s; K=s/3; INKR=mat((.20,.005,.02),.6); FC=[]
        for cx,cy,r_ in ((G.T[0],G.T[1],G.rT2*.95),(*G.W,G.r1)):
            e=E(p=(-2.14+cx*K,-.16,z0+cy*K)); FC.append((e,e.location.copy())); r1=r_*K
            for q in (-1,1): ball((q*r1*.4,0,r1*.18),(r1*.19,.03,r1*.12),WH2,e); ball((q*r1*.4,-.03,r1*.18),(r1*.085,.03,r1*.085),INKR,e); [ball((q*r1*.4+math.cos(a)*r1*.27,-.01,r1*.24+math.sin(a)*r1*.17),r1*.04,INKR,e) for a in [.5+i*.19 for i in range(12)]]
            [ball((-r1*.08*i/5,-.02,r1*(.12-.3*i/5)),r1*.042,INKR,e) for i in range(6)]; [ball((math.cos(a)*r1*.34,-.01,-r1*.30+math.sin(a)*r1*.18),r1*.045,INKR,e) for a in [math.pi+i*math.pi/12 for i in range(13)]]
        def mv(u,t,f_):
            w(t*.25); nz=0
            for i,(e,p) in enumerate(FC): q=sm((t-2.0-i*.7)/2.6); e.location=p+V((.9*q+.3*math.sin(q*6),-1.6*q,4.6*q*q)); e.rotation_euler=(.2*q,0,.5*math.sin(q*5)); e.scale=(max(.0001,1-.75*q),)*3; e.hide_render=q>=1; [setattr(c_,'hide_render',q>=1) for c_ in e.children]
            look((.6-1.0*u,-10.4+1.4*u,4.6),(-.45,0,4.75),36)
    elif k in (18,22):
        noon() if k==18 else dusk(); box((0,0,-.05),(600,600,.1),BR[1] if k==18 else STONE2); ridge(130,30,HILL,.13,1); ridge(260,85,HILL2,.16,4,SNOW); town(); cyl((0,8,0),2.6,2.3,.5,STONE,None,32); cyl((0,8,.5),1.9,1.7,.4,STONE2,None,32); f,w=npflag((0,8,.9),3.0,9.6); zt=f.location.z; random.seed(4); C=[]
        for i in range(44): a=random.uniform(-2.6,-.55) if k==18 else -2.75+(i%15)*.18; R=random.uniform(5,9.5) if k==18 else 5.6+1.6*(i//15); x,y=math.cos(a)*R,8+math.sin(a)*R; C.append(person((x,y,0),math.atan2(x,y-8)+math.pi*0,s=1.1))
        [setattr(c_,'rotation_euler',(0,0,math.atan2(-(0-c_.location.x),-(8-c_.location.y))*-1+0)) for c_ in C]
        def mv(u,t,f_): q=sm((t-.6)/4.2) if k==18 else 1; f.location.z=3.0+(zt-3.0)*q; w(t); [setattr(c_,'location',(c_.location.x,c_.location.y,.06*abs(math.sin(t*3+i*1.3)) if k==18 else 0)) for i,c_ in enumerate(C)]; look((-7.5+4*u,-9.5,3.4+.8*u) if k==18 else (6.5-5*u,-10.5,5.0),(.3,8,4.9),27)
    elif k==19:
        dawn(); field(lambda X,Y:fb(X*.06,Y*.06,33)*.6,-90,90,-30,120,120,grpk); ridge(120,24,HILL,.14,1); peak((24,220,-12),1.4,-1.45,280); random.seed(9); BL_=[mat((.75,.02,.05)),mat((.88,.05,.12))]
        def rho(x,y,s):
            cyl((x,y,-.3),.28*s,.18*s,3.0*s,WOOD); [cyl((x,y,1.7*s),.11*s,.05*s,2.0*s,WOOD,None,8,(.8*math.sin(a),.8*math.cos(a),0)) for a in (0,1.6,3.1,4.7)]
            for _ in range(22): a,b,R=random.uniform(0,6.28),random.uniform(-.5,1.5),1.9*s; p=V((x+math.cos(a)*math.cos(b)*R,y+math.sin(a)*math.cos(b)*R,3.5*s+math.sin(b)*R*.75)); ball(p,random.uniform(.5,.75)*s,GRN[random.randrange(2)],sm=0); [ball(p+V((random.uniform(-.5,.5),random.uniform(-.75,-.3),random.uniform(-.2,.6)))*1.0,random.uniform(.13,.22)*s,BL_[random.randrange(2)],sm=0) for _ in range(5)]
        rho(-4.0,2,1.25); rho(7.6,9,1.2); rho(-12,14,1.3); rho(14,20,1.3); f,w=npflag((.4,2.5,-.2),2.7,6.6); PT=[(ball((0,0,0),(.07,.05,.02),BL_[i%2]),random.random(),random.random(),random.random()) for i in range(70)]
        def mv(u,t,f_): w(t); [(setattr(o,'location',(-7+12*((a+t*.07)%1),-2+6*b,6.5*(1-(q+t*.13)%1))),setattr(o,'rotation_euler',(t*3+a*6,t*2,0))) for o,a,b,q in PT]; look((-3.6+3.4*u,-9.5,2.9),(-.3+.6*u,3,4.0),30)
    elif k==20:
        ridge(170,50,HILL2,.2,5,SNOW); peak((0,210,-10),1.4,-1.45,320); field(lambda X,Y:fb(X*.05,Y*.05,33)*1.2,-90,90,-30,110,110,grpk); random.seed(3); [tree(x,y,0,1.3) for x,y in ((-18,26),(-23,34),(20,28),(26,36),(-30,40))]; [hut(x,y,.2,1.1,q) for x,y,q in ((-13,24,.3),(12,26,-.3))]; f,w=npflag((0,16,0),2.3,6.0); a=ball((0,0,0),12,mat((1,.55,.14),1,0,2)); b=E(); mm=mat((.9,.94,1),1,0,3); n_=40; 
        A_=ang((0,0),1,math.pi*1.0,math.pi*2.0,n_); B_=[(x*1.0,y*.45) for x,y in A_]; i_=E(par=b); strip(A_,B_,mm,i_,0); i_.rotation_euler=(1.5708,0,0); b.scale=(13,)*3; st0=set(S.objects); stars(160,320); ST=[o for o in S.objects if o not in st0]
        def mv(u,t,f_):
            w(t); d=sm((u-.38)/.3); [setattr(o,'hide_render',d<.5+.4*(i%7)/7) for i,o in enumerate(ST)]; light(mix((1,.58,.36),(.10,.14,.30),d),mix((.20,.30,.62),(.015,.03,.10),d),mix((1,.66,.40),(.55,.68,1),d),4.0-2.9*d,(62,0,-50),.8); q=-.2+1.7*u; a.location=(-95+70*u,300,128-165*u+20); b.location=(66,300,10+112*sm((u-.25)/.6)); look((-2+3*u,-16,2.6),(0,40,15),27)
    elif k==21:
        noon(); box((0,0,-.05),(600,600,.1),mat((.45,.12,.06),.9)); box((0,16,0),(70,18,.06),GRN[0]); [box((x*4.2-21,y,.02),(.10,16,.02),WHITE) for x in range(11) for y in (-4,)]; random.seed(4); N_=['fr','jp','de','se','it','nl']
        for r_ in range(7): box((0,34+r_*1.6,1+r_*1.0),(74,1.6,2+r_*0),STONE2); [ball((x*1.15+random.uniform(-.2,.2),33.6+r_*1.6,2.7+r_),(.33,.3,.5),random.choice(CL+PF),sm=0) for x in range(-30,31)]
        F=[]; [(pole((x,8,0),7.2,.07),F.append(cloth(n_,(x+.07,8,5.3),1.9,rect=1,ph=i))) for i,(x,n_) in enumerate(zip((-10.6,-7.1,-3.6,3.5,7.0,10.5),N_))]; f,w=npflag((-.1,8,0),1.55,7.2); bk=box((0,0,0),(1,.02,1),WH2)
        def mv(u,t,f_): [q(t) for _,q in F]; s=sm((t-4.6)/1.6); w(t*.9*s); f.location.y=7.9; bk.scale=(2.9*(1-s)+.0001,.02,2.6); bk.location=(-.03+1.45*(1-s),8.28,5.95); bk.hide_render=s>.99; look((-4+4.5*u,-7.5+1.5*u,2.7),(.4,8,5.4),29)
    elif k==23:
        noon(); box((0,0,-.05),(900,900,.1),GRN[1]); ridge(300,40,HILL,.14,1); ridge(420,130,HILL2,.2,5,SNOW); random.seed(7); K=26; step=.42
        from mathutils.geometry import intersect_point_tri_2d as ip
        gx,gy=np.meshgrid(np.arange(-.14*K,3.5*K,step),np.arange(-.14*K,4.4*K,step)); X=gx.ravel()/K; Y=gy.ravel()/K
        def inside(P,X,Y):
            r_=np.zeros(len(X),bool); n_=len(P)
            for i in range(n_): (x0,y0),(x1,y1)=P[i],P[(i+1)%n_]; q=(y0>Y)!=(y1>Y); r_^=q&(X<(x1-x0)*(Y-y0)/((y1-y0) or 1e-9)+x0)
            return r_
        R0,B0=inside(G.RED,X,Y),inside(G.BLUE,X,Y); hyp=np.hypot; md=((hyp(X-G.M[0],Y-G.M[1])<G.rM)&(Y<G.M[1])&(hyp(X-G.L[0],Y-G.L[1])>G.rL))|inside(ray(G.T,G.rT,G.rT2,8,-math.pi/2,math.pi/2),X,Y)|(hyp(X-G.T[0],Y-G.T[1])<G.rT2)|inside(ray(G.W,G.r2,G.r1,12,math.pi/12,math.pi*25/12)[:-1],X,Y)
        ix=np.where(md,2,np.where(R0,0,1))[B0]; px,py=(X[B0]-1.5)*K,(Y[B0]-2)*K; n_=len(px); rng=np.random.RandomState(1); px+=rng.uniform(-.07,.07,n_); py+=rng.uniform(-.07,.07,n_); CU=np.array(CV)*np.array([.30,.24,1.0]); CD=np.array(CV)*np.array([.40,.40,.04]); off_=np.concatenate([CU+[0,0,.6],CD+[0,0,0]]); ord_=(px*.4+py)/(2*K); ph_=rng.uniform(0,6,n_); print('people',n_)
        fa=np.array(CF); Fq=np.concatenate([fa,fa+8]); al=(Fq[None]+np.arange(n_)[:,None,None]*16).reshape(-1,4); me=bpy.data.meshes.new('p'); V0=(off_[None]+np.stack([px,py,px*0],-1)[:,None]).reshape(-1,3); me.from_pydata(V0.tolist(),[],al.tolist()); [me.materials.append(m) for m in (REDC,BLUC,WH2,CL[4],CL[5],BLK2)]; mi=np.repeat(ix[:,None],12,1); mi[:,:6]=rng.randint(3,6,n_)[:,None]; me.polygons.foreach_set('material_index',mi.ravel().astype(np.int32)); o=bpy.data.objects.new('p',me); S.collection.objects.link(o)
        for a in range(60): q=a/60*6.283; R=random.uniform(125,170); x,y=math.cos(q)*R,math.sin(q)*R; house(x,y,random.uniform(10,14),10,random.uniform(8,18),q+1.57)
        for a in range(90): q=random.uniform(0,6.283); R=random.uniform(88,112); tree(math.cos(q)*R,math.sin(q)*R,0,random.uniform(2,3))
        def mv(u,t,f_):
            q=np.clip((t-1.0)/2.6-(ord_+.9)*.55,0,1)*3; q=np.clip(q,0,1); z=.75+.75*q+.07*np.sin(t*5+ph_)*q; A_=V0.reshape(n_,16,3).copy(); A_[:,8:,2]=off_[8:,2][None]+z[:,None]; cs=(q*2-1)[:,None]; A_[:,8:,0]=px[:,None]+off_[8:,0][None]*np.clip(.15+q[:,None],0,1); me.vertices.foreach_set('co',A_.ravel().astype(np.float32)); me.update(); s=sm(u*1.1); look(mix((-20,-66,7),(0,-52,118),s),mix((0,-20,3),(3,3,0),s),30)
    elif k==26:
        dawn(); box((0,0,-.05),(600,600,.1),BR[1]); ridge(130,30,HILL,.13,1); town(); R=E(p=(-1.9,-.6,.06)); R.scale=(1.15,)*3; box((1.5,2,-.03),(4.4,5.2,.04),CREAM,R); D=Draw(R,.02,.022); [steps(D,0,0,.22),steps(D,1,.18,.5)]; D.L=[x for x in D.L]; KB=mat((.02,.06,.35),.6); [[o.data.materials.__setitem__(0,KB) for o in O] for _,_,_,O in D.L]; shp=M([(x,y,.006) for x,y in G.RED],[(0,1,2,4),(2,3,4)],REDC,R); mo,su=moon3(R,.012),sun3(R,.012); C=[person((x,y,0),q,m,s=.95) for x,y,q,m in ((-3.3,1.2,1.2,CL[0]),(3.5,1.0,-1.3,CL[3]),(3.3,3.2,-1.7,PF[3]),(-3.2,3.4,1.7,CL[1]))]; W2=mat((1,1,1),.8)
        def mv(u,t,f): D.at(u); q=sm((u-.5)/.14); shp.scale=(max(.0001,q),max(.0001,q),1); [setattr(e,'scale',(max(.0001,sm((u-a)/.12)),)*3) for e,a in ((mo,.62),(su,.7))]; [setattr(c_,'rotation_euler',(.14+.10*math.sin(t*2+i*1.7),0,c_.rotation_euler[2])) for i,c_ in enumerate(C)]; P_=((1.2-2.4*u,-5.6,5.4),(0,1.5,.5)); P_=(mix(P_[1],P_[0],1.3),P_[1]) if TALL else P_; look(*P_,32)
    return mv
SF=f'flag_{SH}'+('t' if TALL else ''); mv=shot(SH); T_=(json_:=__import__('json')).load(open('/home/user/blend/flag_len.json'))['t' if TALL else 'w'].get(str(SH),8); N=int(T_*FPS)+1; os.makedirs(f'/home/user/blend/out/{SF}',exist_ok=True); fs=[int(float(x)*(N-1)) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
for f in fs:
    p=f'/home/user/blend/out/{SF}/{f:04d}.jpg'
    if len(sys.argv)<5 and os.path.exists(p): continue
    q=time.time(); mv(f/(N-1),f/FPS,f); r.filepath=p; bpy.ops.render.render(write_still=True); print('shot',SH,f,'of',N,round(time.time()-q,1),flush=True)

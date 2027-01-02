# Nyatapola (Bhaktapur) as a stylised 3D story, own model. bpyenv python nyata.py <shot> <percent> <samples> [u,u,..]   -> out/nyata_<shot>/NNNN.jpg (12.5 frames a second)
import bpy,sys,math,random,os,time
from mathutils import Vector as V, noise
SH,PCT,SM=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); LEN=__import__('json').load(open('/home/user/blend/nyata_len.json')); BASE=[6.6,8.2,8.6,6.4,8.8,10.4,8.6,5.6]; FPS=12.5; random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=SM; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.transmission_bounces=0; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
r.resolution_x,r.resolution_y,r.resolution_percentage=1080,1920,PCT; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; r.use_persistent_data=True; S.view_settings.view_transform='Standard'
def mat(c,ro=.75,me=0,em=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em; return m
BR=[mat((.42+d,.105+d*.4,.045+d*.2)) for d in (0,.05,.1,-.05)]; TILE=[mat((.36,.075,.035)),mat((.29,.058,.03))]; WOOD=mat((.085,.032,.014)); CARVE=mat((.20,.085,.03)); GOLD=mat((1,.58,.10),.22,1,.12); STONE=mat((.36,.33,.29)); STONE2=mat((.25,.23,.21)); DARK=mat((.012,.008,.006)); RED=mat((.6,.03,.03)); WHITE=mat((.85,.82,.76)); SKIN=mat((.42,.2,.095)); CL=[mat(x) for x in ((.08,.18,.42),(.55,.12,.05),(.1,.32,.18),(.62,.42,.08),(.5,.46,.4),(.3,.08,.25))]; GREEN=[mat((.05,.17,.045)),mat((.09,.24,.05))]; HILL=mat((.075,.15,.11),1); HILL2=mat((.16,.24,.30),1); SNOW=mat((.72,.80,.92),.9); DUST=mat((.62,.47,.33),1); GRD=mat((.33,.115,.06),.9); LINE=mat((.23,.075,.04),.9)
_n=DUST.node_tree.nodes; _l=DUST.node_tree.links; _w=_n.new('ShaderNodeLayerWeight'); _w.inputs[0].default_value=.35; _p=_n.new('ShaderNodeMath'); _p.operation='POWER'; _p.inputs[1].default_value=.45; _t=_n.new('ShaderNodeBsdfTransparent'); _d=_n.new('ShaderNodeBsdfDiffuse'); _d.inputs[0].default_value=(.80,.62,.45,1); _x=_n.new('ShaderNodeMixShader'); _q=_n.new('ShaderNodeMath'); _q.operation='MULTIPLY_ADD'; _q.inputs[1].default_value=.5; _q.inputs[2].default_value=.5; _l.new(_w.outputs['Facing'],_p.inputs[0]); _l.new(_p.outputs[0],_q.inputs[0]); _l.new(_q.outputs[0],_x.inputs[0]); _l.new(_d.outputs[0],_x.inputs[1]); _l.new(_t.outputs[0],_x.inputs[2]); _l.new(_x.outputs[0],_n['Material Output'].inputs[0]); c.transparent_max_bounces=24   # dust: solid in the middle, see-through at the edge
def E(n='e',p=(0,0,0),par=None): o=bpy.data.objects.new(n,None); o.location=p; o.parent=par; S.collection.objects.link(o); return o
def M(v,f,m,par=None,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),smooth=0):
    d=bpy.data.meshes.new('x'); d.from_pydata(v,[],f); d.materials.append(m)
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    o=bpy.data.objects.new('x',d); o.location=loc; o.rotation_euler=rot; o.scale=sc; o.parent=par; S.collection.objects.link(o); return o
CV=[(x,y,z) for z in (-.5,.5) for x,y in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]; CF=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(p,s,m,par=None,rot=(0,0,0)): return M(CV,CF,m,par,p,rot,s)
def frus(h0,h1,z0,z1,m,par=None,lift=0):   # square frustum; lift raises the corners of the lower edge (the pagoda curve)
    n=6; v=[]; 
    for h,z,l in ((h0,z0,lift),(h1,z1,0)):
        for k in range(4):
            for i in range(n): t=-1+2*i/n; a=((t,-1),(1,t),(-t,1),(-1,-t))[k]; v.append((a[0]*h,a[1]*h,z+l*abs(t)**4))
    N=4*n; return M(v,[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]+[tuple(range(N,2*N)),tuple(range(N-1,-1,-1))],m,par)
def cyl(p,r0,r1,h,m,par=None,n=10,rot=(0,0,0),sm=0): v=[(math.cos(i/n*math.tau)*q,math.sin(i/n*math.tau)*q,z) for q,z in ((r0,0),(r1,h)) for i in range(n)]; return M(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))],m,par,p,rot,smooth=0 if n<20 else 1)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); _i=bpy.context.object; IV=[tuple(v.co) for v in _i.data.vertices]; IF=[tuple(p.vertices) for p in _i.data.polygons]; bpy.data.objects.remove(_i)
def ball(p,s,m,par=None,rot=(0,0,0),sm=1): s=s if isinstance(s,tuple) else (s,)*3; return M(IV,IF,m,par,p,rot,s,sm)
# ---------- the temple: P = parts in building order, each an empty at its resting place
HW=[14.5,12.5,10.5,8.5,6.5]; T=E('temple'); P=[]
for i,h in enumerate(HW):
    e=E(par=T); P.append(e)
    for k in range(7): box((0,0,2*i+k*.27+.135),(2*h-(k%2)*.12,2*h-(k%2)*.12,.262),BR[(k*3+i)%4],e)
    box((0,0,2*i+1.95),(2*h+.35,2*h+.35,.14),STONE,e)
st=E(par=T); P.insert(5,st)
for k in range(30): z=(k+1)/3; box((0,-16.5+k/3+.25+1.2,z/2),(3.4,.36+2.4,z),STONE if k%2 else STONE2,st)
for x in (-2.15,2.15):
    for i,h in enumerate(HW): box((x,-h-.35,i+1-.1),(.95,2.1,2*i+2),BR[i%4],st); box((x,-h-.35,2*i+1.98),(1.15,2.3,.2),STONE,st)
def beast(kind,p,face,par):
    g=E(p=p,par=par); s=STONE
    if kind=='man' or kind=='god':
        w=kind=='man'; cyl((0,0,0),.50,.36,.75,s,g,24); cyl((0,0,.72),.40,.40,.14,STONE2,g,24); ball((0,0,1.12),(.44 if w else .33,.27,.42),s,g); cyl((0,-.01,1.40),.13,.13,.18,s,g,12); ball((0,-.03,1.74),(.235,.24,.27),s,g)
        for q in (-1,1):
            ball((q*.09,-.25,1.78),.035,DARK,g); ball((q*.095,-.25,1.86),(.075,.03,.018),STONE2,g,(0,q*.15,0)); ball((q*.25,-.02,1.72),(.05,.06,.10),s,g); ball((q*.50,-.02,1.30),(.16,.16,.19),s,g); ball((q*.55,-.10,1.02),(.12,.13,.30),s,g,(-.4,0,0)); ball((q*.50,-.33,.88),.12,s,g); cyl((q*.55,-.06,1.12),.135,.135,.07,STONE2,g,12,(-.4,0,0))
            if w: ball((q*.09,-.255,1.635),(.10,.04,.03),STONE2,g,(0,q*.35,0))
        ball((0,-.27,1.71),(.035,.05,.06),s,g)
        if w: cyl((0,0,1.93),.17,.13,.10,STONE2,g,16); ball((0,.02,2.08),.12,STONE2,g); cyl((.52,-.42,.05),.06,.13,1.45,STONE2,g,12); cyl((-.52,-.38,.80),.36,.33,.07,STONE2,g,20,(1.45,0,0))
        else: cyl((0,0,1.90),.27,.30,.16,STONE2,g,20); [cyl((math.sin(a)*.24,-math.cos(a)*.24,2.04),.075,.01,.26,s,g,6) for a in (-1.6,-.8,0,.8,1.6)]
    elif kind=='ele':
        ball((0,.25,1.0),(.52,.85,.60),s,g); ball((0,-.62,1.35),(.38,.40,.42),s,g)
        for q in (-1,1): ball((q*.42,-.5,1.3),(.10,.28,.38),s,g); cyl((q*.16,-.9,1.1),.05,.02,.45,WHITE,g,6,(1.9,0,0)); [cyl((q*.28,y,0),.19,.17,.7,s,g,8) for y in (-.25,.72)]
        for k in range(5): ball((0,-1.0-.05*k,1.2-.2*k),.15-.015*k,s,g)
    else:
        ball((0,.3,.7),(.36,.55,.45),s,g,(.5,0,0)); ball((0,-.15,1.05),(.37,.36,.55),s,g); ball((0,-.32,1.62),(.36,.34,.36),s,g)
        for k in range(9): a=k/9*math.tau; ball((math.cos(a)*.36,-.12,1.6+math.sin(a)*.36),.14,STONE2,g)
        if kind=='gri':
            cyl((0,-.6,1.6),.16,.02,.38,GOLD,g,6,(1.9,0,0))
            for q in (-1,1): box((q*.42,.25,1.35),(.08,.75,.8),STONE2,g,(.5,0,q*.3))
        else: ball((0,-.62,1.5),(.2,.16,.15),s,g)
        for q in (-1,1): cyl((q*.2,-.42,0),.12,.11,.85,s,g,8); ball((q*.2,-.52,.08),(.14,.2,.09),s,g)
    g.rotation_euler[2]=face; return g
gd=E(par=T); P.insert(6,gd)
for i,k in enumerate(('man','ele','lion','gri','god')):
    for x in (-2.15,2.15): beast(k,(x,-HW[i]-.45,2*i+2.08),0,gd)
CO=[4.0,3.35,2.7,2.05,1.4]; EA=[7.9,6.75,5.6,4.4,3.15]; Z0=10; LH=4.15; top=None
for i in range(5):
    e=E(par=T); P.append(e); z=Z0+i*LH; h=CO[i]; bh=2.5 if i else 3.0
    for k in range(6): box((0,0,z+bh*(k+.5)/6),(2*h-(k%2)*.07,2*h-(k%2)*.07,bh/6*.97),BR[(k+i)%4],e)
    for a in range(4):
        q=E(par=e); q.rotation_euler[2]=a*math.pi/2; w=h*(.62 if i else .5); wh=bh*.62
        box((0,-h-.05,z+wh/2+.25),(w+.5,.14,wh+.3),CARVE,q); box((0,-h-.13,z+wh/2+.25),(w*.78,.06,wh*.86),DARK,q)
        for x in range(-2,3): box((x*w*.17,-h-.17,z+wh/2+.25),(.06,.05,wh*.86),GOLD if i==0 and x==0 else CARVE,q)
        n=5 if i<3 else 3
        for j in range(n):   # carved struts that carry the roof
            x=(j/(n-1)*2-1)*h*.96; y0,y1=-h,-(EA[i]-.75); za,zb=z+bh-1.25,z+bh+.12; L=math.hypot(y1-y0,zb-za); box((x*(1+(EA[i]/h-1)*.3),(y0+y1)/2,(za+zb)/2),(.2,L,.2),CARVE if j%2 else WOOD,q,(-math.atan2(zb-za,abs(y1-y0)),0,0))
        if i==0:
            for j in range(6): x=-5.4+j*2.16; cyl((x,-5.4,z),.17,.14,bh-.2,WOOD,q,8); box((x,-5.4,z+bh-.45),(.9,.24,.22),CARVE,q)
            box((0,-5.4,z+bh-.2),(11.2,.3,.25),WOOD,q)
    hi=(CO[i+1] if i<4 else .25)+.12; ze=z+bh-.05; zt=z+LH+.08 if i<4 else z+LH+.9; n=9
    frus(EA[i]+.05,EA[i]-.05,ze-.16,ze+.02,GOLD if i==4 else CARVE,e,.42)
    for k in range(n): a,b=k/n,(k+1.25)/n; f=lambda t:EA[i]+(hi-EA[i])*t; g=lambda t:ze+(zt-ze)*(t*.78+.22*t*t); frus(f(a),f(min(1,b)),g(a),g(min(1,b))+.09,TILE[k%2],e,.42*(1-a)**2)
    for a in range(4):
        q=E(par=e); q.rotation_euler[2]=a*math.pi/2; L=V((EA[i],EA[i],ze+.42)); K=V((hi,hi,zt)); d=K-L; o=cyl(L,.13,.10,d.length,TILE[1],q,6); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); ball(L+V((.1,.1,.12)),(.2,.2,.26),GOLD,q)
        for j in range(9): x=(j/8*2-1)*EA[i]*.9; cyl((x,-EA[i],ze-.44),.09,.04,.18,GOLD,q,6)
pz=Z0+5*LH+.8; e=E(par=T); P.append(e); cyl((0,0,pz),.5,.38,.4,GOLD,e,12); ball((0,0,pz+.75),(.5,.5,.45),GOLD,e); cyl((0,0,pz+1.1),.25,.03,1.7,GOLD,e,10)
# ---------- town, hills, mountains
WALL=[BR[0],BR[3],mat((.50,.30,.16)),mat((.58,.42,.27)),mat((.36,.17,.09))]
def house(x,y,w,d,h,rz=0):
    e=E(p=(x,y,0),par=TOWN); e.rotation_euler[2]=rz; k=random.randrange(4); box((0,0,h/2),(w,d,h),random.choice(WALL),e); fl=int(h/2.6)
    for f in range(fl):
        z=(f+.5)*h/fl; box((0,0,z+h/fl/2),(w+.15,d+.15,.12),WOOD,e)
        for a,(L,D) in enumerate(((w,d),(d,w),(w,d),(d,w))):
            q=E(par=e); q.rotation_euler[2]=a*math.pi/2; n=max(2,int(L/2))
            for j in range(n): X=(j+.5)/n*L-L/2; box((X,-D/2-.04,z),(.85,.12,1.2),CARVE,q); box((X,-D/2-.09,z),(.55,.08,.9),DARK,q)
    v=[(-w/2-.8,-d/2-.8,h),(w/2+.8,-d/2-.8,h),(w/2+.8,d/2+.8,h),(-w/2-.8,d/2+.8,h),(-w/2-.8,0,h+d*.36),(w/2+.8,0,h+d*.36)]; M(v,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],TILE[k%2],e); return e
TOWN=E('town'); HS=[]
for x,y,w,d,h,q in ((-27,4,9,7,9,1.57),(-28,-7,9,7,8,1.6),(27,2,9,7,10,-1.57),(28,-9,9,7,8,-1.55),(-20,25,9,7,9,0),(-9,27,10,7,11,0),(3,28,10,7,9,0),(14,27,9,7,10.5,0),(24,22,9,7,9,-.6),(-30,16,9,7,10,1.2),(-29,-19,9,7,9,1.5),(30,-21,9,7,10,-1.5)): HS.append(house(x,y,w,d,h,q))
for k in range(46): a=random.uniform(.15,math.pi-.15); R=random.uniform(40,75); HS.append(house(math.cos(a)*R,math.sin(a)*R,random.uniform(7,11),7,random.uniform(6,11),random.uniform(0,3)))
box((0,0,-.5),(400,400,1),GRD)
for k in range(-14,15): box((k*2.6,-14,.004),(.09,60,.02),LINE); box((0,-14+k*2.6,.004),(75,.09,.012),LINE)
def ridge(R,h,m,fr,seed,snow=None):
    n=110; v=[]; f=[]
    for i in range(n+1):
        a=-.35+i/n*(math.pi+.7); q=.55+.45*noise.fractal(V((i*fr,seed,0)),1,2,5)+.25*abs(noise.noise(V((i*fr*2.3,seed+9,0)))); H=max(.1,q)*h; v+=[(math.cos(a)*R,math.sin(a)*R,-2),(math.cos(a)*(R+h*.25),math.sin(a)*(R+h*.25),H*.55+noise.noise(V((i*.9,seed,3)))*h*.06),(math.cos(a)*(R+h*.5),math.sin(a)*(R+h*.5),H)]
    for i in range(n): a=i*3; f+=[(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]
    o=M(v,f,m)
    if snow: o.data.materials.append(snow); [setattr(p,'material_index',1) for p in o.data.polygons if p.index%2]
ridge(130,26,HILL,.13,1); ridge(230,55,HILL2,.16,4); ridge(380,150,HILL2,.24,7,SNOW)
for k in range(60):
    a=random.uniform(0,math.pi); R=random.uniform(48,115); x,y=math.cos(a)*R,math.sin(a)*R; z=random.uniform(3,6); cyl((x,y,0),.35,.25,z,WOOD); [ball((x+random.uniform(-1.2,1.2),y+random.uniform(-1.2,1.2),z+q*1.3),random.uniform(1.5,2.4),GREEN[k%2],sm=0) for q in range(2)]
def person(p,rz=0,m=None,king=0,bricks=0,par=None,s=1):
    g=E(p=p,par=par); g.rotation_euler[2]=rz; g.scale=(s,)*3; m=m or random.choice(CL); g['a']=1
    cyl((0,0,.12),.40 if king else .33,.21,.95,m,g,28); ball((0,0,1.16),(.27,.20,.30),m,g); cyl((0,0,.82),.285,.27,.12,GOLD if king else WHITE,g,28); ball((0,0,1.66),(.205,.21,.235),SKIN,g); cyl((0,0,1.36),.075,.075,.15,SKIN,g,8)
    for q in (-1,1):
        ball((q*.085,-.185,1.69),.026,DARK,g); ball((q*.09,-.185,1.775),(.052,.02,.013),DARK,g,(0,q*.22,0)); f=ball((q*.13,-.05,.07),(.09,.17,.08),SKIN,g); f.name='foot%d'%q
        up=bricks and q==1; ball((q*.33,-.02 if not up else -.12,1.12 if not up else 1.42),(.075,.085,.28),m,g,(0,q*-.25 if not up else .35,0) if not up else (.5,.25,0)); ball((q*.39,-.05 if not up else -.24,.83 if not up else 1.64),.075,SKIN,g)
    ball((0,-.21,1.64),(.03,.04,.045),SKIN,g); [ball((q*.045,-.197,1.572+.008*abs(q)),(.034,.015,.011),RED,g,(0,-q*.45,0)) for q in (-1,0,1)]
    if king: cyl((0,0,1.79),.225,.24,.13,GOLD,g,24); cyl((0,0,1.9),.2,.05,.3,RED,g,24); ball((0,0,2.24),.06,GOLD,g); cyl((0,0,1.22),.27,.16,.14,GOLD,g,24); ball((0,.13,1.12),(.36,.12,.42),RED,g)
    else: cyl((0,0,1.79),.215,.17,.14,random.choice(CL),g,10)
    if bricks: [box((.36,.02,1.80+.13*j),(.24,.46,.12),BR[j],g,(0,0,.06*(j-1))) for j in range(bricks)]
    return g
# ---------- light
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); cr=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sx.inputs[0]); l.new(sx.outputs[2],cr.inputs[0]); l.new(cr.outputs[0],n['Background'].inputs[0]); CR=cr.color_ramp.elements; CR[0].position=0; CR[1].position=.55
sd=bpy.data.lights.new('s','SUN'); sd.angle=.03; sun=bpy.data.objects.new('s',sd); S.collection.objects.link(sun)
def light(h0,h1,col,p,rot,bg=.75): CR[0].color=(*h0,1); CR[1].color=(*h1,1); sd.color=col; sd.energy=p; sun.rotation_euler=[math.radians(x) for x in rot]; n['Background'].inputs[1].default_value=bg
day=lambda: light((.98,.72,.48),(.16,.40,.80),(1,.82,.60),3.6,(52,0,-38)); morn=lambda: light((1,.62,.40),(.30,.42,.72),(1,.70,.45),3.4,(66,0,-52)); storm=lambda: light((.86,.56,.34),(.24,.24,.32),(1,.70,.45),3.0,(56,0,-42),.7)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; WH=os.environ.get('WH'); r.resolution_x,r.resolution_y=map(int,(WH or '1080x1920').split('x')); cam.data.clip_end=1500; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36
def look(p,t,lens=30,sh=0,f=0):
    j=V([noise.noise(V((f*.9,k*7.1,2)))*sh for k in range(3)]); cam.data.lens=lens; cam.location=V(p)+j; cam.rotation_euler=(V(t)+j*.4-V(p)).to_track_quat('-Z','Y').to_euler()
sm=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x))); mix=lambda a,b,t:V(a)*(1-t)+V(b)*t
def drop(x):   # 0..1: falls in and settles with one small bounce
    x=max(0,min(1,x)); return (x/.62)**2 if x<.62 else 1-.09*math.sin((x-.62)/.38*math.pi)*(1-x)*2.6
PUFF=[]
def puff(p,t0,s=1):
  for z in range(4):
    a=[random.gauss(0,.55)*s for _ in 'xyz']; p2=(p[0]+a[0],p[1]+a[1],max(.1,p[2]+a[2]*.5)); PUFF.append((ball(p2,.01,DUST,sm=1),V(p2),t0+random.uniform(0,.3),s*random.uniform(.5,.95),V((random.uniform(-1,1),random.uniform(-1,.4),random.uniform(.2,.8)))))
def puffs(t):
    for o,p,t0,s,d in PUFF: q=(t-t0)/1.5; k=max(.001,math.sin(math.pi*max(0,min(1,q)))**.6)*s if 0<q<1 else .001; o.scale=(k,k,k*.7); o.location=p+d*s*2.2*max(0,q)
def crowd(n,seed=1,stairs=1):
    random.seed(seed); C=[]
    for k in range(n):
        x=random.uniform(-14,14); y=random.uniform(-33,-18)
        if abs(x)>2: C.append(person((x,y,0),random.uniform(0,6.28),s=1.05))
    if stairs:
        for k in range(7): z=1+k*1.25; C.append(person((random.uniform(-1.1,1.1),-15.3+z-.05,z+.34),math.pi if k%3 else 0,s=.95))
    return C
def walk(g,t,sp=8):
    for o in g.children:
        if o.name.startswith('foot'): q=1 if o.name[4]=='1' else -1; a=math.sin(t*sp)*q; o.location.y=-.05-a*.2; o.location.z=.07+max(0,math.cos(t*sp)*q)*.1
def shot(k):
    if k==0:
        storm(); [puff((random.uniform(-26,26),random.uniform(-19,16),random.uniform(.3,1.5)),random.uniform(0,4.5),random.uniform(1.2,2.6)) for _ in range(60)]
        def mv(u,t,f):
            q=1-sm((u-.55)/.3); T.rotation_euler=(.006*q*math.sin(t*23),.007*q*math.sin(t*19+1),0); [setattr(h,'rotation_euler',(.02*q*math.sin(t*21+i),.02*q*math.sin(t*17+i*2),h.rotation_euler[2])) for i,h in enumerate(HS)]; puffs(t); look(mix((-20,-45,4),(-9,-49,7),sm(u)),(0,0,15.5),30,.9*q,f)
    elif k==1:
        morn(); T.hide_render=True; [setattr(o,'hide_render',True) for o in T.children_recursive]; box((0,0,.15),(27,27,.3),STONE2); [box((random.uniform(-9,9),random.uniform(-3,9),.5+.24*(j%4)),(.9,.5,.22),BR[j%4],rot=(0,0,random.uniform(-.1,.1))) for j in range(160)]
        K=person((0,0,0),0,CL[3],1,3,s=1.2); W=[person((x,y,0),0,None,0,b) for x,y,b in ((-1.7,1.9,2),(1.7,2.2,3),(-.6,3.6,2),(2.9,4.2,3),(-2.9,4.4,2))]; W0=[o.location.copy() for o in W]
        random.seed(8); side=[person((q*random.uniform(3.4,4.9),-30+j*1.15,0),-q*1.57 + random.uniform(-.3,.3)+math.pi*0) for j in range(17) for q in (-1,1)]
        def mv(u,t,f):
            y=-14-t*1.05; K.location=(0,y,.05*abs(math.sin(t*4))); K.rotation_euler[1]=.03*math.sin(t*4); walk(K,t); [(setattr(o,'location',(p.x,y+p.y,.05*abs(math.sin(t*4+i)))),walk(o,t+i)) for i,(o,p) in enumerate(zip(W,W0))]; look((1.5-2.6*sm(u),y-5.6+1.0*sm(u),2.1),(0,y,1.38),42)
    elif k==2:
        morn(); random.seed(2); t0=[.2+.42*i for i in range(5)]+[2.4,2.9]+[3.4+.72*i for i in range(5)]+[7.0]; [puff((random.choice((-1,1))*random.uniform(0,HW[min(i,4)]),-HW[min(i,4)]-.4,2*min(i,4)+.3),a+.42,1.5) for i,a in enumerate(t0[:5]) for _ in range(7)]; C=crowd(16,3,0)
        def mv(u,t,f):
            for p,a in zip(P,t0): q=drop((t-a)/.7); p.location.z=(1-q)*26; h=t<a; [setattr(o,'hide_render',h) for o in p.children_recursive]
            puffs(t); s=sm(t/7.6); look(mix((-15,-40,9),(17,-52,13),s),mix((0,-3,4),(0,0,16),s),30)
    elif k==3:
        day(); crowd(22,4)
        def mv(u,t,f): s=sm(u*1.05); look(mix((-5,-15,37),(-21,-47,9),s),mix((0,0,32.3),(0,0,15.5),s),mix((40,0,0),(30,0,0),s)[0])
    elif k==4:
        day()
        def mv(u,t,f): s=u*.96; z=2.6+s*11.4; look((-.55*math.sin(u*5),-22.5+s*13.3,z+.7),(1.35*math.sin(u*7.2),-15.2+s*11.6,z+.35),27)
    elif k==5:
        storm(); random.seed(6); [puff((random.uniform(-24,24),random.uniform(-19,12),random.uniform(.3,1.5)),random.uniform(0,9),random.uniform(1.3,2.8)) for _ in range(85)]; [puff((random.uniform(4,10),random.uniform(-14,-8),random.uniform(1,7)),2.9+random.random()*.7,2.6) for _ in range(16)]
        G=E(p=(0,0,Z0+4*LH),par=T)
        for p in (P[-2],P[-1]): p.parent=G; p.location=(0,0,-(Z0+4*LH))
        def mv(u,t,f):
            q=(1-sm((t-4.4)/.8))+sm((t-5.8)/.3)*(1-sm((t-8.6)/1.2)); T.rotation_euler=(.008*q*math.sin(t*23),.009*q*math.sin(t*19+1),0); [setattr(h,'rotation_euler',(.02*q*math.sin(t*21+i),.02*q*math.sin(t*17+i*2),h.rotation_euler[2])) for i,h in enumerate(HS)]; puffs(t)
            a=max(0,t-1.5)   # 1934: only the top roof slides off; 2015: whole again and standing
            if t<5.2: s=min(a,.8)/.8; b=max(0,a-.8); G.location=(1.6*s+4.2*b,-1.2*s-4.6*b,Z0+4*LH-.25*s-9.8*b*b*.75); G.rotation_euler=(.18*s+.9*b,.22*s+1.0*b,0); hd=G.location.z<-3
            else: G.location=(0,0,Z0+4*LH); G.rotation_euler=(0,0,0); hd=False
            [setattr(o,'hide_render',hd) for o in G.children_recursive]; (storm if t<5.2 else day)(); s=sm(t/5.2); look(mix((-17,-46,12),(-10,-49,12),s) if t<5.2 else mix((19,-45,5),(14,-47,8),(t-5.2)/5.2),(0,0,16),30,.9*q,f)
    elif k==6:
        day()
        def mv(u,t,f):
            o=sm((t-1.2)/1.6)*(1-sm((t-6.0)/1.3)); [setattr(p,'location',(0,0,o*(i*1.0 if i<5 else 4+(i-6)*1.5 if i>6 else 0))) for i,p in enumerate(P)]; [setattr(q,'hide_render',o>.02) for p in (st,gd) for q in p.children_recursive]
            a=-1.9+u*.75; look((math.cos(a)*(50+13*o),math.sin(a)*(50+13*o),13+5*o),(0,0,15.5+5*o),30)
    elif k==9:   # banner
        light((1,.50,.28),(.24,.28,.55),(1,.60,.34),3.4,(70,0,-48)); crowd(30,9)
        def mv(u,t,f): look((-14,-104,15),(-34,0,15.5),30)
    else:
        light((1,.50,.28),(.24,.28,.55),(1,.60,.34),3.4,(70,0,-48)); C=crowd(34,9)
        def mv(u,t,f): [setattr(c.location,'z',c.location.z) for c in C]; look(mix((3.4,-31,2.1),(9,-47,9),sm(u)),mix((0,0,12.5),(0,0,15.5),sm(u)),mix((26,0,0),(30,0,0),sm(u))[0])
    return mv
mv=shot(SH); N=int((LEN+[1,1])[SH]*FPS); os.makedirs(f'out/nyata_{SH}',exist_ok=True); fs=[int(float(x)*(N-1)) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
for f in fs:
    p=f'/home/user/blend/out/nyata_{SH}/{f:04d}.jpg'
    if len(sys.argv)<5 and os.path.exists(p): continue
    q=time.time(); u=f/(N-1); mv(u,u*(BASE+[1,1])[SH],f); r.filepath=p; bpy.ops.render.render(write_still=True); print('shot',SH,f,'of',N,round(time.time()-q,1),flush=True)

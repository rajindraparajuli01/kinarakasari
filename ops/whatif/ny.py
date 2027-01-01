# New Year wish: 2026 tips into the lake, 7 lands, fireworks over Machhapuchhre. WH=1080x1920 bpyenv python ny.py <percent> <samples> [second,second,..] -> out/ny/NNNN.jpg
import sys; A=sys.argv[:]; sys.argv=['x','2',A[1],A[2]]
s=open('/home/user/blend/mach.py').read(); exec(s[:s.index('\ndef shot(')])
FPS,DUR=25,16.0; r.fps=25
light((.20,.13,.30),(.012,.022,.085),(.45,.58,1),.7,(52,0,38),.9); stars()
box((0,60,-.1),(500,330,.2),mat((.012,.04,.08),.07)); peak((10,300,6),1.5,-1.50,300); ridge(235,40,HILL,.16,1); ridge(205,20,GRN[1],.2,3); random.seed(4); WIN=mat((1,.62,.22),.5,0,7)
for j in range(34): x=random.uniform(-110,110); y=150+random.uniform(0,38)-abs(x)*.12; box((x,y,-.4),(16,16,2.2),GRN[j%3]); house(x,y,8,6,random.uniform(5,9),random.uniform(-.4,.4)).location.z=.6; [box((x+q,y-4.4,random.uniform(2,6)),(1,.3,1.1),WIN) for q in (-2,1.6)]
for j in range(50): x=random.uniform(-120,120); tree(x,138+random.uniform(-6,12)-abs(x)*.12,0,random.uniform(1.6,2.6))
B=[boat((x,y,0),m,z) for x,y,m,z in ((-8,-13,PF[2],.25),(7.5,-9,PF[4],2.8),(-17,40,PF[0],.4),(19,46,PF[3],3.0))]; P=[b.location.copy() for b in B]
LG=mat((1,.55,.18),1,0,9)
for b in B: ball((2.6,0,1.15),.22,LG,b); l=bpy.data.lights.new('l','POINT'); l.energy=120; l.color=(1,.6,.25); l.shadow_soft_size=.2; o=bpy.data.objects.new('l',l); o.parent=b; o.location=(2.2,0,1.9); S.collection.objects.link(o)
# ---- the year
box((0,12,.45),(25,5,.9),WOOD); [ball((x,y,1.15),.20,LG) for x in np.linspace(-12,12,13) for y in (9.7,)]
font=bpy.data.fonts.load('/home/user/kinarakasari/ops/fonts/Poppins-ExtraBold.ttf'); NUM=mat((1,.50,.05),.32,.0,.9); OLD=mat((.30,.36,.50),.4); em=[q for q in NUM.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0].inputs['Emission Strength']
def digit(c,x,m):
    cu=bpy.data.curves.new(c,'FONT'); cu.body=c; cu.font=font; cu.size=10.5; cu.extrude=.75; cu.bevel_depth=.14; cu.bevel_resolution=3; cu.align_x='CENTER'; cu.materials.append(m); g=E(p=(x,12,.9)); o=bpy.data.objects.new(c,cu); o.parent=g; o.rotation_euler=(math.pi/2,0,0); S.collection.objects.link(o); return g
X=(-8.8,-2.9,3.0,8.9); D=[digit(c,x,NUM) for c,x in zip('202',X)]; six=digit('6',X[3],OLD); sev=digit('7',X[3],NUM)
# ---- sky lanterns, splash, fireworks
random.seed(8); LAN=mat((1,.36,.06),1,0,2.0); SKY=[(cyl((0,0,0),.55,.8,1.7,LAN,None,10),random.uniform(-26,26),random.uniform(22,75),random.uniform(-6,15),random.uniform(1.5,2.6),random.random()*6) for _ in range(26)]
SPL=[(ball((0,0,0),random.uniform(.07,.18),FROST,sm=0),random.uniform(-4,4),random.uniform(-4,1),random.uniform(6,13)) for _ in range(70)]
COL=[mat(c,1,0,e) for c,e in (((1,.42,.05),3.2),((1,.05,.10),3.2),((.08,.35,1),3.4),((.10,1,.20),2.2),((1,.12,.70),3.0),((1,.80,.45),3.0))]
T0=4.0; BU=[]
for i,(t0,x,y,z,v,c) in enumerate([(4.0,0,95,62,26,0),(4.5,-24,110,52,20,1),(4.9,23,105,57,21,2),(5.7,-9,100,76,24,4),(6.3,17,95,44,17,3),(6.9,-22,100,68,22,5),(7.6,8,100,70,26,1),(8.2,-15,90,46,17,2),(8.8,22,105,70,22,0),(9.5,-3,100,58,24,3),(10.2,-24,105,60,20,4),(10.7,20,100,52,20,5),(11.4,3,100,76,27,0),(12.0,-18,100,50,20,1),(12.5,19,100,66,22,2),(13.1,-6,95,62,25,5),(13.7,14,100,50,20,4),(14.2,-20,100,70,23,0),(14.6,2,100,64,27,1)]):
    L=[]
    for k in range(95): a=math.acos(1-2*(k+.5)/95); b=k*2.39996; d=V((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a))); o=ball((0,0,0),1,COL[c if k%6 else 5],sm=0); L.append((o,d*v*random.uniform(.88,1.08)))
    li=bpy.data.lights.new('f','POINT'); li.color=COL[c].diffuse_color[:3] if 0 else ((1,.6,.2),(1,.2,.2),(.3,.6,1),(.4,1,.5),(1,.4,.9),(1,.95,.85))[c]; li.shadow_soft_size=3; o=bpy.data.objects.new('f',li); o.location=(x,y,z); S.collection.objects.link(o); BU.append((t0,V((x,y,z)),L,li,ball((0,0,0),.6,COL[0],sm=0)))
def mv(t):
    for i,(b,p) in enumerate(zip(B,P)): b.location=(p.x+t*.16*(1 if i%2==0 else -1),p.y,.05*math.sin(t*2+i)); b.rotation_euler=(.03*math.sin(t*1.7+i),0,b.rotation_euler[2])
    f=max(0,t-1.55); a=.10*math.sin(t*13)*max(0,min(1,(t-.7)*2)) if t<1.55 else 0
    six.rotation_euler=(min(2.1,f*f*3.2),a,0); six.location=(X[3],12-min(3.4,f*3.5)-.0,.9-max(0,f-.55)**2*26); six.hide_render=f>1.5; six.children[0].hide_render=f>1.5
    h=max(0,26*(1-((t-2.15)/.75)**2)) if t>2.15 else 99; q=t-2.9; h=h if q<0 else 2.2*abs(math.sin(q*6.5))*math.exp(-q*4.2); sev.location=(X[3],12,.9+h); sev.children[0].hide_render=t<2.15; sev.rotation_euler=(0,.5*max(0,-q) if q<0 else .07*math.sin(q*16)*math.exp(-q*3.5),0)
    for i,g in enumerate(D): e=q-.07*(2-i); g.location.z=.9+(1.6*math.sin(min(1,e/.36)*math.pi) if e>0 else 0)
    em.default_value=.12+(0.75*sm(q/.3) if q>0 else 0)+(.25*math.sin(q*3) if q>1 else 0)*.5
    for o,vx,vy,vz in SPL: g=t-2.35; o.location=(X[3]+vx*g,7.5+vy*g,vz*g-9.8*g*g*.9); o.hide_render=g<0 or o.location.z<-.2
    for o,x,y,z,v,p in SKY: o.location=(x+math.sin(t*.5+p)*.8,y,z+max(0,t-3.2)*v-4); o.hide_render=o.location.z<1 or t<3.2
    for t0,c,L,li,ro in BU:
        g=t-t0; on=0<=g<2.3; li.energy=(380000*math.exp(-g*2.6)) if on else 0; k=(1-math.exp(-1.9*max(g,0)))/1.9*1.55; w=max(-1,min(0,g/.9)); ro.hide_render=not(-.9<g<0); ro.location=(c.x,c.y,6+(c.z-6)*(1-w*w))
        for o,v in L:
            o.hide_render=not on
            if on: vel=v*math.exp(-1.9*g)*1.55-V((0,0,4.4*g)); o.location=c+v*k-V((0,0,2.2*g*g)); z=max(.02,1-(g/2.3)**2.2); o.rotation_euler=vel.to_track_quat('Z','Y').to_euler(); o.scale=(.26*z,.26*z,(.26+vel.length*.085)*z)
    u=sm((t-2.9)/10); look((1.5-3*u,-29-9*u,6.0+3.0*u),(0,12,8.5+9.5*sm((t-3.2)/3.0)),30)
os.makedirs('/home/user/blend/out/ny',exist_ok=True); N=int(FPS*DUR); fs=[int(float(x)*FPS) for x in A[3].split(',')] if len(A)>3 else range(int(os.environ.get('K','0')),N,int(os.environ.get('OF','1')))
for f in fs:
    p=f'/home/user/blend/out/ny/{f:04d}.jpg'
    if len(A)<4 and os.path.exists(p): continue
    q=time.time(); mv(f/FPS); r.filepath=p; bpy.ops.render.render(write_still=True); print('ny',f,round(time.time()-q,1),flush=True)

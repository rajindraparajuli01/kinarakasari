# Two marbles play a melody by bouncing on glowing bars round a tower. Everything follows from the notes: a bar stands where the marble lands at the moment of the note.
# usage: bpyenv python elise.py <percent> <samples> frames 0,40,300 | part k n   -> out/elise/NNNN.jpg ;  python3 elise.py sound -> elise.wav
import sys,math,os
U=.2; FPS=30   # seconds in a sixteenth
R={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}; midi=lambda n:12*(int(n[-1])+1)+R[n[:-1]]
T1='E5 1 D#5 1 E5 1 B4 1 D5 1 C5 1 A4 3 C4 1 E4 1 A4 1 B4 3 E4 1 G#4 1 B4 1 C5 3 E4 1 E5 1 D#5 1'; T2='E5 1 D#5 1 E5 1 B4 1 D5 1 C5 1 A4 3 C4 1 E4 1 A4 1 B4 3 E4 1 C5 1 B4 1'
MID='A4 3 B4 1 C5 1 D5 1 E5 3 G4 1 F5 1 E5 1 D5 3 F4 1 E5 1 D5 1 C5 3 E4 1 D5 1 C5 1 B4 3 E4 1 E5 1 D#5 1'
M='E5 1 D#5 1 '+' '.join([T1,T2,MID,T1,T2])+' A4 6'
L1='E3 3 E3 3 A2 1 E3 1 A3 4 E2 1 E3 1 G#3 4 A2 1 E3 1 A3 4'; L2='E3 3 E3 3 A2 1 E3 1 A3 4 E2 1 E3 1 G#3 4'
B='A3 2 '+' '.join([L1,L2,'A2 1 E3 1 A3 4 C3 1 G3 1 C4 4 G2 1 G3 1 B3 4 A2 1 E3 1 A3 4 E2 1 E3 1 E4 4',L1,L2])+' A2 6'
def seq(s):
    w=s.split(); t=.6; o=[]
    for n,d in zip(w[::2],w[1::2]): o.append((t,midi(n))); t+=int(d)*U
    return o,t
HM,END=seq(M); HB,E2=seq(B); assert abs(END-E2)<1e-6,(END,E2); LAST=HM[-1][0]; DUR=LAST+3.2; N=int(DUR*FPS)
W=.62; DROP=.62   # radians and units of height a second
ang=lambda t:W*t; zz=lambda t:-DROP*min(t,LAST+9)
if sys.argv[1]=='sound':
    import numpy as np,wave; SR=44100; y=np.zeros((int(DUR*SR)+SR*3,2)); rng=np.random.default_rng(3)
    def note(t,m,g,pan):
        f=440*2**((m-69)/12); d=2.6 if m<60 else 1.9; x=np.arange(int(d*SR))/SR; s=sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*k) for a,r,k in ((1,1,2.6),(.42,2,4),(.30,3.93,8),(.12,9.2,22))); c=rng.standard_normal(len(x))*np.exp(-x*420)*.10
        s=(s+c)*np.minimum(1,x/.002)*g; i=int(t*SR); y[i:i+len(s),0]+=s[:len(y)-i]*(1-pan); y[i:i+len(s),1]+=s[:len(y)-i]*(1+pan)
    for t,m in HM: note(t,m,.34,.25)
    for t,m in HB: note(t,m,.26,-.25)
    for j,m in enumerate((57,64,69,73,76,81)): note(LAST+.55+j*.09,m,.2,(j%3-1)*.4)
    ir=rng.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.6)[:,None]; n=len(y)+len(ir); wet=np.stack([np.fft.irfft(np.fft.rfft(y[:,c],n)*np.fft.rfft(ir[:,c],n),n)[:len(y)] for c in (0,1)],1); y=y/np.abs(y).max()+.22*wet/np.abs(wet).max(); y=y[:int(DUR*SR)]; y[-SR//2:]*=np.linspace(1,0,SR//2)[:,None]; y/=np.abs(y).max()*1.1
    w=wave.open('elise.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); print('sound',round(DUR,2),'s',N,'frames'); sys.exit()
import bpy,colorsys; from mathutils import Vector as V
PCT,SM=int(sys.argv[1]),int(sys.argv[2]); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=SM; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.glossy_bounces=3; c.transmission_bounces=4; c.diffuse_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
r.resolution_x,r.resolution_y,r.resolution_percentage=1080,1920,PCT; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; r.use_persistent_data=True; S.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; g=n.new('ShaderNodeTexGradient'); tc=n.new('ShaderNodeTexCoord'); cr=n.new('ShaderNodeValToRGB'); mp=n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[1]=math.pi/2; mp.inputs['Location'].default_value[0]=.5; l.new(tc.outputs['Generated'],mp.inputs[0]); l.new(mp.outputs[0],g.inputs[0]); l.new(g.outputs[0],cr.inputs[0]); l.new(cr.outputs[0],n['Background'].inputs[0]); cr.color_ramp.elements[0].color=(.012,.016,.05,1); cr.color_ramp.elements[1].color=(.10,.05,.16,1); n['Background'].inputs[1].default_value=.9
def mat(col,rough=.3,metal=0,em=0,trans=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=em; b.inputs['Transmission Weight'].default_value=trans; b.inputs['Coat Weight'].default_value=.6; return m,b
bpy.ops.mesh.primitive_cube_add(size=1); q=bpy.context.object; mo=q.modifiers.new('b','BEVEL'); mo.width=.07; mo.segments=3; bpy.ops.object.modifier_apply(modifier='b'); bpy.ops.object.shade_smooth(); cube=q.data; q.hide_render=True; cube.materials.clear(); cube.materials.append(None)
RM,RB=4.6,3.05; BR=.29; bars=[]
def bar(t,m,rad,wd,dp,k):
    o=bpy.data.objects.new('b',cube); S.collection.objects.link(o); a=ang(t); o.location=(math.cos(a)*rad,math.sin(a)*rad,zz(t)-.09); o.rotation_euler=(0,0,a); o.scale=(wd,dp,.18); h=((m-(52 if k else 40))/(26 if k else 26))%1; col=colorsys.hsv_to_rgb(.93*h,.88,1); mm,b=mat(col,.25); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=mm; bars.append((t,b,o,o.location.z))
for i,(t,m) in enumerate(HM): bar(t,m,RM,1.25,.40 if t<LAST else .9,1)
for t,m in HB: bar(t,m,RB,1.0,.27 if t<LAST else .7,0)
Z1=zz(LAST)-1.2
stone,_=mat((.03,.035,.07),.42,.0); brass,_=mat((.9,.55,.2),.2,1)
bpy.ops.mesh.primitive_cylinder_add(radius=1.75,depth=abs(Z1)+14,vertices=96,location=(0,0,Z1/2+7)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(stone)
for z in range(int(Z1)-1,8,2): bpy.ops.mesh.primitive_torus_add(major_radius=1.78,minor_radius=.05,major_segments=96,location=(0,0,z)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(brass)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,Z1)); fl,_=mat((.02,.022,.04),.12); bpy.context.object.data.materials.append(fl)
def rail(rad):   # a thin brass rail that carries the bars
    cu=bpy.data.curves.new('r','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.035; sp=cu.splines.new('POLY'); P=[(math.cos(ang(t))*rad,math.sin(ang(t))*rad,zz(t)-.23,1) for t in [x*.05 for x in range(0,int((LAST+.3)/.05))]]; sp.points.add(len(P)-1)
    for p,x in zip(sp.points,P): p.co=x
    o=bpy.data.objects.new('r',cu); S.collection.objects.link(o); cu.materials.append(brass)
for x in (RM-.35,RM+.35,RB-.25,RB+.25): rail(x)
def ball(m): bpy.ops.mesh.primitive_uv_sphere_add(radius=BR,segments=48,ring_count=24); bpy.ops.object.shade_smooth(); o=bpy.context.object; o.data.materials.append(m); return o
gold,_=mat((1,.55,.08),.16,.75,.55); sil,_=mat((.55,.85,1),.16,.6,.55); A=ball(gold); C=ball(sil)
def light(e,s,c): d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=s; d.color=c; o=bpy.data.objects.new('l',d); S.collection.objects.link(o); return o
K=light(900,5,(1,.93,.85)); F=light(500,6,(.45,.6,1)); cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; WH=os.environ.get('WH'); r.resolution_x,r.resolution_y=map(int,(WH or '1080x1920').split('x')); cam.data.lens=30; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36
def aim(o,p,t): o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
def hop(H,t,rad):
    if t<=H[0][0]: d=H[0][0]-t; a=ang(t); return V((math.cos(a)*rad,math.sin(a)*rad,zz(H[0][0])+BR+.5*22*d*d))
    if t>=LAST:   # small bounces on the last bar until it rests
        d=t-LAST; h=.9; z=0
        for k in range(6):
            q=2*math.sqrt(2*h/22)
            if d<q: z=22/2*d*(q-d); break
            d-=q; h*=.35
        a=ang(LAST); return V((math.cos(a)*rad,math.sin(a)*rad,zz(LAST)+BR+z))
    i=max(j for j,(x,_) in enumerate(H) if x<=t); a0,a1=H[i][0],H[i+1][0]; u=(t-a0)/(a1-a0); T=a1-a0; h=min(1.9,45*T*T/8*1.15); a=ang(t); return V((math.cos(a)*rad,math.sin(a)*rad,zz(a0)+(zz(a1)-zz(a0))*u+BR+4*h*u*(1-u)))
def frame(f):
    t=f/FPS
    for t0,b,o,z in bars:
        d=t-t0; e=.015 if d<0 else .85+5*math.exp(-d*6)
        if t>LAST+.5: e+=2.6*math.exp(-((t-LAST-.5)*16+(z-zz(LAST))*-1)**2/9)
        b.inputs['Emission Strength'].default_value=e; o.location.z=z-(.10*math.exp(-d*9)*math.cos(d*26) if d>=0 else 0)
    A.location=hop(HM,t,RM); C.location=hop(HB,t,RB); e=min(1,max(0,(t-LAST)/2.4)); e=e*e*(3-2*e); tt=min(t,LAST); a=ang(tt)-.10+e*.5; z=zz(tt); D=11.2+e*9; aim(cam,(math.cos(a-.16)*D,math.sin(a-.16)*D,z+4.6+e*6),(math.cos(a+.10)*2.2*(1-e),math.sin(a+.10)*2.2*(1-e),z-.1+e*5.5)); aim(K,(math.cos(a-.7)*9,math.sin(a-.7)*9,z+8),(math.cos(a)*4,math.sin(a)*4,z)); aim(F,(math.cos(a+1.1)*9,math.sin(a+1.1)*9,z+3),(math.cos(a)*4,math.sin(a)*4,z))
os.makedirs('out/elise',exist_ok=True)
fs=[int(x) for x in sys.argv[4].split(',')] if sys.argv[3]=='frames' else range(int(sys.argv[4]),N,int(sys.argv[5]))
import time
for f in fs:
    p=f'/home/user/blend/out/elise/{f:04d}.jpg'
    if sys.argv[3]!='frames' and os.path.exists(p): continue
    q=time.time(); frame(f); r.filepath=p; bpy.ops.render.render(write_still=True); print(f,round(time.time()-q,1),'s',flush=True)

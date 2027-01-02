# Shared parts of the Gravity Plays films. A film file defines DUR, FPS, sound(note,add) and build(g) -> move(t). Run: bpyenv python <film>.py <percent> <samples> frames a,b | all ; python3 <film>.py sound ; sh gp.sh <film>
import sys,math,os,time,colorsys
SR=44100; D='/home/user/blend/'
def run(name,DUR,FPS,sound,build,sky=((.012,.016,.05),(.10,.05,.16))):
    if sys.argv[1]=='sound':
        import numpy as np,wave
        y=np.zeros((int(DUR*SR)+SR*4,2)); rng=np.random.default_rng(3)
        def add(t,s,g=1,pan=0): i=int(t*SR); s=s[:max(0,len(y)-i)]*g; y[i:i+len(s),0]+=s*(1-pan); y[i:i+len(s),1]+=s*(1+pan)
        def note(t,m,g=.3,pan=0,soft=0): f=440*2**((m-69)/12); d=2.6; x=np.arange(int(d*SR))/SR; s=sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*k) for a,r,k in ((1,1,2.4),(.38*(1-soft),2,4),(.26*(1-soft),3.93,8),(.1*(1-soft),9.2,22))); add(t,(s+rng.standard_normal(len(x))*np.exp(-x*420)*.08*(1-soft))*np.minimum(1,x/.002),g,pan)
        sound(note,add); ir=rng.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR*3.6)[:,None]; n=len(y)+len(ir); wet=np.stack([np.fft.irfft(np.fft.rfft(y[:,c],n)*np.fft.rfft(ir[:,c],n),n)[:len(y)] for c in (0,1)],1); y=y/np.abs(y).max()+.22*wet/np.abs(wet).max(); y=y[:int(DUR*SR)]; y[-SR//4:]*=np.linspace(1,0,SR//4)[:,None]; y/=np.abs(y).max()*1.1
        w=wave.open(D+name+'.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); print(name,'sound',DUR,'s',int(DUR*FPS),'frames'); return
    import bpy; from mathutils import Vector as V
    class g: pass
    PCT,SM=int(sys.argv[1]),int(sys.argv[2]); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=SM; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.glossy_bounces=3; c.diffuse_bounces=2; c.transmission_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
    r.resolution_x,r.resolution_y=map(int,os.environ.get('WH','1080x1920').split('x')); r.resolution_percentage=PCT; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; r.use_persistent_data=True; S.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); cr=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sx.inputs[0]); l.new(sx.outputs[2],cr.inputs[0]); l.new(cr.outputs[0],n['Background'].inputs[0]); e=cr.color_ramp.elements; e[0].color=(*sky[0],1); e[1].color=(*sky[1],1); e[1].position=.6
    def mat(col,ro=.3,me=0,em=0):
        m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me; b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=em; b.inputs['Coat Weight'].default_value=.5; m['b']=0; return m
    def last(m,p=(0,0,0)): o=bpy.context.object; o.location=p; o.data.materials.append(m); return o
    def ball(rad,m,p=(0,0,0)): bpy.ops.mesh.primitive_uv_sphere_add(radius=rad,segments=48,ring_count=24); bpy.ops.object.shade_smooth(); return last(m,p)
    def box(s,m,p=(0,0,0),bev=.03): bpy.ops.mesh.primitive_cube_add(size=1); o=last(m,p); o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=3; return o
    def cyl(rad,h,m,p=(0,0,0),rot=(0,0,0),n=32): bpy.ops.mesh.primitive_cylinder_add(radius=rad,depth=h,vertices=n); bpy.ops.object.shade_smooth_by_angle(); o=last(m,p); o.rotation_euler=rot; return o
    def tube(P,rad,m):
        cu=bpy.data.curves.new('r','CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; cu.bevel_resolution=4; s=cu.splines.new('POLY'); s.points.add(len(P)-1); [setattr(a,'co',(*p,1)) for a,p in zip(s.points,P)]; o=bpy.data.objects.new('r',cu); S.collection.objects.link(o); cu.materials.append(m); return o
    def light(en,size,col,p,t=(0,0,0),gl=True): d=bpy.data.lights.new('l','AREA'); d.energy=en; d.size=size; d.color=col; o=bpy.data.objects.new('l',d); S.collection.objects.link(o); aim(o,p,t); o.visible_glossy=gl; return o
    def aim(o,p,t): o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
    def glow(o,v): o.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36
    def look(p,t,lens=35): cam.data.lens=lens; aim(cam,p,t)
    for k,v in dict(bpy=bpy,V=V,S=S,mat=mat,ball=ball,box=box,cyl=cyl,tube=tube,light=light,aim=aim,glow=glow,look=look,hue=lambda h,s=.85,v=1:colorsys.hsv_to_rgb(h%1,s,v),sm=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x)))).items(): setattr(g,k,staticmethod(v) if callable(v) else v)
    move=build(g); N=int(DUR*FPS); O=D+'out/'+name; os.makedirs(O,exist_ok=True); test=sys.argv[3]=='frames'
    for f in ([int(x) for x in sys.argv[4].split(',')] if test else range(N)):
        p=f'{O}/{f:04d}.jpg'
        if os.path.exists(p) and not test: continue
        q=time.time(); move(f/FPS); r.filepath=p; bpy.ops.render.render(write_still=True); print(name,f,'of',N,round(time.time()-q,1),flush=True)
def text(name,items):
    if sys.argv[1]!='sound': return
    #   # items: (first s, last s, y, size, colour, words) -> pictures and the ffmpeg filter
    from PIL import Image,ImageDraw,ImageFont
    fl=[]; 
    for i,(a,b,y,sz,col,s) in enumerate(items):
        im=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',sz)
        while f.getlength(s)>980: sz-=3; f=ImageFont.truetype('/home/user/kinarakasari/ops/fonts/Mukta-ExtraBold.ttf',sz)
        d.text((540,y),s,font=f,fill=col,anchor='mm',stroke_width=9,stroke_fill='#0c0a1c'); im.save(f'{D}{name}_t{i}.png'); fl.append((a,b))
    import json; json.dump(fl,open(f'{D}{name}_t.json','w'))

# Realistic "what happens if" scenes in Blender Cycles, seen through the viewer's own eyes. Run: python kit.py <film.py> <shot|all> <percent> <samples> [frame,frame..]
# A film file defines SHOTS=[(seconds, builder)]; builder() returns move(u): u 0..1. Rendered at 12.5 frames a second; make.sh doubles that to 25.
import bpy,sys,math,os,random,time,warnings
from mathutils import Vector,noise
warnings.simplefilter('ignore'); D='/home/user/blend/'; FPS=12.5; V=Vector
def reset(sky=None,strength=1,rot=0,color=None):
    global S,cam
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=SAMP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.use_fast_gi=True; c.sample_clamp_indirect=4
    r.resolution_x,r.resolution_y=(1920,1080) if os.environ.get('WIDE') else (1080,1920); r.resolution_percentage=PCT; r.image_settings.file_format='JPEG'; r.image_settings.quality=95; r.use_persistent_data=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; r.use_motion_blur=False
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; b=N['Background']; b.inputs[1].default_value=strength
    if sky:
        t=N.new('ShaderNodeTexEnvironment'); t.image=bpy.data.images.load(sky); m=N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value[2]=math.radians(rot); q=N.new('ShaderNodeTexCoord'); L.new(q.outputs['Generated'],m.inputs[0]); L.new(m.outputs[0],t.inputs[0]); L.new(t.outputs[0],b.inputs[0])
    else: b.inputs[0].default_value=(*(color or (0,0,0)),1)
    bpy.ops.object.camera_add(); cam=bpy.context.object; S.camera=cam; cam.data.clip_end=2000; cam.data.clip_start=.01; return S
def look(p,t,lens=24,roll=0): cam.location=p; cam.data.lens=lens; cam.rotation_euler=((V(t)-V(p)).to_track_quat('-Z','Y').to_matrix().to_4x4()@__import__('mathutils').Matrix.Rotation(roll,4,'Z')).to_euler()
def nodes(n): m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree.nodes,m.node_tree.links
def img(N,f,data=0):
    i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f if f[0]=='/' else D+f)
    if data: i.image.colorspace_settings.name='Non-Color'
    return i
def pbr(a,scale=1,bump=1,tint=None,glow=None):   # Poly Haven material, UV mapped; glow=(colour,strength,z from,z to): lit from below
    m,N,L=nodes(a); b=N['Principled BSDF']; u=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); s=scale if isinstance(scale,tuple) else (scale,scale); mp.inputs['Scale'].default_value=(*s,1); L.new(u.outputs['UV'],mp.inputs[0]); m['map']=1
    d=img(N,f'ph/{a}_diff.jpg'); n=img(N,f'ph/{a}_nor.jpg',1); r=img(N,f'ph/{a}_rough.jpg',1)
    for t in (d,n,r): L.new(mp.outputs[0],t.inputs[0])
    k=N.new('ShaderNodeNormalMap'); k.inputs[0].default_value=bump; L.new(n.outputs[0],k.inputs[1]); L.new(k.outputs[0],b.inputs['Normal']); L.new(r.outputs[0],b.inputs['Roughness']); o=d.outputs[0]
    if tint: x=N.new('ShaderNodeMixRGB'); x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[2].default_value=(*tint,1); L.new(o,x.inputs[1]); o=x.outputs[0]
    L.new(o,b.inputs['Base Color']); return m,mp
def fire(name,c1=(1,.09,.005),c2=(1,.55,.12),scale=3,power=4,crust=.5):   # molten rock: dark crust with glowing cracks
    m,N,L=nodes(name); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.02,.008,.004,1); b.inputs['Roughness'].default_value=.8; t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=1.2; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=crust-.12; e[0].color=(0,0,0,1); e[1].position=crust+.2; e[1].color=(*c2,1); q=r.color_ramp.elements.new(crust+.03); q.color=(*c1,1)
    L.new(t.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs[0]); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=power; return m,mp
def glow(c,p):
    m,N,L=nodes('glow'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=p; L.new(e.outputs[0],N['Material Output'].inputs[0]); return m
def mesh(n,v,f,uv,m,smooth=1):
    d=bpy.data.meshes.new(n); d.from_pydata(v,[],f); l=d.uv_layers.new()
    for p in d.polygons:
        p.use_smooth=bool(smooth)
        for i in p.loop_indices: l.data[i].uv=uv[i]
    d.materials.append(m); o=bpy.data.objects.new(n,d); S.collection.objects.link(o); return o
def grid(n,A,B,pos,m,uv=None):   # surface from pos(a,b), a and b 0..1
    v=[pos(i/A,j/B) for j in range(B+1) for i in range(A+1)]; f=[(j*(A+1)+i,j*(A+1)+i+1,(j+1)*(A+1)+i+1,(j+1)*(A+1)+i) for j in range(B) for i in range(A)]; uv=uv or (lambda a,b:(a,b))
    return mesh(n,v,f,[uv((k%(A+1))/A,(k//(A+1))/B) for q in f for k in q],m)
def rough(p,s,a): return a*noise.fractal(V(p)*s,1,2,5)
def tube(R,z0,z1,m,amp=.25,fr=.7,turns=4,seg=(160,360)):
    def pos(a,b):
        t=a*math.tau; z=z0+(z1-z0)*b; q=V((math.cos(t)*R,math.sin(t)*R,z)); k=1+rough(q,fr,amp)/R+rough(q,fr*4,amp*.25)/R; return (q.x*k,q.y*k,z)
    return grid('tube',*seg,pos,m)
def rock(m,p,s,seed=0,sub=4):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1,location=p,calc_uvs=True); o=bpy.context.object
    for v in o.data.vertices: v.co*=1+rough(v.co+V((seed*7.3,seed,0)),1.1,.45)
    o.scale=(s*random.uniform(.7,1.2),s*random.uniform(.7,1.2),s*random.uniform(.6,1)); o.rotation_euler=[random.uniform(0,6) for _ in 'xyz']; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def light(kind,p,energy,color=(1,1,1),size=.2,to=None):
    bpy.ops.object.light_add(type=kind,location=p); l=bpy.context.object; l.data.energy=energy; l.data.color=color
    if kind=='SUN': l.data.angle=size
    elif kind=='AREA': l.data.size=size
    else: l.data.shadow_soft_size=size
    if to: l.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler()
    return l
def ball(rad,m,p=(0,0,0),seg=192):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=rad,location=p); o=bpy.context.object; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def earth(cut=False,air=.45):   # real NASA colours and clouds; cut=True opens the quarter that faces -y so the inside shows
    m,N,L=nodes('e'); b=N['Principled BSDF']; L.new(img(N,'tex/8k_earth_daymap.jpg').outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.5; E=ball(1,m)
    m,N,L=nodes('c'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(1,1,1,1); b.inputs['Roughness'].default_value=1; L.new(img(N,'tex/8k_earth_clouds.jpg',1).outputs[0],b.inputs['Alpha']); C=ball(1.006,m)
    m,N,L=nodes('a'); N.remove(N['Principled BSDF']); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.35; e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.12,.4,1,1); t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); r=N.new('ShaderNodeValToRGB'); q=r.color_ramp; q.elements[0].position=.25; q.elements[0].color=(0,0,0,1); q.elements[1].color=(0,0,0,1); k=q.elements.new(.8); k.color=(air,air,air,1); L.new(w.outputs['Facing'],r.inputs[0]); L.new(r.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); A=ball(1.025,m); A.visible_shadow=False
    if cut:
        import bmesh
        for o in (E,C,A):
            g=bmesh.new(); g.from_mesh(o.data); bmesh.ops.delete(g,geom=[f for f in g.faces if (lambda c:c.y<0 and abs(c.x)<abs(c.y))(f.calc_center_median())],context='FACES'); g.to_mesh(o.data); g.free()
    return E,C,A
if __name__=='__main__':
    film,shot,PCT,SAMP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); K=globals(); exec(open(film).read(),K); name=os.path.splitext(os.path.basename(film))[0]
    for i,(d,b) in enumerate(SHOTS):
        if shot not in ('all',str(i)): continue
        random.seed(i+1); move=b(); n=round(d*FPS)+1; os.makedirs(f'{D}out/{name}_{i}',exist_ok=True); fr=[int(float(x)*(n-1)) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else range(n)
        for k in fr:
            p=f'{D}out/{name}_{i}/{"t" if len(sys.argv)>5 else ""}{k:04d}.jpg'
            if len(sys.argv)<=5 and os.path.exists(p): continue
            q=time.time(); move(k/(n-1)); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('SHOT',i,'frame',k,'of',n,f'{time.time()-q:.1f}s',flush=True)

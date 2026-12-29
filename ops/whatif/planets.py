# Wide shots for the long video "How long could you survive on every planet?"
exec(open(D+'worlds.py').read().split('SHOTS=')[0])
def near(tex,air=None,r=1,tilt=.05,d0=5.2,d1=2.1,sun=(-6,-3.5,2.5),em=0,spin=.25,side=.55,ring=None):   # flying up to a planet
    def f():
        reset(STARS,1.1); light('SUN',sun,4.4,(1,.97,.93),.006,(0,0,0)) if not em else None; o=disc(tex,(0,0,0),r,0,em,tilt); em and fiery(o)
        if air: halo(o,r,air,.55)
        if ring: thin(o,ring)
        def move(u): o.rotation_euler.z=2+u*spin; d=d0+(d1-d0)*sm(u*.9+.05); look((d*math.sin(-.35+u*.3),-d*math.cos(-.35+u*.3),.25*d*(.5-u*.3)),(side*(1-u*.6),0,.02),32,.05*math.sin(u*3))
        return move
    return f
def fiery(o):
    m=o.data.materials[0]; N,L=m.node_tree.nodes,m.node_tree.links; t=[n for n in N if n.type=='TEX_IMAGE'][0]; b=N['Principled BSDF']; x=N.new('ShaderNodeMixRGB'); x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[2].default_value=(1,.42,.07,1); L.new(t.outputs[0],x.inputs[1]); L.new(x.outputs[0],b.inputs['Emission Color']); L.remove(b.inputs['Base Color'].links[0]); b.inputs['Base Color'].default_value=(0,0,0,1)
def thin(o,c):   # the narrow rings of Uranus, standing upright
    m,N,L=nodes('ur'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Alpha'].default_value=.55; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=.25
    for R,w in ((1.64,.004),(1.75,.005),(1.87,.004),(2.0,.012)): g=grid('r',300,2,lambda a,k,R=R,w=w:((R+w*k)*math.cos(a*math.tau),(R+w*k)*math.sin(a*math.tau),0),m); g.rotation_euler=(1.35,.35,0)
def row():   # all planets side by side
    reset(STARS,1.1); light('SUN',(-9,-9,4),4.2,(1,.97,.93),.006,(0,0,0)); X=0; T=[('mercury',.35),('venus_atmosphere',.6),('8k_earth_daymap',.64),('mars',.45),('jupiter',1.9),('saturn',1.5),('uranus',1),('neptune',.97)]; P=[]
    for n,r in T:
        X+=r*(2.35 if n=='saturn' else 1)+.35; o=saturn((X,0,0),r,(.3,.18),0)[0] if n=='saturn' else disc(n+'.jpg',(X,0,0),r,1,0,.1); P.append(o); X+=r*(2.35 if n=='saturn' else 1)
    def move(u): x=-.6+u*(X-2.5); look((x-1.4,-3.3-1.9*math.exp(-((x-6)/4)**2)-1.2*math.exp(-((x-12)/4)**2),.7),(x+1.2,0,0),26,0)
    return move
def stand(mat,sc,tint,sky,sun,cl=(1,1,1),obj=None,walk=2.4,lens=22,look_z=-.12,**k):
    def f():
        reset(*sky); light('SUN',sun[0],sun[1],cl,sun[2] if len(sun)>2 else .006,(0,0,0)); ground(mat,sc,tint,seg=440,**k); B=body(); obj and obj()
        def move(u):
            y=u*walk; z=1.7+.05*abs(math.sin(u*walk*3.2)); look((.05*math.sin(u*walk*3.2),y,z),(.8*math.sin(u*2.2),y+10,z+10*look_z),lens,.01*math.sin(u*9))
            for o,q in B: o.location=q+V((0,y,0))
        return move
    return f
def bigsun(): m=glow((1,.96,.88),26); ball(6,m,(70,280,62),64)
merc=stand('moon_dusted_04',20,(.72,.68,.64),(None,0),((16,9,8),8,.012),(1,.96,.9),bigsun,far=13,rocks=90,craters=34,amp=.9)
def haze(c,d):   # thick air
    w=S.world.node_tree; v=w.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value=(*c,1); v.inputs['Density'].default_value=d; w.links.new(v.outputs[0],w.nodes['World Output'].inputs['Volume'])
def venus():
    reset(None,1,color=(.85,.42,.09)); light('SUN',(3,9,8),1.6,(1,.62,.25),.6,(0,0,0)); m=ground('dry_ground_01',15,(.62,.36,.17),.7,far=9,rocks=120,rs=(.1,.7)); V_=[]
    n,N,L=nodes('fog'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.86,.43,.10,1); t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.13; L.new(t.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0])
    for y in (5,8,12,17,23,30,39,50,64,80): o=grid('v',1,1,lambda a,b,y=y:((a-.5)*400,y+4,(b-.2)*200),n); o.visible_shadow=False; o.visible_diffuse=False
    S.cycles.transparent_max_bounces=24
    def move(u): y=u*2.2; look((.05*math.sin(u*7),y,1.7+.04*abs(math.sin(u*7))),(.8*math.sin(u*2.4),y+10,.5),22,.012*math.sin(u*9))
    return move
def cloudmat(n,A,B,C,sc=1):   # tall storm clouds
    m,N,L=nodes(n); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0; b.inputs['Subsurface Weight'].default_value=.35; b.inputs['Subsurface Radius'].default_value=(2,1.4,.8); g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=-7; r.inputs[2].default_value=9; q=N.new('ShaderNodeValToRGB'); k=q.color_ramp; k.elements[0].color=(*A,1); k.elements[1].color=(*C,1); z=k.elements.new(.5); z.color=(*B,1); L.new(g.outputs['Position'],s.inputs[0]); L.new(s.outputs[2],r.inputs[0]); L.new(r.outputs[0],q.inputs[0]); L.new(q.outputs[0],b.inputs['Base Color']); return m
def veil(c,ys=(26,34,43,53,64,77,92,110,132),a=.15):   # haze that hides the distance
    n,N,L=nodes('fog'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=a; L.new(t.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0])
    for y in ys: o=grid('v',1,1,lambda p,q,y=y:((p-.5)*700,y+26,(q-.4)*300),n); o.visible_shadow=False; o.visible_diffuse=False
    S.cycles.transparent_max_bounces=24
def clouds(A,B,C,sky,sunc,fall=1,sunp=(-8,16,7),bolt=0):   # falling towards a sea of clouds
    def f():
        reset(None,1,color=sky); light('SUN',sunp,4,sunc,.05,(0,0,0)); m=cloudmat('cl',A,B,C)
        def h(x,y): v=V((x*.035,y*.035,1)); n=noise.fractal(v*.8,1,2,2); w=v+V((noise.noise(v*3),noise.noise(v*3+V((5,5,5))),0))*.10; return 8*n+9*abs(noise.noise(w*1.9+V((4,2,0))))+4.2*abs(noise.noise(w*5))+1.9*abs(noise.noise(w*12))+.8*abs(noise.noise(w*28))-5
        grid('c',620,620,lambda a,b:(lambda x,y:(x,y,h(x,y)))((a-.5)*230,(b-.1)*230),m); veil(sky); l=light('POINT',(18,60,2),0,(.6,.75,1),3)
        def move(u): z=30-21*u*fall; look((1.2*math.sin(u*3),u*26,z),(3*math.sin(u*2),u*26+30,z-15+7*u),22,.08*math.sin(u*5)); l.data.energy=bolt if bolt and int(u*100) in (31,33,34,62,63,66) else 0
        return move
    return f
def chunks():   # inside the rings: blocks of ice
    reset(STARS,.9); light('SUN',(-8,-3,3.2),4.6,(1,.98,.95),.004,(0,0,0)); saturn((60,250,-6),95,(.02,-.10),.03); m,_=pbr('moon_01',2,1.4,(2.6,2.6,2.6)); R=[rock(m,(0,0,0),1,i,4) for i in range(12)]; Q=[]
    for i in range(900):
        k=R[i%12]; o=bpy.data.objects.new('i',k.data); S.collection.objects.link(o); s=random.uniform(.3,1)**5*1.5+.03; o.scale=(s,s*.9,s*.8); o.rotation_euler=[random.uniform(0,6) for _ in 'xyz']; x=random.uniform(-34,34); y=random.uniform(3,95); o.location=(x if abs(x)>2.6+s else x+4*(1 if x>0 else -1),y,random.uniform(-1,1)*2.1-.6); Q.append((o,random.uniform(-1,1)))
    for k in R: k.location=(0,-500,0)
    def move(u):
        look((.4*math.sin(u*3),u*11,.35),(1.5,u*11+20,.3),22,.12*math.sin(u*2))
        for o,w in Q: o.rotation_euler.z+=w*.012
    return move
def titan_lake():
    reset(None,1,color=(.52,.27,.07)); light('SUN',(-3,-9,6),1.3,(1,.66,.3),.5,(0,0,0)); ground('gravelly_sand',14,(.50,.32,.17),.35,far=9,rocks=140,rs=(.05,.35),shore=1)
    m,N,L=nodes('lake'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.012,.006,.002,1); b.inputs['Roughness'].default_value=.05; b.inputs['Specular IOR Level'].default_value=.5; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; k=N.new('ShaderNodeBump'); k.inputs[0].default_value=.05; L.new(n.outputs[0],k.inputs['Height']); L.new(k.outputs[0],b.inputs['Normal']); grid('l',1,1,lambda a,b_:((a-.5)*400,-20+b_*72,.0),m)
    n,N,L=nodes('fog'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.55,.29,.08,1); t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.12; L.new(t.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0])
    for y in (14,20,28,38,50,65): o=grid('v',1,1,lambda a,b,y=y:((a-.5)*400,y+4,(b-.2)*200),n); o.visible_shadow=False; o.visible_diffuse=False
    S.cycles.transparent_max_bounces=24
    def move(u): look((.3*math.sin(u*2),-3+u*2.4,2.1),(.8*math.sin(u*2),12,.9),22,.01*math.sin(u*6))
    return move
def diamonds():   # crystals falling through the deep blue
    sky_mars(); k=[n for n in S.world.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp; k.elements[0].position=.32; k.elements[0].color=(.001,.008,.03,1); k.elements[1].position=.75; k.elements[1].color=(.05,.26,.55,1); [n for n in S.world.node_tree.nodes if n.type=='VALTORGB'][0].name='k'; m_=S.world.node_tree; a_=m_.nodes.new('ShaderNodeMath'); a_.operation='MULTIPLY_ADD'; a_.inputs[1].default_value=.5; a_.inputs[2].default_value=.5; sp=[n for n in m_.nodes if n.type=='SEPXYZ'][0]; m_.links.new(sp.outputs[2],a_.inputs[0]); m_.links.new(a_.outputs[0],m_.nodes['k'].inputs[0]); light('AREA',(0,2,16),2600,(.6,.8,1),9,(0,6,0)); light('POINT',(-5,1,3),500,(.8,.9,1),.4)
    m,N,L=nodes('dia'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.9,.96,1,1); b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=2.1; b.inputs['Roughness'].default_value=.0; S.cycles.max_bounces=8; S.cycles.transmission_bounces=6; S.cycles.glossy_bounces=4; P=[]
    v=[(math.cos(i*math.tau/8)*r,math.sin(i*math.tau/8)*r,z) for r,z in ((.56,.32),(1,0)) for i in range(8)]+[(0,0,-1.1)]; F=[tuple(range(8))]+[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[(8+i,8+(i+1)%8,16) for i in range(8)]; base=mesh('d',v,F,[(0,0)]*99,m,0)
    for i in range(230): o=bpy.data.objects.new('d',base.data); S.collection.objects.link(o); s=random.uniform(.06,.2)*(2.4 if i%14==0 else 1); o.scale=(s,s,s); o.rotation_euler=[random.uniform(0,6) for _ in 'xyz']; P.append((o,V((random.uniform(-7,7),random.uniform(1.2,14),random.uniform(-5,5))),random.uniform(-1,1)))
    base.location=(0,-99,0)
    def move(u):
        look((.2*math.sin(u*3),-1,0),(0,8,.3*math.sin(u*2)),26,.03*math.sin(u*4))
        for o,q,w in P: o.location=(q.x+.2*math.sin(u*4+q.y),q.y,(q.z+5-u*7)%10-5); o.rotation_euler.x+=w*.05; o.rotation_euler.z+=w*.04
    return move
def pluto(): return j_pluto()
def wide_pluto():
    j_pluto(); B=0
    def move(u): look((.05*math.sin(u*7),u*2.4,1.75+.05*abs(math.sin(u*7))),(1.6+.8*math.sin(u*2),u*2.4+10,2.1),22,.01*math.sin(u*9))
    return move
def wide_moon():
    j_moon()
    def move(u): look((0,u*2.4,1.75+.25*abs(math.sin(u*9))),(-1+.6*math.sin(u*2),u*2.4+10,1.4),22,.012*math.sin(u*9))
    return move
SHOTS=[(9,row),(6.5,near('mercury.jpg')),(7,merc),(6.5,near('venus_atmosphere.jpg',(1,.75,.35))),(7,venus),(6.5,near('mars.jpg',(1,.55,.35))),(7,near('jupiter.jpg',(1,.8,.6),d0=5.5,d1=1.75,spin=.35)),(9,clouds((.16,.05,.015),(.62,.36,.17),(.95,.86,.72),(.20,.22,.26),(1,.86,.68))),
(8,chunks),(7,titan_lake),(6.5,near('uranus.jpg',(.6,.95,1),ring=(.6,.65,.7),d0=6.5,d1=3)),(6.5,near('neptune.jpg',(.3,.55,1))),(7,diamonds),(6,wide_pluto),(6.5,near('sun.jpg',None,em=.9,d0=5,d1=2.3)),(6,wide_moon),(8,clouds((.004,.02,.08),(.04,.18,.42),(.55,.75,.95),(.03,.10,.24),(.75,.88,1),bolt=0)),
(8,clouds((.05,.016,.006),(.34,.15,.06),(.70,.45,.26),(.03,.012,.006),(1,.6,.35),.8,(-9,9,6),160000))]

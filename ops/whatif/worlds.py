# Surfaces and planets, true sizes only where said. JUMP shots 0-6 (tall), space shots from 7 (wide).
G=dict(earth=9.81,mars=3.71,moon=1.62,pluto=.62,enc=.113)
def body():   # the viewer's own shadow
    m,_,_=nodes('b'); P=[]
    for p,s in [((0,0,1.62),(.15,.17,.19)),((0,0,1.18),(.27,.18,.36)),((-.31,0,1.14),(.09,.1,.34)),((.31,0,1.14),(.09,.1,.34)),((-.11,0,.42),(.11,.12,.45)),((.11,0,.42),(.11,.12,.45))]:
        o=ball(1,m,p,24); o.scale=s; o.visible_camera=False; P.append((o,V(p)))
    return P
def disc(tex,p,r,rot=0,em=0,tilt=0):   # a world in the sky
    m,N,L=nodes(tex); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=1; t=img(N,'tex/'+tex); L.new(t.outputs[0],b.inputs['Base Color'])
    if em: L.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    o=ball(r,m,p,128); o.rotation_euler=(tilt,0,rot); return o
def halo(o,r,c,p=1.5):   # thin air around a planet
    m,N,L=nodes('h'); N.remove(N['Principled BSDF']); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.35; e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=p; t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); q=N.new('ShaderNodeValToRGB'); k=q.color_ramp; k.elements[0].position=.3; k.elements[0].color=(0,0,0,1); k.elements[1].color=(0,0,0,1); z=k.elements.new(.8); z.color=(.4,.4,.4,1); L.new(w.outputs['Facing'],q.inputs[0]); L.new(q.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); a=ball(r*1.022,m,o.location,128); a.visible_shadow=False; return a
def ground(mat,sc,tint,amp=1,size=170,craters=0,rocks=60,far=0,rs=(.05,.5),seg=420,bump=1.4,shore=0):
    m,_=pbr(mat,sc,bump,tint); C=[(random.uniform(-60,60),random.uniform(6,90),random.uniform(1.5,9)) for _ in range(craters)]
    def h(x,y):
        z=rough((x,y,0),.05,amp*1.6)+rough((x,y,5),.35,amp*.2)
        for a,b,r in C:
            d=math.hypot(x-a,y-b)/r
            if d<1.7: z+=r*.22*((d*d-1) if d<1 else .5*(1.7-d)**2*math.sin(min(1,(d-1)*4)*math.pi/2))
        z*=min(1,math.hypot(x,y)/9)**.7 if math.hypot(x,y)<9 else 1
        if shore: z+=.55*(lambda k:k*k*(3-2*k))(max(0,min(1,(9-y-1.5*noise.noise(V((x*.12,0,7))))/9)))-.16
        if far: z+=far*max(0,noise.noise(V((x*.022,y*.022,2)))+.25)*max(0,min(1,(y-45)/45))*(1+.6*noise.fractal(V((x,y,1))*.09,1,2,5))
        return z
    grid('g',seg,seg,lambda a,b:(lambda x,y:(x,y,h(x,y)))((a-.5)*size,(b-.12)*size),m); r,_=pbr(mat,1,bump,tint)
    for i in range(rocks): x,y=random.uniform(-22,22),random.uniform(2.2,46); s=random.uniform(*rs)**1.3; rock(r,(x,y,h(x,y)+s*.1),s,i,4)
    return h
def jump(g,v=3.13,t0=.13,dur=6,yaw=0,look0=(-.32,),fwd=.5,lens=20,free=False,T=None):   # eyes 1.7 m; the same push everywhere, real gravity; T = seconds shown of a long jump (time-lapse)
    B=body(); fly=2*v/g if not free else 0
    def move(u):
        t=(u-t0)*dur; k=(fly/T if T else 1); q=max(0,t)*k; z=0
        if t<0: z=-.33*math.sin(max(0,min(1,(t+t0*dur)/(t0*dur)))*math.pi)**2
        elif free: z=v*q
        elif q<fly: z=v*q-g*q*q/2
        else: z=-.28*math.exp(-(q-fly)/k*4)*math.sin(min(math.pi,(q-fly)/k*7))
        y=fwd*(q if free else min(q,fly))/(1 if free else max(1,fly*.45)); p=V((.03*math.sin(u*9),y,1.7+z)); dn=look0[0]-min(.75,z*.05 if not free else z*.03)
        look(p,p+V((math.sin(yaw+.05*math.sin(u*5)),math.cos(yaw),dn)),lens,.025*math.sin(u*7))
        for o,q0 in B: o.location=q0+V((0,y,z))
    return move
STARS=D+'tex/8k_stars_milky_way.jpg'
def j_earth(): reset(D+'ph/fouriesburg_mountain_midday.hdr',.42,200); light('SUN',(5,-9,7),4.2,(1,.95,.86),.01,(0,0,0)); ground('aerial_grass_rock',16,(.50,.62,.36),.5,rocks=26,rs=(.05,.3)); return jump(9.81,dur=4,t0=.25)
def sky_mars():
    reset(None,1,color=(.62,.40,.25)); w=S.world.node_tree; N,L=w.nodes,w.links; c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); r=N.new('ShaderNodeValToRGB'); k=r.color_ramp; k.elements[0].position=.0; k.elements[0].color=(.80,.52,.33,1); k.elements[1].position=.6; k.elements[1].color=(.36,.20,.12,1); L.new(c.outputs['Generated'],s.inputs[0]); L.new(s.outputs[2],r.inputs[0]); L.new(r.outputs[0],N['Background'].inputs[0])
def j_mars(): sky_mars(); S.world.node_tree.nodes['Background'].inputs[1].default_value=.55; light('SUN',(5,-9,7),4,(1,.86,.72),.007,(0,0,0)); ground('rocks_ground_02',24,(1.5,.72,.42),1,far=16,rocks=110,craters=2); return jump(3.71,dur=4,t0=.2)
def j_moon(): reset(None,0); light('SUN',(6,-9,5),6,(1,1,1),.005,(0,0,0)); ground('moon_01',22,(.8,.8,.82),.8,craters=34,far=12,rocks=80); o=disc('8k_earth_daymap.jpg',(-30,190,44),13,2.2,.15); halo(o,13,(.3,.55,1),1); return jump(1.62,dur=5.4,t0=.14,fwd=.8)
def j_pluto(): reset(STARS,1.1); light('SUN',(-8,-5,3.4),4.5,(1,.96,.9),.002,(0,0,0)); ground('snow_field_aerial',9,(.95,.74,.60),.9,far=26,rocks=70,rs=(.05,.45)); disc('moon.jpg',(30,200,42),15,1,.03); return jump(.62,dur=5.6,t0=.12,fwd=.5,T=4.7)
def saturn(p,r,tilt=(.38,.12),em=.12):
    o=disc('saturn.jpg',p,r,0,em); o.rotation_euler=(tilt[0],tilt[1],0); m,N,L=nodes('ring'); b=N['Principled BSDF']; u=N.new('ShaderNodeTexCoord'); t=img(N,'tex/saturn_ring.png'); L.new(u.outputs['UV'],t.inputs[0]); L.new(t.outputs[0],b.inputs['Base Color']); L.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em; L.new(t.outputs[1],b.inputs['Alpha']); b.inputs['Roughness'].default_value=1
    g=grid('ring',360,8,lambda a,b_:(lambda R,A:(R*math.cos(A),R*math.sin(A),0))(r*(1.24+1.03*b_),a*math.tau),m,lambda a,b_:(.002+.996*b_,.5)); g.location=p; g.rotation_euler=(tilt[0],tilt[1],0); return o,g
def j_enc():
    reset(STARS,1.1); light('SUN',(-9,-4,3.6),4.6,(1,.98,.95),.003,(0,0,0)); ground('snow_field_aerial',8,(.95,1,1.06),.6,far=12,rocks=90,craters=4); saturn((-6,230,52),40,(-.28,.25),.10)
    for x in (-30,14,44):   # jets of ice
        m,N,L=nodes('jet'); N.remove(N['Principled BSDF']); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.75,.88,1,1); e.inputs[1].default_value=.9; t=N.new('ShaderNodeBsdfTransparent'); q=N.new('ShaderNodeMixShader'); c=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); a=N.new('ShaderNodeMath'); a.operation='POWER'; a.inputs[1].default_value=1.9; w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.72; f=N.new('ShaderNodeMath'); f.operation='SUBTRACT'; f.inputs[0].default_value=1; z=N.new('ShaderNodeMath'); z.operation='MULTIPLY'; y=N.new('ShaderNodeMath'); y.operation='SUBTRACT'; y.inputs[0].default_value=1; k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=.4
        L.new(c.outputs['UV'],s.inputs[0]); L.new(s.outputs[1],y.inputs[1]); L.new(y.outputs[0],a.inputs[0]); L.new(w.outputs['Facing'],f.inputs[1]); L.new(f.outputs[0],z.inputs[0]); L.new(a.outputs[0],z.inputs[1]); L.new(z.outputs[0],k.inputs[0]); L.new(k.outputs[0],q.inputs[0]); L.new(t.outputs[0],q.inputs[1]); L.new(e.outputs[0],q.inputs[2]); L.new(q.outputs[0],N['Material Output'].inputs[0]); o=grid('jet',48,30,lambda a_,b_,x=x:(lambda R:(x+R*math.cos(a_*math.tau),125+R*math.sin(a_*math.tau),2+70*b_))(.8+17*b_**1.15),m); o.visible_shadow=False
    return jump(.113,dur=5.6,t0=.12,fwd=.35,T=8.5)
def comet_rock(s=1):   # a 4-km duck made of dust and ice, much smaller here so that the way up can be seen
    m,_=pbr('rock_face_03',(26,14),1.5,(.26,.31,.38)); o=ball(1,m,(0,0,0),400)
    for v in o.data.vertices:
        c=v.co.copy(); n=1+.5*noise.fractal(c*1.3+V((3,1,0)),1,2,6)+.10*noise.fractal(c*6,1,2,5)-.34*math.exp(-((c.x-.15)/.26)**2); v.co=V((c.x*1.65,c.y,c.z*.86))*n*s
    return o
def j_comet(tease=0):
    reset(STARS,1.1); light('SUN',(-7,-5,6),9,(1,.98,.95),.004,(0,0,0)); o=comet_rock(60); P=snow(240,(14,14,14),(.004,.02)); B=body(); bpy.context.view_layer.update(); hit=o.ray_cast(V((52,0,200)),V((0,0,-1)))[1]; r,_=pbr('rock_face_03',1,1.6,(.32,.3,.28)); [rock(r,o.ray_cast(V((hit.x+x,hit.y+y,200)),V((0,0,-1)))[1],random.uniform(.08,.5),i,3) for i,(x,y) in enumerate((random.uniform(-7,7),random.uniform(1.6,14)) for _ in range(34))]
    def move(u):
        e=max(0,u-(.0 if tease else .14))/(1 if tease else .86); z=170*e**1.9+(14*e+7 if tease else 9*e)-(0 if tease else .33*math.sin(max(0,min(1,u/.14))*math.pi)**2); p=hit+V((0,-z*.42,1.7+z)); a=sm(min(1,e*1.8)); look(p,V((hit.x+10*a+.2*math.sin(u*5),(hit.y+7)*(1-a),hit.z*(1-a)+(.4 if e<.02 else 0))),20,.35*e)
        for b,q in B: b.location=q+hit+V((0,-z*.42,z))
        for s,q,f in P: s.location=p+V(((q.x+u*2+f)%14-7,q.y,(q.z-u*3)%14-7))
    return move
def snow(n,box,sz):
    m,N,L=nodes('snow'); b=N['Principled BSDF']; b.inputs['Emission Color'].default_value=(.8,.85,.9,1); b.inputs['Emission Strength'].default_value=.4; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); k=bpy.context.object; k.data.materials.append(m); P=[]
    for i in range(n): o=bpy.data.objects.new('s',k.data); S.collection.objects.link(o); o.scale=[random.uniform(*sz)]*3; P.append((o,V([random.uniform(-b/2,b/2) for b in box]),random.uniform(0,6)))
    k.location=(0,0,-9999); return P
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
SHOTS=[(4,lambda:j_comet(1)),(4,j_earth),(4,j_mars),(5.4,j_moon),(5.6,j_pluto),(5.6,j_enc),(7,j_comet)]

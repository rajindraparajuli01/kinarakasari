sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def orbit():   # the view from 250 miles
    reset(D+'tex/8k_stars_milky_way.jpg',.3); E,C,A=earth(air=.6); light('SUN',(-6,-3,3),4,(1,.97,.92),.01,(0,0,0)); B=ball(1.0605,A.data.materials[0].copy()) if 0 else None
    def move(u): E.rotation_euler.z=C.rotation_euler.z=1.1+u*.16; C.rotation_euler.z+=u*.01; look((0,-1.32,.02),(.75,-.72,.42),26,-.12)
    return move
def drop():   # the planet comes closer
    reset(D+'tex/8k_stars_milky_way.jpg',.3); E,C,A=earth(air=.5); light('SUN',(-6,-4,4),4.2,(1,.97,.92),.01,(0,0,0))
    def move(u): E.rotation_euler.z=C.rotation_euler.z=2.6; d=2.9-1.62*u**1.4; look((.15*math.sin(u*4),-d,.35*(1-u)),(.12*math.sin(u*5),0,.1),30,u*.7)
    return move
def water(name,col,ro=.06):
    m,N,L=nodes(name); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=ro; b.inputs['IOR'].default_value=1.33; b.inputs['Specular IOR Level'].default_value=.6; return m
def sea():   # out of the sky onto the open ocean
    reset(D+'ph/drakensberg_solitary_mountain_puresky.hdr',1,90); light('SUN',(-6,14,7),3,(1,.86,.66),.01,(0,0,0)); bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; q=o.modifiers.new('o','OCEAN'); q.geometry_mode='GENERATE'; q.repeat_x=q.repeat_y=4; q.resolution=q.viewport_resolution=17; q.spatial_size=60; q.wave_scale=1.5; q.choppiness=1.1; q.wind_velocity=11; q.random_seed=3; o.data.materials.append(water('w',(.004,.03,.05))); o.location=(-90,-60,0); bpy.ops.object.shade_smooth()
    def move(u): q.time=u*5; z=46*(1-u)**1.7+1.4; look((0,-30+u*26,z),(0,40-u*8,-6+u*7),22,.06*math.sin(u*7))
    return move
def snow(n,box,sz=(.002,.009)):   # drifting particles in the light of the lamp
    m,N,L=nodes('snow'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.8,.9,1,1); b.inputs['Emission Color'].default_value=(.35,.6,.8,1); b.inputs['Emission Strength'].default_value=.25; P=[]
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); k=bpy.context.object; k.data.materials.append(m)
    for i in range(n): o=bpy.data.objects.new('s',k.data); S.collection.objects.link(o); o.scale=[random.uniform(*sz)]*3; o.location=[random.uniform(-b,b) for b in box]; P.append((o,o.location.copy(),random.uniform(0,6)))
    k.location=(0,-999,0); return P
def fogbox(c,d):   # thick water: light fades with distance
    w=S.world.node_tree; v=w.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value=(*c,1); v.inputs['Density'].default_value=d; w.links.new(v.outputs[0],w.nodes['World Output'].inputs['Volume']); S.cycles.volume_bounces=0
def dark():   # sinking through black water
    reset(None,1,color=(.001,.009,.024)); P=snow(1300,(6,7,5),(.004,.016)); l=light('POINT',(0,-7,1.5),4200,(.7,.9,1),.1)
    def move(u):
        look((0,-7.5,0),(.3*math.sin(u*3),0,-1.2),24,.05*math.sin(u*5))
        for o,p,f in P: o.location=(p.x+.12*math.sin(u*4+f),p.y,(p.z+5+u*9)%10-5)
    return move
def wall():   # down along the cliff of the trench
    reset(None,1,color=(.0008,.007,.018)); m,_=pbr('rock_face_03',(3,6),1.6,(.5,.68,.8)); grid('w',160,420,lambda a,b:(lambda p:(p[0],p[1]+rough(p,.16,3.2)+rough(p,.8,.5),p[2]))(((a-.5)*34,4,-b*64+12)),m); P=snow(260,(4,3,40),(.003,.012)); l=light('SPOT',(0,0,0),9000,(.5,.8,1),.2); l.data.spot_size=1.5; l.data.spot_blend=.8
    def move(u): z=6-38*u; look((1.2*math.sin(u*3),-6.5,z),(-.5+math.sin(u*2),4,z-5.5),22,.05*math.sin(u*6)); l.location=(cam.location.x+.8,-6.6,z+1); l.rotation_euler=(V((0,4,z-4.5))-l.location).to_track_quat('-Z','Y').to_euler()
    return move
def bottom():   # the deepest floor on Earth
    reset(None,1,color=(.0006,.005,.013)); m,_=pbr('snow_02',9,1.2,(.42,.36,.26)); grid('g',300,300,lambda a,b:(lambda x,y:(x,y,rough((x,y,0),.12,1.3)+rough((x,y,3),.9,.12)))((a-.5)*50,(b-.5)*50),m); r,_=pbr('rock_face_03',1,1.2,(.5,.48,.42)); [rock(r,(random.uniform(-8,8),random.uniform(-3,18),random.uniform(-.2,.2)),random.uniform(.08,.45),i,4) for i in range(34)]; P=snow(420,(5,8,3)); l=light('SPOT',(0,0,0),3600,(.6,.86,1),.15); l.data.spot_size=1.35; l.data.spot_blend=.9
    def move(u):
        look((.6*math.sin(u*2),-9+7*u,3.6-1.5*sm(u)),(.3,3+7*u,.1),24,.03*math.sin(u*5)); l.location=(cam.location.x+.9,cam.location.y-.2,cam.location.z+.7); l.rotation_euler=(V((0,cam.location.y+8,-.1))-l.location).to_track_quat('-Z','Y').to_euler()
        for o,p,f in P: o.location=(p.x+.1*math.sin(u*3+f),p.y,p.z+2.4-u*.5)
    return move
SHOTS=[(12,orbit),(9,drop),(9,sea),(12,dark),(11,wall),(12,bottom)]

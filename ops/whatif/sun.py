# "What if the Sun disappeared?": tall shots; sunw.py = the same scenes, wide
exec(open(D+'worlds.py').read().split('SHOTS=')[0])
def skies(day,s=.42,rot=200):   # daylight sky and the Milky Way in one world: mix 0 = day, 1 = stars
    reset(day,s,rot); w=S.world.node_tree; N,L=w.nodes,w.links; b=N['Background']; e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(STARS); q=N.new('ShaderNodeTexCoord'); m=N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(-.75,.9,1.5708); L.new(q.outputs['Generated'],m.inputs[0]); L.new(m.outputs[0],e.inputs[0]); g=N.new('ShaderNodeBackground'); g.inputs[1].default_value=9; L.new(e.outputs[0],g.inputs[0]); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=0; L.new(b.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['World Output'].inputs[0]); return x.inputs[0]
def lightsout(at=.42,up=.25):   # a sunny meadow, and somebody switches the Sun off
    def f():
        mix=skies(D+'ph/fouriesburg_mountain_midday.hdr'); l=light('SUN',(5,-9,7),4.2,(1,.95,.86),.01,(0,0,0)); k=light('SUN',(-4,-3,9),0,(.45,.6,1),.4,(0,0,0)); ground('aerial_grass_rock',16,(.50,.62,.36),.5,rocks=26,rs=(.05,.3),far=10)
        def move(u):
            o=sm((u-at)/.05); mix.default_value=o; l.data.energy=4.2*(1-o); k.data.energy=2.2*o; a=sm((u-.3)/.6); look((0,u*1.2,1.7),(.5*math.sin(u*3),12,1.0+up*14*a),20,.01*math.sin(u*8))
        return move
    return f
def globe(ice=0):   # real colours by day, real city lights by night
    m,N,L=nodes('g'); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.55; t=img(N,'tex/8k_earth_daymap.jpg'); c=t.outputs[0]
    if ice: x=N.new('ShaderNodeMixRGB'); x.inputs[0].default_value=ice; x.inputs[2].default_value=(.70,.82,.95,1); L.new(c,x.inputs[1]); c=x.outputs[0]
    L.new(c,b.inputs['Base Color']); n=img(N,'tex/8k_earth_nightmap.jpg'); p=N.new('ShaderNodeMixRGB'); p.blend_type='MULTIPLY'; p.inputs[0].default_value=1; p.inputs[2].default_value=(1,.72,.38,1); L.new(n.outputs[0],p.inputs[1]); L.new(p.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=0; o=ball(1,m,seg=256)
    m2,N,L=nodes('c'); q=N['Principled BSDF']; q.inputs['Base Color'].default_value=(1,1,1,1); q.inputs['Roughness'].default_value=1; L.new(img(N,'tex/8k_earth_clouds.jpg',1).outputs[0],q.inputs['Alpha']); C=ball(1.006,m2) if not ice else None
    return o,C,b.inputs['Emission Strength']
def earth_off():   # seen from space: the day side goes black and the cities stay
    reset(STARS,.9); l=light('SUN',(-3.5,-6,2.5),4.6,(1,.97,.93),.006,(0,0,0)); o,C,e=globe(); h=halo(o,1,(.12,.4,1),.8); es=[n for n in h.data.materials[0].node_tree.nodes if n.type=='EMISSION'][0].inputs[1]; k=light('SUN',(6,-3,3),0,(.4,.55,1),.2,(0,0,0)); w=1.0 if os.environ.get('WIDE') else 1.45
    def move(u):
        q=sm((u-.38)/.06); l.data.energy=4.6*(1-q); e.default_value=5*q; es.default_value=.8*(1-q)+.06*q; k.data.energy=.05*q; o.rotation_euler=(.35,0,-1.55+u*.22); C.rotation_euler=(.35,0,-1.55+u*.26); d=(3.5-.75*u)*w; look((d*.12,-d,.25*d),(0,0,-.12 if w>1 else 0),32)
    return move
def sun_off():   # the Sun behind the Earth, then nothing
    reset(STARS,.7); s,N,L=nodes('sun'); N.remove(N['Principled BSDF']); em=N.new('ShaderNodeEmission'); t=img(N,'tex/sun.jpg'); em.inputs[1].default_value=3; tn=N.new('ShaderNodeMixRGB'); tn.blend_type='MULTIPLY'; tn.inputs[0].default_value=1; tn.inputs[2].default_value=(1,.5,.09,1); L.new(t.outputs[0],tn.inputs[1]); L.new(tn.outputs[0],em.inputs[0]); L.new(em.outputs[0],N['Material Output'].inputs[0]); a=ball(9,s,(-5 if os.environ.get('WIDE') else -1.5,62,9)); o,C,e=globe(); h=halo(o,1,(.12,.4,1),.35); es=[n for n in h.data.materials[0].node_tree.nodes if n.type=='EMISSION'][0].inputs[1]; l=light('SUN',(-3,9,1.8),6,(1,.93,.8),.02,(0,0,0))
    def move(u):
        q=sm((u-.5)/.04); em.inputs[1].default_value=2.2*(1-q); es.default_value=.35*(1-q)+.03*q; l.data.energy=6*(1-q); e.default_value=1.2+4*q; a.rotation_euler.z=u*.15; o.rotation_euler=(.3,0,2.2+u*.15); C.rotation_euler=(.3,0,2.2+u*.18); look((1.2-u*.5,-4.6+u*.5,.5),(.2,0,.55 if os.environ.get('WIDE') else .95),30)
    return move
def icy(tint=(.62,.74,.92),amp=.9,far=22,star=9,sun=2.6,flakes=0,walk=2.2,rocks=70,hz=.12,extra=None):   # frozen land under the stars
    def f():
        reset(STARS,star,30); w=S.world.node_tree; mp=[n for n in w.nodes if n.type=='MAPPING'][0]; mp.inputs['Rotation'].default_value=(-.38,.9,1.5708); light('SUN',(-6,2,5),sun,(.55,.70,1),.3,(0,0,0)); h=ground('snow_field_aerial',9,tint,amp,far=far,rocks=rocks,rs=(.05,.5)); P=snow(flakes,(16,16,10),(.006,.02)) if flakes else []; extra and extra(h)
        def move(u):
            y=u*walk; z=1.7+.045*abs(math.sin(y*3.2)); p=V((.05*math.sin(y*3.2),y,z)); look(p,(.9*math.sin(u*2.2),y+10,z+10*hz),22,.01*math.sin(u*9))
            for s,q,a in P: s.location=p+V(((q.x+.3*math.sin(u*4+a))%16-8,(q.y%16)-6,(q.z-u*3.2)%10-4))
        return move
    return f
def cabin(h):   # the last warm window
    m,_=pbr('dry_ground_01',1.2,1,(.20,.13,.09)); r,_=pbr('snow_field_aerial',1,1,(.8,.88,1)); x,y=1.6,13; z=h(x,y)-.3
    def box(p,s,mt): bpy.ops.mesh.primitive_cube_add(size=1,location=p); o=bpy.context.object; o.scale=s; o.data.materials.append(mt); return o
    box((x,y,z+1.35),(4.6,3.6,2.7),m); g=glow((1,.62,.24),9)
    for a in (-1.1,1.1): box((x+a,y-1.82,z+1.55),(.95,.06,.95),g); box((x+a,y-1.86,z+1.55),(.06,.06,.95),m); box((x+a,y-1.86,z+1.55),(.95,.06,.06),m)
    for sg in (-1,1): o=box((x+sg*1.32,y,z+3.35),(3.1,4.3,.28),r); o.rotation_euler=(0,sg*.55,0)
    mesh('gable',[(x-2.3,y-1.8,z+2.7),(x+2.3,y-1.8,z+2.7),(x,y-1.8,z+4.1)],[(0,1,2)],[(0,0),(1,0),(.5,1)],m); box((x+1.3,y+.4,z+4.2),(.5,.5,1.4),m)
    light('AREA',(x,y-2.3,z+1.5),130,(1,.62,.28),1.6,(x,y-9,z))
def rogue():   # a white, dead Earth between the stars
    reset(STARS,5,40); [n for n in S.world.node_tree.nodes if n.type=='MAPPING'][0].inputs['Rotation'].default_value=(.1,.7,1.5708); light('SUN',(-6,-2.5,3),1.3,(.55,.72,1),.1,(0,0,0)); o,C,e=globe(.62); w=1.0 if os.environ.get('WIDE') else 1.5
    def move(u): o.rotation_euler=(.3,0,-1.65+u*.2); d=(2.6+2.4*u)*w; look((-.5*d*.3,-d,.2*d),(.5*(1-u),0,.05),30,.03*math.sin(u*3))
    return move
def giant_off():   # Jupiter still shines, long after the Sun is gone
    reset(STARS,1.0); l=light('SUN',(-6,-5,2),4.4,(1,.97,.93),.006,(0,0,0)); o=disc('jupiter.jpg',(0,0,0),1,0,0,.05)
    def move(u): l.data.energy=4.4*(1-sm((u-.6)/.06)); o.rotation_euler.z=2+u*.25; look((.6,-3.9+u*.5,.4),(.1,0,0),32)
    return move
SHOTS=[(5,lightsout(.42)),(6,earth_off),(5,sun_off),(6,icy(rocks=90)),(6,icy(extra=cabin,far=14,rocks=30,walk=2.6,flakes=120,hz=.05)),(6,icy((.50,.68,1.0),1.1,26,9,2.4,420,1.6)),(6,rogue)]

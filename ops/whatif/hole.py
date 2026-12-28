sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def ground(m,R,amp):
    def pos(a,b):
        t=a*math.tau; r=R*.98+(60**b-1)*1.2; q=V((math.cos(t)*r,math.sin(t)*r,0)); e=1+rough(q*1.0,.9,.3)*max(0,1-b*5); return (q.x*e,q.y*e,rough(q,.35,amp)*min(1,b*6)-.35*max(0,1-b*14))
    return grid('ground',220,160,pos,m,lambda a,b:(math.cos(a*math.tau)*(60**b)*.35,math.sin(a*math.tau)*(60**b)*.35))
def edge():   # walk to the edge, look down, fall in
    reset(D+'ph/fouriesburg_mountain_midday.hdr',.9,40); light('SUN',(6,-4,9),3.2,(1,.93,.8),.01,(0,0,0)); g,_=pbr('aerial_grass_rock',1,1.2); ground(g,2.2,.35); w,_=pbr('rock_wall_08',(3,9),1.4); tube(2.2,-60,-.1,w,.5); r,_=pbr('rocks_ground_02',2)
    for i in range(46): t=random.uniform(0,6.28); d=random.uniform(2.35,3.6); rock(r,(math.cos(t)*d,math.sin(t)*d,.0),random.uniform(.05,.17),i,3)
    [light('POINT',(0,0,z),e,(1,.3,.06),1) for z,e in ((-7,260),(-16,900),(-28,2200),(-42,7000))]; light('SUN',(1,-2,9),1.6,(1,.95,.85),.05,(0,0,0)); ball(1.9,glow((1,.28,.04),9),(0,0,-58),32)
    def move(u):
        a=sm(u/.62); f=max(0,(u-.66)/.34); look((0,-5.4+3.3*a+2.0*sm(f*1.3),1.7-f*f*5.5),(0,2.5-2.4*a,-.4-9*a-9*f),20,.05*math.sin(u*9))
    return move
def fall():   # through the rock, faster and hotter
    reset(None,0); w,mp=pbr('rock_wall_08',(3,12),1.5); tube(2.1,-140,12,w,.55,.6,seg=(120,760)); r,_=pbr('rock_face_03',2,1.2); R=[rock(r,(random.uniform(-1.4,1.4),random.uniform(-1.4,1.4),-8-i*5.2),random.uniform(.07,.2),i,3) for i in range(20)]
    for z in range(-130,0,13): light('POINT',(random.uniform(-1,1),random.uniform(-1,1),z),420-z*9,(1,.42-.0016*-z,.1),.5)
    ball(2.6,glow((1,.4,.08),16),(0,0,-139),32); key=light('POINT',(0,0,0),190,(1,.86,.7),.4)
    def move(u):
        z=6-95*u*(.45+.55*u); look((.35*math.sin(u*7),.3*math.cos(u*6),z),(.5*math.sin(u*5),.5*math.cos(u*4),z-9),17,u*1.1); key.location=(0,0,z+.4)
        for i,o in enumerate(R): o.rotation_euler=(u*5+i,u*4,i)
    return move
def inside(big=0,swing=0):   # cutaway of the real planet, a light travels through the shaft
    def b():
        reset(D+'tex/8k_stars_milky_way.jpg',.35); E,C,A=earth(True); light('SUN',(-3,-6,4),4.2,(1,.97,.92),.01,(0,0,0)); 
        ly=[(1,.965,(.35,.16,.08),(.9,.3,.05),.6,14,.62),(.965,.78,(.8,.06,.01),(1,.2,.02),1.3,9,.5),(.78,.55,(1,.09,.01),(1,.32,.04),2.2,7,.47),(.55,.2,(1,.3,.03),(1,.62,.16),4,5,.42),(.2,.0,(1,.6,.2),(1,.9,.62),9,4,.35)]
        for s in (-1,1):
            for k,(o,i,c1,c2,p,sc,cr) in enumerate(ly):
                m,_=fire(f'l{k}{s}',c1,c2,sc,p*.32,cr); grid('d',120,3,lambda a,b,s=s,o=o,i=i:(lambda t,r:(s*math.cos(t)*r*.7071,-math.cos(t)*r*.7071,math.sin(t)*r))((a-.5)*math.pi,i+(o-i)*b),m)
        dk=glow((.006,.003,.002),1); [grid('h',1,1,lambda a,b,s=s:(s*a*.028*.7071,-a*.028*.7071-.004,(b-.5)*2.0),dk) for s in (-1,1)]
        P=ball(.02,glow((1,.93,.75),60),seg=24); pl=light('POINT',(0,0,0),1.6,(1,.85,.6),.03); T=[ball(.013*(1-i/16),glow((1,.7,.3),18*(1-i/14)),seg=12) for i in range(13)]
        def move(u):
            h=lambda q:1.02*math.cos(math.pi*q*3) if swing else 1.15-1.17*max(0,q)**1.7
            for o,q in [(P,u),(pl,u)]+[(t,u-(i+1)*.011) for i,t in enumerate(T)]: o.location=(0,-.05,h(q))
            E.rotation_euler.z=C.rotation_euler.z=0; an=-.42+.5*u if not swing else .35-.45*u; d=4.5-1.1*sm(u) if not swing else 4.2; look((math.sin(an)*d,-math.cos(an)*d,.75),(0,0,-.42),34)
        return move
    return b
def centre():   # hanging still in a cave of molten iron
    reset(None,0); m,mp=fire('wall',(1,.08,.004),(1,.42,.05),.42,.95,.52)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=9); o=bpy.context.object
    for v in o.data.vertices: v.co*=1+rough(v.co,.28,.35)
    bpy.ops.object.shade_smooth(); o.data.materials.append(m); r,_=pbr('rock_face_03',2,1.3); R=[(rock(r,V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()*random.uniform(2.2,5.2),random.uniform(.1,.5),i,4),random.random()) for i in range(38)]
    light('POINT',(0,0,0),170,(1,.85,.7),.6); light('AREA',(3,-5,6),300,(1,.5,.2),3,(0,0,0))
    def move(u):
        a=u*.9; look((.5*math.sin(a*2),-.5,.1),(math.sin(a)*4,math.cos(a)*4,1.2*math.sin(u*3)),19,u*1.4-.5)
        for i,(k,s) in enumerate(R): k.rotation_euler=(u*(1+s),u*s*2+i,i)
    return move
def out():   # up to the other side, a stop in the light, and down again
    reset(D+'ph/drakensberg_solitary_mountain_puresky.hdr',.9,120); light('SUN',(-5,3,7),3,(1,.95,.86),.01,(0,0,0)); g,_=pbr('snow_02',1.2,1.3); ground(g,2.2,.5); w,_=pbr('rock_wall_08',(3,9),1.4,(.72,.86,1)); tube(2.2,-60,-.1,w,.5); [light('POINT',(0,0,z),500,(.55,.8,1),1) for z in (-4,-11,-19,-30)]; r,_=pbr('snow_02',1,1)
    for i in range(40): t=random.uniform(0,6.28); d=random.uniform(2.3,3.5); rock(r,(math.cos(t)*d,math.sin(t)*d,0),random.uniform(.08,.3),i,3)
    def move(u):
        if u<.5: k=1-(1-u/.5)**2; z=-13+14.4*k
        elif u<.72: z=1.4+.04*math.sin(u*30)
        else: z=1.4-13*((u-.72)/.28)**2
        t=sm((u-.3)/.2)-0; q=sm((u-.66)/.12); look((.2*math.sin(u*6),-.6,z),(0,.6+7*t-6.2*q,z+9-9.2*t-9*q),19,.06*math.sin(u*8))
    return move
def core():
    reset(D+'tex/8k_stars_milky_way.jpg',.25); m,mp=fire('sun',(1,.12,.006),(1,.45,.06),2.6,1.25,.5); o=ball(1,m,(0,0,.45),256); h=fire('halo',(1,.1,0),(1,.3,.03),2,1,.4)
    P=[(ball(random.uniform(.004,.014),glow((1,.45,.08),9),seg=8),random.uniform(0,6.28),random.uniform(-1.2,1.2),random.random()) for _ in range(70)]
    def move(u):
        mp.inputs['Location'].default_value=(0,0,u*.35); o.rotation_euler.z=u*.5; look((math.sin(u*.5)*4.4*(1-.35*u),-math.cos(u*.5)*4.4*(1-.35*u),.3),(0,0,-.12),34)
        for p,a,e,s in P: d=1.02+((s+u*.9)%1)*.6; p.location=(math.cos(a)*math.cos(e)*d,math.sin(a)*math.cos(e)*d,.45+math.sin(e)*d)
    return move
SHOTS=[(5,edge),(4.6,fall),(5,inside()),(7,centre),(7,out),(6,inside(swing=1)),(6.4,core)]

# reusable cricket clips (Kina sport videos): 0 stumps hit, 1 ball on the grass, 2 dolly along the pitch, 3 bat, ball and stumps
R_=.0125; HGT=.711; GAPX=.0893
def look_s(p,t,l=50,f=None,fs=2.8):
    look(p,t,l)
    if f: cam.data.dof.use_dof=True; cam.data.dof.focus_distance=(V(f)-V(p)).length; cam.data.dof.aperture_fstop=fs
def grass(n=340,size=9,keep=lambda x,y:True):
    m,N,L=nodes('g'); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.55; i=N.new('ShaderNodeObjectInfo'); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.035,.11,.012,1); r.color_ramp.elements[1].color=(.10,.19,.03,1); L.new(i.outputs['Random'],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Subsurface Weight'].default_value=.15
    v=[];f=[];uv=[]
    for k in range(1500):
        x,y=random.uniform(-.17,.17),random.uniform(-.17,.17); a=random.uniform(0,6.28); h=random.uniform(.012,.026); w=.0011; bx,by=math.cos(a)*w,math.sin(a)*w; lx,ly=random.gauss(0,.008),random.gauss(0,.008); q=len(v)
        v+=[(x-bx,y-by,0),(x+bx,y+by,0),(x+bx*.7+lx*.4,y+by*.7+ly*.4,h*.6),(x-bx*.7+lx*.4,y-by*.7+ly*.4,h*.6),(x+lx,y+ly,h)]; f+=[(q,q+1,q+2,q+3),(q+3,q+2,q+4)]; uv+=[(0,0)]*7
    a=mesh('tuft',v,f,uv,m); a.location=(0,0,-5)
    k=0
    while k<n:
        x,y=random.uniform(-size,size)*random.random(),random.uniform(-size,size)*random.random(); k+=1
        if not keep(x,y): continue
        o=a.copy(); S.collection.objects.link(o); o.location=(x,y,0); o.rotation_euler[2]=random.uniform(0,6.28); o.scale=[random.uniform(.9,1.3)]*3
def ground():
    m,N,L=nodes('gr'); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.95; n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=8; r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.03,.075,.012,1); r.color_ramp.elements[1].color=(.075,.14,.028,1); t=N.new('ShaderNodeTexCoord'); L.new(t.outputs['Object'],n.inputs[0]); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    grid('field',2,2,lambda a,b:((a-.5)*160,(b-.5)*160,0),m)
def pitch():
    m,_=pbr('dry_ground_01',(3,22),.6,(1.15,1.05,.9)); grid('pitch',2,2,lambda a,b:((a-.5)*3.05,-2+b*24,.004),m)
    w,N,L=nodes('chalk'); N['Principled BSDF'].inputs['Base Color'].default_value=(.85,.85,.82,1); N['Principled BSDF'].inputs['Roughness'].default_value=1
    for x0,x1,y0,y1 in ((-1.83,1.83,1.2,1.25),(-1.32,1.32,-.025,.025),(-1.345,-1.295,-1.2,1.2),(1.295,1.345,-1.2,1.2)): grid('l',1,1,lambda a,b:(x0+(x1-x0)*a,y0+(y1-y0)*b,.007),w)
def wood(c=(1.25,1.05,.72)): m,_=pbr('oak_veneer_01',(1,2),.4,c); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.4; return m
def wicket(m,y=0):
    st=[];ba=[]
    for i in (-1,0,1):
        prof=[(0,-.2),(R_*1.45,-.2),(R_*1.45,HGT-.03),(R_*1.42,HGT-.008),(R_*1.1,HGT),(0,HGT-.002)]
        o=grid('s',28,5,lambda a,b,p=prof:(math.cos(a*math.tau)*p[round(b*5)][0],math.sin(a*math.tau)*p[round(b*5)][0],p[round(b*5)][1]),m); o.location=(i*GAPX*1.1,y,0); st.append(o)
    for s in (-1,1):
        pr=[(0,-.055),(.0045,-.055),(.0045,-.034),(.0085,-.027),(.0085,.022),(.005,.03),(.005,.055),(0,.055)]
        o=grid('b',20,7,lambda a,b,p=pr:(p[round(b*7)][1],math.cos(a*math.tau)*p[round(b*7)][0],math.sin(a*math.tau)*p[round(b*7)][0]),m); o.location=(s*GAPX*.55,y,HGT+.006); ba.append(o)
    return st,ba
def cball():
    m,_=pbr('leather_red_02',(5,3),.5,(.75,.10,.09)); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.18
    B=ball(.036,m,seg=96); w,N,L=nodes('thread'); N['Principled BSDF'].inputs['Base Color'].default_value=(.85,.8,.68,1); v=[];f=[];uv=[]
    for row in (-.0075,-.0045,-.0018,.0018,.0045,.0075):
        r=math.sqrt(.036**2-row**2)
        for k in range(78):
            a=(k+(.5 if row in(-.0045,.0045) else 0))/78*math.tau; q=len(v); da=.022
            for da_,dz in ((-da,-.0004),(da,-.0004),(da,.0004),(-da,.0004)): v.append((math.cos(a+da_)*(r+.0005),math.sin(a+da_)*(r+.0005),row+dz))
            f.append((q,q+1,q+2,q+3)); uv+=[(0,0)]*4
    o=mesh('seam',v,f,uv,w); o.modifiers.new('t','SOLIDIFY').thickness=.0009; o.parent=B; return B
SKY='ph/limpopo_golf_course.hdr'
off=lambda x,y:abs(x)>1.55 or y<-2
def hit():
    reset(D+SKY,1.0,60); ground(); pitch(); grass(260,7,off); light('SUN',(0,0,5),3.2,(1,.88,.7),.01,(1.2,1.5,0)); st,ba=wicket(wood()); B=cball(); o0=st[1].location.copy()
    dust,N,L=nodes('dust'); N['Principled BSDF'].inputs['Base Color'].default_value=(.45,.34,.22,1); bits=[(rock(dust,(0,0,-1),random.uniform(.0012,.004),k,1),V((random.gauss(0,.5),random.uniform(.2,1.6),random.uniform(.5,2.2)))) for k in range(70)]
    def mv(u):
        t=(u*3.2-1.0)*.16   # seconds of real time: about 6x slow motion; the ball arrives at t=0
        B.location=(.0+.02*t,-.055-9*(-t),.50-.9*(-t)) if t<0 else (.16*t*3,-.055-1.6*t,.50+.9*t-4.9*t*t); B.rotation_euler=(t*60,.5,.4)
        for i,s in enumerate(st):
            if t>0: k=(1.9,3.3,.5)[i]*t*(3.2 if i==1 else .55); s.rotation_euler=(-min(k,1.35),(.25,0,-.3)[i]*k*.5,0); s.location=(s.location.x if 0 else (i-1)*GAPX*1.1,(2.0*t if i==1 else 0),(.9*t-4.9*t*t if i==1 else 0))
        for i,b in enumerate(ba):
            if t>0: d=(-1,1)[i]; b.location=(d*GAPX*.55+d*.9*t,1.1*t,HGT+.006+2.6*t-4.9*t*t); b.rotation_euler=(t*31,t*17*d,t*23)
        for o,v in bits: o.location=(v.x*t,.0+v.y*t,.02+v.z*t-4.9*t*t) if t>0 else (0,0,-1)
        look_s((.55-.12*u,-1.25+.1*u,.36+.03*u),(.0,.1,.50),42,(0,0,.5),4)
    return mv
def lie():
    reset(D+SKY,1.0,200); ground(); grass(700,2.4); light('SUN',(0,0,5),3.4,(1,.85,.66),.01,(-1.6,1.4,3.6)); B=cball()
    def mv(u):
        x=-.16+.30*(1-(1-u)**2); B.location=(x,0,.045); B.rotation_euler=(1.35,x/.036,.5); look_s((x+.10+.05*u,-.33,.085),(x*.9+.02,0,.05),50,(x,0,.05),5.6)
    return mv
def dolly():
    reset(D+SKY,1.0,60); ground(); pitch(); grass(900,8,off); light('SUN',(0,0,5),3.2,(1,.88,.7),.01,(1.2,1.5,0)); wicket(wood()); B=cball(); B.location=(.42,-.9,.036); B.rotation_euler=(.9,.3,.2)
    return lambda u:look_s((.35-.35*u,-4.2+2.6*u,.16+.22*u),(0,0,.42),35,(0,0,.4),5)
def bat():
    reset(D+SKY,1.0,240); ground(); pitch(); grass(300,7,off); light('SUN',(0,0,5),3.2,(1,.88,.7),.01,(-1.3,1.3,2.6)); w=wood(); wicket(w); wb=wood((1.5,1.3,.98)); B=cball(); B.location=(-.17,-.34,.040); B.rotation_euler=(1.2,.3,.6)
    pr=[(-.054,.006),(-.048,-.004),(.048,-.004),(.054,.006),(.054,.016),(.022,.040),(0,.047),(-.022,.040),(-.054,.016)]
    def pos(a,b): q=pr[round(a*9)%9]; z=.56*b; k=1 if b<.93 else 1-(b-.93)*9; e=(.65 if b<.02 else 1); return (q[0]*max(k,.28)*e,q[1]*(1 if b<.93 else max(k,.4))*(.45+.55*min(1,b*2) if b<.5 else 1),z)
    bl=grid('blade',9,60,pos,wb,lambda a,b:(a*.3,b)); g,N,L=nodes('grip'); N['Principled BSDF'].inputs['Base Color'].default_value=(.02,.04,.16,1); N['Principled BSDF'].inputs['Roughness'].default_value=.6
    h=grid('handle',24,90,lambda a,b:(math.cos(a*math.tau)*(.0165+.0011*math.sin(b*180)),.016+math.sin(a*math.tau)*(.0165+.0011*math.sin(b*180)),.545+.29*b),g); h.parent=bl; bl.location=(.17,-.30,.006); bl.rotation_euler=(-.40,-.10,.12)
    return lambda u:look_s((-.55+1.0*u,-1.65,.42-.06*u),(.02,-.12,.36),42,(.05,-.25,.4),5)
SHOTS=[(3.2,hit),(2,lie),(2.8,dolly),(2.8,bat)]

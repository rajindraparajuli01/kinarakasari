# reusable paper boat on a rain stream (Kina nostalgia videos): one tall shot
def paper():
    m,N,L=nodes('paper'); b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.85; t=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Object'],s.inputs[0])
    f=N.new('ShaderNodeMath'); f.operation='PINGPONG'; f.inputs[1].default_value=.0125; L.new(s.outputs['Z'],f.inputs[0]); c=N.new('ShaderNodeMath'); c.operation='LESS_THAN'; c.inputs[1].default_value=.0009; L.new(f.outputs[0],c.inputs[0])
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(.86,.84,.77,1); x.inputs[7].default_value=(.25,.42,.75,1); L.new(c.outputs[0],x.inputs[0]); L.new(x.outputs[2],b.inputs['Base Color'])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=14; u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.25; u.inputs['Distance'].default_value=.01; L.new(n.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal']); return m
def boat():
    reset(D+'ph/limpopo_golf_course.hdr',.75,30); light('SUN',(0,0,5),2.6,(1,.86,.68),.02,(1.4,-1.2,3))
    bow=((-.52,0,.27),(.52,0,.27)); k=((-.24,0,0),(.24,0,0)); P=paper()
    v=[*bow,*k,(0,-.17,.17),(0,.17,.17)]; h=mesh('hull',v,[(0,2,4),(2,3,4),(3,1,4),(2,0,5),(3,2,5),(1,3,5)],[(0,0)]*18,P,0)
    a=mesh('sail',[(-.25,-.012,.03),(.25,-.012,.03),(0,0,.40),(-.25,.012,.03),(.25,.012,.03)],[(0,1,2),(4,3,2)],[(0,0)]*6,P,0); a.parent=h
    for o in (h,a): o.modifiers.new('t','SOLIDIFY').thickness=.004
    w,N,L=nodes('water'); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.075,.058,.032,1); b.inputs['Roughness'].default_value=.04; b.inputs['IOR'].default_value=1.33
    n=260; g=grid('w',n,n,lambda x,y:((x-.5)*7,-1.6+y*7,0),w); vs=g.data.vertices; import numpy as np; co=np.empty(len(vs)*3,'f'); vs.foreach_get('co',co); co=co.reshape(-1,3); X,Y=co[:,0].copy(),co[:,1].copy()
    rain=[(random.uniform(-1.6,1.6),random.uniform(-1.3,3.5),random.uniform(-.6,2.6)) for _ in range(46)]
    def sea(x,y,t): return .010*np.sin(3.1*x+2.0*t)+.008*np.sin(4.3*y-2.6*t+x)+.004*np.sin(9*x+7*y+4*t)
    bank,_=pbr('dry_ground_01',(4,4),1,(.55,.45,.35))
    for s in (-1,1): grid('bank',60,60,lambda q,r,s=s:(s*(1.5+1.6*q+.18*noise.noise(V((r*5,s,0)))),-1.6+r*7,-.06+.55*q+.10*noise.noise(V((q*4,r*9,s)))),bank)
    def mv(u):
        t=u*2.8; z=sea(X,Y,t)
        for x,y,t0 in rain:
            d=t-t0
            if 0<d<1.3: r=np.hypot(X-x,Y-y); z=z+.013*(1-d/1.3)*np.cos((r-.42*d)*52)*np.exp(-((r-.42*d)/.055)**2)
        co[:,2]=z; vs.foreach_set('co',co.ravel()); g.data.update()
        by=-.25+.55*u; h.location=(.06*math.sin(t),by,float(sea(np.array([0.]),np.array([by]),t)[0])-.035); h.rotation_euler=(.05*math.sin(2.3*t),.05*math.sin(1.7*t+1),.75+.22*math.sin(t*.9))
        look((-.25+.15*u,-2.05+.25*u,.62),(0,by+.02,.13),46); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=1.85; cam.data.dof.aperture_fstop=4
    return mv
SHOTS=[(2.8,boat)]

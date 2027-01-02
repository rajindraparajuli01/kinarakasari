# Keys of Gravity channel art. usage: WH=1000x1000 bpyenv python gpart.py 100 64 logo | WH=2560x1440 ... banner  -> out/gpart_<kind>.png (see-through), finished by gpart2.py
import sys,math,random; from gp import run
K=sys.argv[3]; sys.argv[3:]=['frames','0']; F='/home/user/kinarakasari/ops/fonts/Poppins-ExtraBold.ttf'
def build(g):
    bpy,V=g.bpy,g.V; random.seed(4); S=g.S
    def text(s,size,x,z,col,em,w=None):
        cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.font=bpy.data.fonts.load(F,check_existing=True); cu.size=size; cu.extrude=.28; cu.bevel_depth=.02; cu.bevel_resolution=3; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.space_character=1.1
        o=bpy.data.objects.new('t',cu); S.collection.objects.link(o); o.location=(x,-4,z); o.rotation_euler=(math.pi/2,0,0); m=g.mat(col,.22,.0,em); side=g.mat(tuple(c*.28 for c in (.45,.2,1)),.3,.3,.25); cu.materials.append(m)
        b=cu.copy(); b.materials.clear(); b.materials.append(side); b.extrude=.34; b.offset=.06; q=bpy.data.objects.new('t2',b); S.collection.objects.link(q); q.location=(x,-3.72,z); q.rotation_euler=o.rotation_euler
        bpy.context.view_layer.update()
        if w: k=w/o.dimensions.x; o.scale=(k,k,1); q.scale=(k,k,1)
    def planet(c,rad,R,n,tilt,roll,at,br):
        m=g.mat((.30,.10,.85),.35,0,.12); t=m.node_tree; w=t.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=1.6; w.inputs['Detail'].default_value=5; mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); mp.inputs['Scale'].default_value=(.5,.5,4.5); r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(.07,.02,.36,1); e[0].position=.35; e[1].color=(.95,.16,.62,1); e[1].position=.68; q=e.new(.52); q.color=(.30,.07,.85,1)
        for a,b in ((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],w.inputs[0]),(w.outputs[0],r.inputs[0])): t.links.new(a,b)
        for i in ('Base Color','Emission Color'): t.links.new(r.outputs[0],t.nodes['Principled BSDF'].inputs[i])
        p=g.ball(rad,m,c); E=bpy.data.objects.new('e',None); S.collection.objects.link(E); E.location=c; E.rotation_euler=(tilt,roll,0); p.rotation_euler=(tilt,roll,0); brass=g.mat((1,.62,.22),.2,1,.15)
        for i in range(n):
            a=2*math.pi*i/n; o=g.box((R*.30,2*math.pi*R/n*.74,.16*R/3.6),g.mat(g.hue(i/n,.86),.22,0,.42),(math.cos(a)*R,math.sin(a)*R,0),.05*R/3.6); o.rotation_euler=(0,0,a); o.parent=E
        for rr in (R*.89,R*1.11): o=g.tube([(math.cos(a)*rr,math.sin(a)*rr,-.13*R/3.6) for a in [k*math.pi/90 for k in range(181)]],.035*R/3.6,brass); o.parent=E
        bpy.context.view_layer.update(); up=(E.matrix_world.to_3x3()@V((0,0,1))).normalized(); P=lambda a,h:E.matrix_world@V((math.cos(a)*R,math.sin(a)*R,0))+up*h+V((0,0,0))
        gold=g.mat((1,.55,.06),.14,.7,.6); a0,a1=at; H=R*.42
        for k in range(26):   # the path of the ball: two hops that get brighter
            u=k/25; h=H*abs(math.sin(u*1.5*math.pi))*(1 if u>.667 else .75)+br; g.ball(br*(.10+.20*u),g.mat((1,.72,.2),.4,0,.7+.5*u),P(a0+(a1-a0)*u,h))
        g.ball(br,gold,P(a1+.03,H+br))
    def pend(x,z,L,n,w):
        g.box((w+.5,.35,.22),g.mat((1,.62,.22),.2,1,.1),(x,0,z),.06)
        for i in range(n):
            xx=x-w/2+w*i/(n-1); l=L*(1-.045*i); a=.34*math.sin(i*.75+.5); c=g.hue(.02+.8*i/n,.85); q=(xx+l*math.sin(a),-.9*math.sin(a),z-l*math.cos(a)); g.tube([(xx,0,z),q],.014,g.mat((.85,.88,1),.3,.4,.35)); g.ball(.24,g.mat(c,.14,.1,.45),q)
    def note(x,y,z,s,c,two=0,r=0):
        m=g.mat(c,.2,.1,.6); E=bpy.data.objects.new('e',None); S.collection.objects.link(E); E.location=(x,y,z); E.rotation_euler=(0,r,0); E.scale=(s,)*3; L=[]
        for dx in ((0,.95) if two else (0,)): h=g.ball(.27,m,(dx,0,0)); h.scale=(1.2,.75,.85); h.rotation_euler=(0,-.35,0); L+=[h,g.cyl(.055,1.35,m,(dx+.27,0,.67))]
        if two: b=g.box((1.05,.14,.24),m,(.745,0,1.3),.03); L.append(b)
        else: L.append(g.tube([(.27,0,1.34),(.42,0,1.08),(.66,0,.86),(.62,0,.52)],.075,m))
        for o in L: o.parent=E
    def chute(P,c,n):   # a coloured track on two rails
        for s in (-.22,.22): g.tube([(x,y+s,z) for x,y,z in P],.07,g.mat(c,.2,.1,.5))
    g.light(1150,9,(1,.95,.9),(-9,-17,12)); g.light(700,9,(.55,.6,1),(12,-13,3)); g.light(900,7,(1,.35,.8),(3,9,9)); g.light(300,10,(.9,.92,1),(0,-24,-2))
    if K=='logo':
        planet((0,1.5,1.75),1.72,3.05,30,math.radians(24),math.radians(-15),(-2.45,-.62),.47); text('KEYS OF',2,0,-1.2,(.96,.96,1),.3,5.9); text('GRAVITY',2,0,-2.72,(1,.60,.02),.5,6.6)
        note(-3.15,0,3.0,.62,(.15,.95,.85),1,-.15); note(3.35,0,3.35,.5,(1,.3,.7),0,.2); g.look((0,-34,1.5),(0,0,0),36*34/11.1)
    else:
        text('KEYS OF',2,0,1.22,(.96,.96,1),.3,6.0); text('GRAVITY',2,0,-.27,(1,.60,.02),.5,7.3)
        planet((9.1,2,.15),1.45,2.75,30,math.radians(22),math.radians(-13),(-2.5,-.62),.38); pend(-9.5,3.1,4.6,11,4.0)
        note(-5.35,-1,1.05,.62,(.15,.95,.85),1,-.15); note(5.15,-1,1.1,.62,(1,.3,.7),0,.2); note(-4.75,-1,-1.0,.5,(1,.75,.15),0,-.2); note(4.35,-1,-1.0,.48,(.45,.55,1),1,.12)
        N=34   # a big wave of keys under everything, two marbles on it (seen on TV and in the full picture)
        W=lambda x:-4.9+.85*math.sin(x*.42+.6)
        for i in range(N+1): x=-13.6+27.2*i/N; a=-math.atan(.85*.42*math.cos(x*.42+.6)); o=g.box((.62,2.1,.2),g.mat(g.hue(i/N*.95,.86),.22,0,.42),(x,-1,W(x)),.05); o.rotation_euler=(0,a,0)
        for s in (-.75,.75): g.tube([(-14+.25*k,-1+s,W(-14+.25*k)-.17) for k in range(113)],.05,g.mat((1,.62,.22),.2,1,.15))
        for x0,x1,c,mm in ((-7.6,-3.2,(1,.55,.06),.7),(3.0,7.4,(.5,.85,1),.6)):
            for k in range(20): u=k/19; x=x0+(x1-x0)*u; g.ball(.05+.07*u,g.mat(c,.4,0,.7+.5*u),(x,-1.3,W(x)+.5+1.25*abs(math.sin(u*1.5*math.pi))))
            g.ball(.42,g.mat(c,.14,mm,.55),(x1+.1,-1.3,W(x1)+1.75))
        for c,d in (((1,.25,.3),0),((.2,.9,.45),.55),((.3,.55,1),1.1)):   # three racing tracks at the top
            P=[(-3.6+.3*k,1.5+d,6.6-d*.25-2.3*(1-math.exp(-k*(.10+.06*d)))+.9*(k/24)**3) for k in range(25)]; chute(P,c,0); q=P[int(8+5*d)]; g.ball(.33,g.mat(c,.14,.2,.5),(q[0],q[1],q[2]+.36))
        g.look((0,-44,1.2),(0,0,0),36*44/14.4)
    r=S.render; r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.filepath=f'/home/user/blend/out/gpart_{K}.png'; bpy.ops.render.render(write_still=True); sys.exit()
run('gpart',1,1,None,build,((.02,.02,.08),(.16,.07,.28)))

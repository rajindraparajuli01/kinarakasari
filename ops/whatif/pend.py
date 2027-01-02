# Fifteen pendulums: number k swings n(k) times in T seconds, so they start together, drift apart and line up again. Each rings a chime at the end of every swing.
import math,gp
T=22; DUR=T+.6; FPS=25; N=15; n=[12+k for k in range(N)]; SC=[0,2,4,7,9]; M=[45+12*(k//5)+SC[k%5] for k in range(N)]; A=.95; R=.27; L=[6.0*(n[0]/q)**2 for q in n]; X=lambda k,t:A*math.cos(2*math.pi*n[k]*t/T)
def sound(note,add):
    for k in range(N):
        for j in range(n[k]+1): note(j*T/n[k],M[k]+12,.26 if 0<j<n[k] else .12,(k/7-1)*.5)
def build(g):
    dark=g.mat((.02,.024,.045),.16); gold=g.mat((1,.6,.18),.2,1,.05); st=g.mat((.8,.8,.85),.3,1); g.box((200,200,.2),dark,(0,0,-.1)); ob=[]
    g.box((.34,N*.62+1.2,.24),gold,(0,N*.31-.3,8.1),.08)
    [g.cyl(.05,14,gold,(0,y,15)) for y in (-.3,N*.62-.4)]
    for k in range(N):
        c=g.hue(.62*k/N+.0); b=g.ball(R,g.mat(c,.18,.2,.35)); s=g.cyl(.018,1,st); y=k*.62; ex=math.asin(A/L[k]); ch=g.box((.12,.34,1.0),g.mat(c,.25,0,.05),(A+R+.07,y,8-L[k]*math.cos(ex)),.04); ob.append((b,s,ch,y,ch.location.x))
    g.light(900,5,(1,.93,.85),(-5,-7,11),(0,3,4)); g.light(700,6,(.5,.6,1),(6,-3,7),(0,4,4)); g.light(500,5,(.8,.5,1),(0,14,9),(0,4,4),False)
    def mv(t):
        for k,(b,s,ch,y,x0) in enumerate(ob):
            x=X(k,t); a=math.asin(x/L[k]); p=g.V((x,y,8-L[k]*math.cos(a))); b.location=p; s.location=(p+g.V((0,y,8)))/2; s.scale=(1,1,L[k]); s.rotation_euler=(0,-a+math.pi*0,0); d=(t*n[k]/T%1)*T/n[k]; e=math.exp(-d*7); g.glow(ch,.12+7*e); g.glow(b,.35+1.6*e); ch.location.x=x0+.05*math.exp(-d*9)*math.cos(d*40)
        a=-.42+.84*g.sm(t/T); g.look((math.sin(a)*13,3.5-math.cos(a)*15.5,6.1),(0,3.0,4.0),34)
    return mv
gp.run('pend',DUR,FPS,sound,build); gp.text('pend',[(0,3,250,104,'#fff','15 pendulums, 1 start'),(0,3,372,96,'#ffd23c','Will they meet again?'),(20.6,99,300,120,'#ffd23c','PERFECT!')])

# Sound kit for the long Keys of Gravity Shorts: everything is made here with numpy, no samples.
import numpy as np,wave,json
SR=44100
class Mix:
    def __init__(s,dur): s.n=int((dur+3)*SR); s.dur=dur; s.b={k:np.zeros((s.n,2),np.float32) for k in ('keys','pad','bass','drum','fx')}; s.kicks=[]; s.r=np.random.default_rng(3)
    def add(s,bus,t,x,g=1,pan=0):
        i=int(t*SR); x=x[:max(0,s.n-i)]*g
        if i>=0 and len(x): s.b[bus][i:i+len(x),0]+=x*min(1,1-pan); s.b[bus][i:i+len(x),1]+=x*min(1,1+pan)
    f=staticmethod(lambda m:440*2**((m-69)/12)); x=staticmethod(lambda d:np.arange(int(d*SR))/SR)
    def key(s,t,m,g=.3,pan=0,d=1.8):   # mallet with a piano-like body
        x=s.x(d); f=s.f(m); y=sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*k) for a,r,k in ((1,1,2.6),(.5,2,3.6),(.22,3,5),(.24,3.93,9),(.09,9.2,24))); s.add('keys',t,(y+s.r.standard_normal(len(x))*np.exp(-x*420)*.08)*np.minimum(1,x/.002),g,pan)
    def saw(s,t,d,ms,g=.05,bright=10):   # wide synth chord
        x=s.x(d); e=np.minimum(1,x/.03)*np.clip((d-x)/.08,0,1)
        for m in ms:
            for j,c in enumerate((-.11,-.04,.05,.12)): f=s.f(m+c); ph=s.r.random()*6.28; s.add('pad',t,sum(np.sin(2*np.pi*f*h*x+ph*h)/h*np.exp(-(h/bright)**2) for h in range(1,15) if f*h<15000)*e,g,(-.7,.35,-.35,.7)[j])
    def sub(s,t,d,m,g=.5): x=s.x(d); f=s.f(m); s.add('bass',t,(np.sin(2*np.pi*f*x)+.35*np.tanh(3*np.sin(2*np.pi*f*x))+.2*np.sin(4*np.pi*f*x))*np.minimum(1,x/.01)*np.clip((d-x)/.05,0,1),g)
    def kick(s,t,g=.9): x=s.x(.38); s.add('drum',t,np.sin(2*np.pi*(46*x+150/38*(1-np.exp(-x*38))))*np.exp(-x*8.5)+.3*s.r.standard_normal(len(x))*np.exp(-x*300),g); s.kicks.append(t)
    def clap(s,t,g=.35): x=s.x(.28); n=s.r.standard_normal(len(x)); n=n-np.convolve(n,np.ones(24)/24,'same'); s.add('drum',t,n*(np.exp(-x*20)+.8*np.exp(-np.abs(x-.014)*260)+.7*np.exp(-np.abs(x-.027)*260))*.7+.35*np.sin(2*np.pi*190*x)*np.exp(-x*28),g)
    def hat(s,t,g=.1,o=0): x=s.x(.3 if o else .06); n=np.diff(s.r.standard_normal(len(x)+2),2); s.add('drum',t,n*np.exp(-x*(11 if o else 75)),g*.5,.25)
    def crash(s,t,g=.25): x=s.x(2.4); n=np.diff(s.r.standard_normal(len(x)+1)); s.add('fx',t,n*np.exp(-x*2),g)
    def boom(s,t,g=.9): x=s.x(1.8); s.add('fx',t,np.sin(2*np.pi*(34*x+60/7*(1-np.exp(-x*7))))*np.exp(-x*2.4),g)
    def rise(s,t,d,g=.2):
        x=s.x(d); n=s.r.standard_normal(len(x)); u=x/d; lo=np.convolve(n,np.ones(40)/40,'same'); s.add('fx',t,((n-lo)*u+lo*4*(1-u))*u**2+.5*np.sin(2*np.pi*(180*x+500*x*x/d))*u**2*.5,g)
    def whoosh(s,t,d,g=.2): x=s.x(d); n=s.r.standard_normal(len(x)); s.add('fx',t,np.convolve(n,np.ones(16)/16,'same')*np.sin(np.pi*x/d)**2*2,g)
    def save(s,path):
        t=np.arange(s.n)/SR; duck=np.ones(s.n,np.float32)
        for k in s.kicks: i=int(k*SR); n=int(.3*SR); duck[i:i+n]=np.minimum(duck[i:i+n],(.25+.75*np.minimum(1,np.arange(n)/SR/.24))[:max(0,s.n-i)])
        m=int(2.2*SR); ir=s.r.standard_normal((m,2))*np.exp(-np.arange(m)/SR*3)[:,None]; w=s.b['keys']*.9+s.b['pad']*.35+s.b['fx']*.2; L=1<<int(np.ceil(np.log2(s.n+m))); wet=np.stack([np.fft.irfft(np.fft.rfft(w[:,c],L)*np.fft.rfft(ir[:,c],L),L)[:s.n] for c in (0,1)],1); wet*=.16*np.abs(s.b['keys']).max()/np.abs(wet).max()
        y=s.b['keys']+(s.b['pad']+wet)*duck[:,None]+s.b['bass']*duck[:,None]+s.b['drum']+s.b['fx']; y=np.tanh(y*1.15/np.percentile(np.abs(y),99.9)); y=y[:int(s.dur*SR)]; y[-SR//3:]*=np.linspace(1,0,SR//3)[:,None]; y/=np.abs(y).max()*1.06
        v=wave.open(path,'wb'); v.setnchannels(2); v.setsampwidth(2); v.setframerate(SR); v.writeframes((y*32767).astype('<i2').tobytes())
R={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}; midi=lambda n:12*(int(n[-1])+1)+R[n[:-1]]

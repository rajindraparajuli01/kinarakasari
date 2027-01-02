# Our own background music, made here, so no credit is needed (user, 31 Dec). usage: python3 music.py  -> music/kina.mp3 (light news bed), music/gilded.mp3 (dark and slow). Both loop.
import os,subprocess,numpy as np
SR=44100; H=os.path.dirname(os.path.abspath(__file__)); hz=lambda m:440*2**((m-69)/12); rng=np.random.default_rng(7)
def lp(x,fc): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(f/fc)**6),len(x))
def pad(ms,d,fc,g):   # soft detuned chord
    t=np.arange(int((d+1.5)*SR))/SR; x=sum(((t*hz(m)*c+rng.random())%1*2-1) for m in ms for c in (.996,1,1.004)); return lp(x,fc)*np.minimum(1,t/.8)*np.clip((d+1.5-t)/1.5,0,1)*g/len(ms)
def pluck(m,d,g,k=5,h=(1,.5,.25,.1)): t=np.arange(int(d*SR))/SR; return sum(a*np.sin(2*np.pi*hz(m)*(i+1)*t)*np.exp(-t*k*(1+i*.7)) for i,a in enumerate(h))*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.05)*g
def kick(g): t=np.arange(int(.35*SR))/SR; return np.sin(2*np.pi*(46*t+3.2*(1-np.exp(-t*32))))*np.exp(-t*11)*g
def hat(g): n=int(.07*SR); x=rng.standard_normal(n); return np.diff(x,prepend=0)*np.exp(-np.arange(n)/SR*70)*g
def song(name,beat,chords,part):
    N=int(len(chords)*4*beat*SR); y=np.zeros((2,N))
    def add(at,x,pan=0):   # the end of a note runs into the start again, so the loop has no gap
        i=(int(at*SR)+np.arange(len(x)))%N; np.add.at(y[0],i,x*(1-pan*.5)); np.add.at(y[1],i,x*(1+pan*.5))
    for b,c in enumerate(chords): part(b,b*4*beat,c,beat,add)
    y=y/np.abs(y).max()*.8; assert np.isfinite(y).all() and y.std()>.03
    f=f'{H}/music/{name}.mp3'; subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-af','aecho=.8:.5:90|170:.22|.14','-b:a','192k',f],input=(y.T*32767).astype('<i2').tobytes(),check=True); print(f,round(N/SR,1),'s')
def kina(b,at,c,q,add):
    add(at,pad(c,4*q,900,.30)); full=b%16>=4
    for e in range(8): add(at+e*q/2,pluck(c[(0,1,2,1,3,2,1,2)[e]]+12,.9,.11 if e%2 else .15),(-.5,.5)[e%2])
    for e in (0,1.5,2,3): add(at+e*q,pluck(c[0]-12,.7,.26,4,(1,.35,.1)))
    if full: [add(at+e*q,kick(.42)) for e in (0,2)]; [add(at+(e+.5)*q,hat(.018),.3) for e in range(4)]
    if b%4==3: add(at+3*q,pluck(c[2]+24,1.6,.10,2.5),.4)
def gilded(b,at,c,q,add):
    add(at,pad(c,4*q,420,.42)); add(at,pad([c[0]-12],4*q,160,.38)); add(at,kick(.22))
    if b%2==0: add(at+q,pluck(c[2]+12,4,.13,1.1,(1,.3,.18,.1)),-.5)
    if b%4==3: add(at+2.5*q,pluck(c[1]+24,4,.07,1,(1,.2,.25)),.6)
if __name__=='__main__':
    D,Bb,F,C,G,A=[62,65,69,74],[58,62,65,70],[53,57,60,65],[60,64,67,72],[55,58,62,67],[57,61,64,69]
    song('kina',60/104,[D,Bb,F,C]*4+[G,D,Bb,C]*3+[G,Bb,A,A],kina)
    a,f,d,e=[57,60,64,69],[53,57,60,65],[50,53,57,62],[52,56,59,64]
    song('gilded',60/62,[a,a,f,f,d,d,e,e,a,f,d,e],gilded)

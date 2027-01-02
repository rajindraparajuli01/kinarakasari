# Beethoven's 5th (1808): short short short LONG. Black liquid jumps on the long notes; drop at 8.9 s.
from beat import *
Q=60/150; m=Mix(32); N=[]; L=[]; T0=.5
def n(t,a,v=.36,d=1.1,big=0):
    for x in a: m.key(t,x,v/len(a)**.5,(x%3-1)*.25,d)
    m.saw(t,.28 if not big else 1.25,a,.045,9); (L if big else N).append(round(t,4))
def mot(t,a,b,h=1.3,s=Q/2):   # three short, one long
    for k in range(3): n(t+k*s,a)
    n(t+3*s,b,.46,2.6,1); m.boom(t+3*s,.75); m.sub(t+3*s,h*.8,min(b)-12 if min(b)>45 else min(b),.4); return t+3*s+h
M=lambda s:[midi(x) for x in s.split()]
t=mot(T0,M('G3 G4 G5'),M('D#3 D#4 D#5')); t=mot(t,M('F3 F4 F5'),M('D3 D4 D5'))
B0=t
for a,b in (('G4','D#4'),('G#4','G4'),('D#5','C5'),('G5','D#5'),('G#5','G5')):   # the answer, faster and faster, upwards
    for k in range(3): n(t+k*Q/2,M(a),.3)
    n(t+1.5*Q,M(b),.34,1,0); t+=2*Q
for j in range(8): n(t+j*Q/4,M('B4 D5 G5') if j%2 else M('G4 B4 F5'),.2+.02*j); m.clap(t+j*Q/4,.08+.03*j)
m.rise(B0,t+2*Q-B0,.24); D=t+2*Q
CH=[(36,(60,63,67)),(32,(60,63,68)),(29,(60,65,68)),(31,(59,62,67))]; BAR=4*Q; K=[]
TOP=[('G5','D#5'),('G#5','C5'),('G#5','F5'),('F5','D5'),('G5','D#5'),('D#6','C6'),('C6','G#5'),('D6','B5')]
for b in range(8):
    s=D+b*BAR; r,c=CH[b%4]; a,z=TOP[b]
    for k in range(3): n(s+(2.5+k*.5)*Q-(4*Q if 0 else 0),M(TOP[(b+1)%8][0]),.3)
    n(s,M(z),.42,2,1); [n(s+u*Q,[c[i%3]+12],.24) for i,u in enumerate((1,1.5,2))]
    for u,d in ((0,1.3),(1.5,.8),(2.5,.45),(3,.45),(3.5,.45)): m.sub(s+u*Q,d*Q,r+(0 if r>30 else 0),.5)
    for h in range(8): m.saw(s+h*Q/2,Q/2*.8,[*c,c[0]+12],.028,12)
    for u in (0,1.5,2.75) if b%2 else (0,1,1.5,2.5): m.kick(s+u*Q,1); K.append(s+u*Q)
    m.clap(s+2*Q,.5)
    for j in range(16): m.hat(s+j*Q/4,.07 if j%2 else .11)
    if b in (0,4): m.boom(s,1.1); m.crash(s,.34)
E_=D+8*BAR; n(E_,M('C3 G3 C4 D#4 G4 C5'),.6,2.6,1); m.boom(E_,1); m.crash(E_,.2); DUR=E_+2.3
m.dur=DUR; m.save('fate.wav'); json.dump({'dur':DUR,'drop':D,'end':E_,'Q':Q,'bar':BAR,'short':sorted(N),'long':sorted(L),'kicks':sorted(K)},open('fate.json','w')); print(DUR,D,E_,len(N),L)

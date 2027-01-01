# Pachelbel's Canon in D (1680s) with our own beat: 10 rounds of 9.6 s, drops at 30 s and 78 s. Writes canon.wav and canon.json (every note = a key the balls hit).
from beat import *
Q=.6; RD=16*Q; T0=.8; N=11; DUR=T0+10*RD+5.2; S=lambda r:T0+r*RD
CH=[(50,(62,66,69)),(45,(61,64,69)),(47,(62,66,71)),(42,(61,66,69)),(43,(62,67,71)),(38,(62,66,69)),(43,(62,67,71)),(45,(61,64,69))]
M1=[midi(n) for n in 'F#5 E5 D5 C#5 B4 A4 B4 C#5'.split()]; M2=[midi(n) for n in 'D5 C#5 B4 A4 G4 F#4 G4 E4'.split()]; M3=[midi(n) for n in 'D5 F#5 A5 G5 F#5 D5 F#5 E5 D5 B4 D5 A5 G5 B5 A5 G5'.split()]
FA=[(n.split(':')[0],float(n.split(':')[1]) if ':' in n else .25) for n in ('A5:.5 F#5 G5 A5:.5 F#5 G5 A5 A4 B4 C#5 D5 E5 F#5 G5 F#5:.5 D5 E5 F#5:.5 F#4 G4 A4 B4 A4 G4 A4 F#4 G4 A4 '
 'G4:.5 B4 A4 G4:.5 F#4 E4 F#4 E4 D4 E4 F#4 G4 A4 B4 G4:.5 B4 A4 B4:.5 C#5 D5 A4 B4 C#5 D5 E5 F#5 G5 A5').split()]; assert abs(sum(d for _,d in FA)-16)<1e-9
m=Mix(DUR); V={'gold':[],'bass':[],'side':[]}
def g(t,n,v=.3): V['gold'].append((round(t,4),n)); m.key(t,n,v,.05)
def s(t,n,v=.15): V['side'].append((round(t,4),n)); m.key(t,n,v,.4,1.1)
def fast(r,o=0):
    t=0
    for n,d in FA: g(S(r)+t*Q,midi(n)+o,.30); t+=d
def mel8(r,stop=32):   # the slow tune with chord notes between
    for k in range(stop): b,c=CH[k//4]; g(S(r)+k*Q/2,M1[k//4] if k%4==0 else c[(0,1,2,1)[k%4]]+(0 if k%4!=2 else 0),.30 if k%4==0 else .2)
TY=['m1','m3','b1','d1','d1','m2','m3','b2','d2','d2']; DROP=('d1','d2'); BUILD=('b1','b2')
for r,y in enumerate(TY):
    for k,(b,c) in enumerate(CH):
        t=S(r)+k*2*Q
        if not (y in BUILD and k==7): V['bass'].append((round(t,4),b)); m.key(t,b+12,.26,-.35); m.key(t,b,.16,-.2,2.4)
        if y in DROP:
            for h in range(4): m.saw(t+h*Q/2,Q/2*.95,[*c,c[0]+12],.030 if y=='d1' else .034,9 if y=='d1' else 12)
            for u,d in ((0,.7),(.75,.5),(1.5,.5)): m.sub(t+u*Q,d*Q,b-12 if b>=45 else b,.42)
        else: m.saw(t,2*Q,c,dict(m1=.012,m2=.016,m3=.018,b1=.024,b2=.026)[y],dict(m1=4,m2=5,m3=6,b1=8,b2=8)[y])
        if y in BUILD or y=='m3': m.sub(t,1.5*Q,b-12 if b>=45 else b,.26)
    if y=='m1': [g(S(r)+k*2*Q,n,.34) for k,n in enumerate(M1)]
    if y=='m2': [g(S(r)+k*2*Q,n,.34) for k,n in enumerate(M2)]; [s(S(r)+k*2*Q,n,.2) for k,n in enumerate(M1)]   # two voices of the canon
    if y=='m3': [g(S(r)+k*Q,n) for k,n in enumerate(M3)]
    if y in BUILD: mel8(r,28)
    if y in DROP: fast(r)
    if y in ('b1','b2','d1') or y=='m3' and r>1: [s(S(r)+k*Q/2,CH[k//4][1][(0,2,1,2)[k%4]]+12,.10) for k in range(28 if y in BUILD else 32)]
    if y=='d2': [s(S(r)+k*Q,n+12 if r%2 else n,.17) for k,n in enumerate(M3)]
    for b in range(16):
        t=S(r)+b*Q
        if y=='m3': m.kick(t,.6) if b%2==0 else m.clap(t,.17); m.hat(t+Q/2,.08)
        if y=='m1' and b>=8 and b%2==0: m.kick(t,.4)
        if y in BUILD and b<12: m.kick(t,.7); m.hat(t+Q/2,.09)
        if y in DROP: m.kick(t,1); b%2 and m.clap(t,.42); [m.hat(t+j*Q/4,.07) for j in (1,3)]; m.hat(t+Q/2,.13,1); (b%8==7) and m.kick(t+.75*Q,.7)
    if y in BUILD:
        for j in range(32): u=j/32; (j%2==0 or u>.5) and m.clap(S(r)+(8+6*u)*Q,.05+.2*u)
        m.rise(S(r)+6*Q,8*Q,.22); m.whoosh(S(r)+14*Q,2*Q,.16); m.crash(S(r+1),.34); m.boom(S(r+1),1.0)
E_=S(10); g(E_,74,.4); V['bass'].append((round(E_,4),38)); s(E_,78,.3); m.boom(E_,.8); m.crash(E_,.25); m.saw(E_,3.2,(50,57,62,66,69,74),.03,7)
for j,n in enumerate((62,66,69,74,78,81,86)): m.key(E_+.3+.1*j,n,.2,(j%3-1)*.4)
m.save('canon.wav'); json.dump({'dur':DUR,'T0':T0,'RD':RD,'Q':Q,'voices':V,'kicks':sorted(m.kicks),'types':TY+['end'],'rounds':[S(r) for r in range(11)]},open('canon.json','w')); print(DUR,{k:len(v) for k,v in V.items()})

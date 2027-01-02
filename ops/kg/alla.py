# Mozart's Turkish March (1783) with our beat: 11 rounds of 7.5 s, drops at 30 s and 60 s.
from beat import *
Q=60/128; RD=16*Q; T0=.7; S=lambda r:T0+r*RD; TY=['a0','a1','b1','cb','A','C','bq','cB','A','B','C']; DUR=S(11)+7.5; m=Mix(DUR); V=[]
P=lambda s:[(x.split(':')[0],float(x.split(':')[1])) for x in s.split()]
U='B4:.25 A4:.25 G#4:.25 A4:.25 C5:1 D5:.25 C5:.25 B4:.25 C5:.25 E5:1 F5:.25 E5:.25 D#5:.25 E5:.25 B5:.25 A5:.25 G#5:.25 A5:.25 B5:.25 A5:.25 G#5:.25 A5:.25 C6:1 '
MA=P(U+'A5:.5 C6:.5 B5:.5 A5:.5 G5:.5 A5:.5 B5:.5 A5:.5 G5:.5 A5:.5 B5:.5 A5:.5 G5:.5 F#5:.5 E5:1')
MB=P('E5:.5 F5:.5 G5:.5 G5:.5 A5:.25 G5:.25 F5:.25 E5:.25 D5:1 E5:.5 F5:.5 G5:.5 G5:.5 A5:.25 G5:.25 F5:.25 E5:.25 D5:1 C5:.5 D5:.5 E5:.5 E5:.5 F5:.25 E5:.25 D5:.25 C5:.25 B4:1 C5:.5 D5:.5 E5:.5 E5:.5 F5:.25 E5:.25 D5:.25 C5:.25 B4:1')
MC=P(U+'A5:.5 B5:.5 C6:.5 B5:.5 A5:.5 G#5:.5 A5:.5 E5:.5 F5:.5 D5:.5 C5:1 B4:1 A4:1')
for x in (MA,MB,MC): assert abs(sum(d for _,d in x)-16)<1e-9
am,C,G_,E,Em,B7,F=(45,(57,60,64)),(48,(55,60,64)),(43,(55,59,62)),(40,(56,59,64)),(40,(55,59,64)),(47,(57,59,63)),(41,(57,60,65))
HA=[am]*10+[Em]*2+[B7]*2+[Em]*2; HB=[C]*3+[G_]+[C]*3+[G_]+[am]*3+[E]+[am]*3+[E]; HC=[am]*8+[am,am,E,am,F,E,E,am]
for r,y in enumerate(TY):
    k=y[0].lower(); big=y in('A','B','C'); build=y[0]=='c'; mel,H=dict(a=(MA,HA),b=(MB,HB),c=(MC,HC))[k]; t=0
    for n,d in mel: V.append((round(S(r)+t*Q,4),midi(n))); m.key(S(r)+t*Q,midi(n),.34 if d>=.5 else .28,.05,1.3); (big or r>1) and m.key(S(r)+t*Q,midi(n)+(12 if big else -12),.10,.35,.8); t+=d
    for q,(b,c) in enumerate(H):
        t=S(r)+q*Q
        if y=='a0' and q<8: m.key(t,b,.16,-.3); continue
        if big:
            m.sub(t,.42*Q,b-12,.46); m.sub(t+.5*Q,.42*Q,b if q%2 else b-12,.42); [m.saw(t+h*Q/2,Q*.42,[*c,c[0]+12],(.012,.036)[h%2],12) for h in (0,1)]; m.kick(t,1); q%2 and m.clap(t,.42); m.hat(t+Q/2,.14,1); [m.hat(t+j*Q/4,.06) for j in (1,3)]
        elif y=='bq': m.saw(t,Q,c,.02,5); q%2==0 and m.key(t,b,.2,-.3)
        else:
            m.key(t,b,.26,-.3); [m.key(t+Q/2,x,.09,.3,.5) for x in c]; m.saw(t,Q*.9,c,.014,6)
            if not(build and q>=14): m.kick(t,.62); m.hat(t+Q/2,.09); q%2 and m.clap(t,.16)
    if build:
        for j in range(32): u=j/32; (j%2==0 or u>.5) and m.clap(S(r)+(8+6*u)*Q,.05+.2*u)
        m.rise(S(r)+6*Q,9*Q,.22); m.whoosh(S(r)+14*Q,2*Q,.16); m.crash(S(r+1),.34); m.boom(S(r+1),1.1)
    if y in('B','C'): m.crash(S(r),.2)
E_=S(11); [m.key(E_+.0*i,x,.3,(i%3-1)*.4,3) for i,x in enumerate((45,57,64,69,73,76,81))]; V.append((round(E_,4),81)); m.boom(E_,1); m.crash(E_,.25); m.saw(E_,3.4,(57,61,64,69,73,76),.035,8)
for i,x in enumerate((69,73,76,81,85,88,93)): m.key(E_+1.2+.11*i,x,.16,(i%3-1)*.5)
m.key(E_+3.6,93,.2); m.key(E_+4.0,88,.2); m.save('alla.wav'); json.dump({'dur':DUR,'T0':T0,'RD':RD,'Q':Q,'types':TY,'rounds':[S(r) for r in range(12)],'notes':V,'kicks':sorted(m.kicks)},open('alla.json','w')); print(DUR,len(V))

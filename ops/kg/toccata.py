# Bach's Toccata in D minor (c. 1704): the window lights up note by note, breaks on the drop, and comes back together. 24 s loop.
from beat import *
Q=60/140*1.0; m=Mix(27); N=[]; T0=.35; BL=Q*4
def g(t,n,v=.34,d=2.4,o=1): N.append((round(t,4),n)); m.key(t,n,v,-.1,d); o and m.key(t,n-12,v*.6,.15,d); m.saw(t,min(d,.5),[n],.05,7)
t=T0
def run(a,o):   # mordent, hold, run down, last note
    global t
    for n,d in a: g(t,midi(n)+o,.38 if d>.3 else .3); t+=d
A=[('A5',.13),('G5',.13),('A5',.95),('G5',.11),('F5',.11),('E5',.11),('D5',.11),('C#5',.34),('D5',.72)]; B=[('A5',.13),('G5',.13),('A5',.62),('E5',.24),('F5',.24),('C#5',.30),('D5',.62)]
run(A,0); run(B,-12); run(A[:3],-24); t-=.35
C0=t
for i,n in enumerate((38,49,52,55,58,61,64)): g(t,n+(12 if n<45 else 0),.34,3,0); t+=.20       # the famous chord, built from below
m.rise(C0-1.2,t+.75-C0+1.2,.24); m.saw(t,.7,(49,52,55,58,61,64),.045,10)
for j in range(8): m.clap(t+j*.09,.06+.03*j)
D=round(t+.75,4); m.boom(D,1.1); m.crash(D,.36)   # drop
CH=[(38,(62,65,69)),(34,(62,65,70)),(31,(62,67,70)),(33,(61,64,69))]*2; S16=Q/4*2
FG='A5 G5 A5 F5 A5 E5 A5 D5 A5 C#5 A5 D5 A5 E5 A5 F5'.split(); HI='D6 C6 D6 A5 D6 F5 D6 A5 Bb5 G5 Bb5 D5 C#5 E5 A5 C#6'.replace('Bb','A#').split()
K=[]
for b,(r,c) in enumerate(CH):
    s=D+b*BL/1; 
    for k in range(8):
        n=(FG if b%4<2 else FG if b%4==2 else HI)[(k+8*(b%2))%16]; g(s+k*Q/2,midi(n),.27,1.1,0)
    for u,d in ((0,.9),(.75,.5),(1.5,.9),(2.5,.45),(3.25,.6)): m.sub(s+u*Q,d*Q,r,.46)
    for h in range(8): m.saw(s+h*Q/2+.0,Q/2*.8,[*c,c[0]+12],.030,12)
    for k in range(4): m.kick(s+k*Q,1); K.append(s+k*Q); k%2 and m.clap(s+k*Q,.42); m.hat(s+(k+.5)*Q,.14,1); [m.hat(s+(k+j/4)*Q,.06) for j in (1,3)]
E_=D+8*BL; m.rise(E_-2*Q*2,4*Q,.18); g(E_,62,.42); g(E_,74,.3); g(E_,50,.4); m.boom(E_,.9); m.crash(E_,.2); m.saw(E_,1.6,(50,57,62,65,69),.04,8)
m.dur=E_+2.0; m.save('toccata.wav'); json.dump({'dur':m.dur,'drop':D,'end':E_,'Q':Q,'C0':C0,'notes':N,'kicks':K},open('toccata.json','w')); print(m.dur,D,E_,len(N))

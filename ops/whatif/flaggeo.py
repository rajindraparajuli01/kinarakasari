# Nepal's flag from Schedule 1 of the constitution, step by step. Base AB = 3. Self-check: height / width with the border = 1.2190103...
import math
def line(p,q): (a,b),(c,d)=p,q; return (b-d,c-a,a*d-c*b)   # ax+by+c=0
def cross(l,m): d=l[0]*m[1]-m[0]*l[1]; return ((l[1]*m[2]-m[1]*l[2])/d,(l[2]*m[0]-m[2]*l[0])/d)
def cc(p,r,q,s,top):   # two circles on one vertical axis: the crossing on the right
    d=q[1]-p[1]; a=(r*r-s*s+d*d)/(2*d); return (p[0]+math.sqrt(r*r-a*a),p[1]+a)
A,B,C,D=(0.,0.),(3.,0.),(0.,4.),(0.,3.); g_=3/math.sqrt(2); E=(3-g_,g_); F=(0.,E[1]); G=(3.,E[1])
H=(.75,0.); cg=line(C,G); I=cross(cg,line(H,(.75,1))); J=(0.,(C[1]+F[1])/2); K=cross(cg,(0.,1.,-J[1])); L=(.75,J[1]); M=cross(line(J,G),(1.,0.,-.75))
dBD=abs(M[0]+M[1]-3)/math.sqrt(2); N=(.75,M[1]-dBD); O=(0.,M[1]); rL=L[1]-N[1]; q=math.sqrt(rL**2-(L[1]-M[1])**2); P,Q=(.75-q,M[1]),(.75+q,M[1]); rM=q; rN=M[1]-N[1]
S=cc(N,rN,L,rL,0); R=(1.5-S[0],S[1]); T=(.75,S[1]); rT=S[0]-.75; rT2=T[1]-M[1] if T[1]>M[1] else M[1]-T[1]
U=(0.,F[1]/2); W=(.75,U[1]); r1,r2=rN,rL; TN=T[1]-N[1]
def off(P_,w):   # mitred offset outwards
    n=len(P_); L_=[]
    for i in range(n): (x0,y0),(x1,y1)=P_[i],P_[(i+1)%n]; l=math.hypot(x1-x0,y1-y0); nx,ny=(y1-y0)/l,-(x1-x0)/l; L_.append(line((x0+nx*w,y0+ny*w),(x1+nx*w,y1+ny*w)))
    return [cross(L_[i-1],L_[i]) for i in range(n)]
RED=[A,B,E,G,C]; BLUE=off(RED,TN)
xs=[p[0] for p in BLUE]; ys=[p[1] for p in BLUE]; RATIO=(max(ys)-min(ys))/(max(xs)-min(xs))
if __name__=='__main__': print(RATIO,'border',TN,'T',T,'M',M,'N',N,'L',L,'rT',rT,'rT2',rT2,'W',W,'r1',r1,'r2',r2)
assert abs(RATIO-1.2190103378)<1e-6,RATIO

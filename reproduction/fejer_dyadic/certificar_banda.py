"""Pure Python integer intervals for the dyadic prime-band deficit B(log X).
No zeros, floating point, or RH in the finite certificate. Tail is conditional RH.
Use without -O. Breakpoint q=2X is exact integer; all interval endpoints scaled by S.
"""
from math import isqrt
import json
from pathlib import Path
S=10**24
N=32
X0=871**2

def ceil(a,b):
    assert b>0
    return -((-a)//b)

def mul(a,b):
    l,h=minmaxprod(a,b)
    return l//S,ceil(h,S)

def minmaxprod(a,b):
    t=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(t),max(t)

def log_unit(n,d):
    assert d<=n<=2*d
    a,b=n-d,n+d
    tl,th=a*S//b,ceil(a*S,b)
    t2l,t2h=tl*tl//S,ceil(th*th,S)
    ul,uh=tl,th
    l=h=0
    for k in range(N):
        c=2*k+1
        l+=ul//c; h+=ceil(uh,c)
        ul=ul*t2l//S; uh=ceil(uh*t2h,S)
    # True remainder < 2*(1/3)^(2N+1)/((2N+1)*(1-1/9)) < 1/S.
    assert 18*S<8*(2*N+1)*3**(2*N+1)
    return 2*l,2*h+1
H=log_unit(2,1)

def logint(n):
    k=n.bit_length()-1
    l,h=log_unit(n,1<<k)
    return k*H[0]+l,k*H[1]+h

def root(n,d=1):
    a=isqrt(n*S*S//d)
    return a,a+1

r2=root(2)
A=6*r2[0]-8*S,6*r2[1]-8*S

def f(q):
    return mul(A,root(q,2))

def sieve(n):
    a=bytearray(b'\x01')*(n+1); a[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p::p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]

def exact(q):
    l,h=logint(q)
    return l-H[1],h-H[0]

# P is piecewise affine in R=log X; slope changes +w,-2w,+w at p/2,p,2p.
# Group by exact q, with a valid interval for each logarithm.
def main():
    events={}
    def add(q,dl,dh,r):
        if q>2*X0:return
        if q in events:
            l,h,rl,rh=events[q]
            events[q]=(l+dl,h+dh,max(rl,r[0]),min(rh,r[1]))
        else:events[q]=(dl,dh,*r)
    primes=sieve(2*X0)
    for p in primes:
        l,h=logint(p); a,b=root(p)
        wl,wh=l*S//b,ceil(h*S,a)
        add(p,wl,wh,(l-H[1],h-H[0]))
        add(2*p,-2*wh,-2*wl,(l,h))
        add(4*p,wl,wh,(l+H[0],h+H[1]))
    for q in (2,4,2*X0):add(q,0,0,exact(q))
    qs=sorted(events)
    # P at X=1 is zero, all supports start at X>=1. No extrapolation.
    assert qs[0]==2 and qs[-1]==2*X0
    q=2; sl=sh=pl=ph=0
    rl,rh=events[q][2:]; fl,fh=f(q)
    bl,bh=fl-ph,fh-pl
    bounds=[]; point3=None; minendpoint=(None,None); max_width=0; cnt=[0,0,0]
    for v in qs[1:]:
        dl,dh,_,_=events[q];sl+=dl;sh+=dh
        vl,vh=events[v][2:]; assert vl<=vh
        ell=(vl-rh,vh-rl); assert ell[0]>0
        a,b=mul((sl,sh),ell); pl+=a;ph+=b
        fvl,fvh=f(v); bvl,bvh=fvl-ph,fvh-pl
        max_width=max(max_width,bvh-bvl)
        if v==6:point3=(bvl,bvh)
        if q>=4:
            if fl>=2*sh:lo=bl; typ=0; end=q # increasing on segment
            elif fvh<=2*sl:lo=bvl;typ=1;end=v # decreasing
            else:
                lo=min(bl,bvl)-ceil(fvh*ell[1]**2,32*S*S);typ=2;end=None
            cnt[typ]+=1; bounds.append((lo,q,v,end))
            assert lo>0,(q,v,lo)
        q=v;rl,rh=vl,vh;fl,fh=fvl,fvh;bl,bh=bvl,bvh
    assert point3 is not None
    low,ql,qv,_=min(bounds)
    other=[b for b in bounds if b[3]!=6]
    oth=min(other)
    assert oth[0]>point3[1], (oth,point3)
    # Both segments touching the minimum were certified monotonic.
    assert len(bounds)-len(other)==2
    assert low==point3[0]
    out=dict(scale=str(S),atanh_terms=N,prime_limit=2*X0,prime_count=len(primes),
             X0=X0,segments=len(bounds),increasing=cnt[0],decreasing=cnt[1],curvature_bound=cnt[2],
             min_at_X=3,min_B_scaled=list(map(str,point3)),min_other_segment_lower_scaled=str(oth[0]),
             min_other_segment_endpoints_twice_X=list(oth[1:3]),max_endpoint_interval_width_scaled=str(max_width),
             all_positive=True,exact_global_min_location_certified=True)
    print(json.dumps(out,indent=2));Path(__file__).with_name('certificado_finito.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()

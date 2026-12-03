"""Numerical checks of the exact signed-ramp identity, NOT a sign certificate."""
from bisect import bisect_right
from math import log,sqrt
from pathlib import Path
import json
from certificar_banda import sieve
h=log(2); A=6*sqrt(2)-8

def T(t):return max(0,h-abs(log(t)))
def check(X,powers):
    terms=[]
    for p in sieve(2*X):
        n=p
        while n<=2*X:
            terms.append((n,log(p)))
            if not powers:break
            n*=p
    terms.sort();ns=[n for n,_ in terms];sa=[0.0];sb=[0.0]
    for n,w in terms:sa.append(sa[-1]+w/n);sb.append(sb[-1]+w)
    def V(t):
        k=bisect_right(ns,t*X)
        return t*X*sa[k]-sb[k]
    pts=sorted({0.5,1.0,2.0}|{n/X for n in ns if X/2<n<2*X})
    def integrand(t):return t**(-1.5)*T(t)*V(t)
    integ=0.0
    for a,b in zip(pts,pts[1:]):
        N=64; d=(b-a)/N
        integ+=d/3*(integrand(a)+integrand(b)+sum((4 if j%2 else 2)*integrand(a+j*d) for j in range(1,N)))
    right=sqrt(2)*V(.5)-2*V(1)+V(2)/sqrt(2)-integ/4
    direct=sum(w/sqrt(n/X)*T(n/X) for n,w in terms)
    err=abs(right-direct)
    assert err<1e-7,(X,powers,err)
    return dict(X=X,prime_powers=powers,direct=direct,signed_ramps=right,abs_error=err)
out=[check(X,b) for X in (16,100,1000,10000) for b in (False,True)]
print(json.dumps(out,indent=2));Path(__file__).with_name('contrastes_rampas.json').write_text(json.dumps(out,indent=2)+'\n')

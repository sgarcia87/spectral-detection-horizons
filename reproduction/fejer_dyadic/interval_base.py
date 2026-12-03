"""Exact integer outward-rounded intervals; no zeta zeros, no RH, no external deps."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from functools import lru_cache
import json
from pathlib import Path
S=10**100
class I:
    def __init__(self,x=0,hi=None):
        if hi is not None: self.lo,self.hi=int(x),int(hi); return
        x=Q(x); self.lo=x.numerator*S//x.denominator; self.hi=-((-x.numerator*S)//x.denominator)
    def __add__(a,b):
        if not isinstance(b,I):b=I(b)
        return I(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo)
    def __sub__(a,b):return a+-asI(b)
    def __rsub__(a,b):return asI(b)+-a
    def __mul__(a,b):
        b=asI(b); t=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi];return I(min(t)//S,-((-max(t))//S))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=asI(b);assert not b.lo<=0<=b.hi
        t=[Q(S*S,b.lo),Q(S*S,b.hi)];lo=min(t);hi=max(t);return a*I(lo.numerator//lo.denominator,-((-hi.numerator)//hi.denominator))
    def __pow__(a,k):
        if k<0:return I(1)/(a**(-k))
        res=I(1)
        while k:
            if k&1:res=res*a
            a=a*a;k//=2
        return res
    def widen(a,b):
        b=asI(b);assert b.lo>=0;return I(a.lo-b.hi,a.hi+b.hi)
    def midpoint(a):return float(Q(a.lo+a.hi,2*S))
    def lower(a):return float(Q(a.lo,S))
    def upper(a):return float(Q(a.hi,S))
def asI(x):return x if isinstance(x,I) else I(x)
# log x = 2 atanh((x-1)/(x+1)), with a geometric remainder.
def log_unit(x):
    assert Q(1)<=x<=Q(2)
    t=I((x-1)/(x+1)); t2=t*t; u=t; v=I(0); K=115
    for k in range(K):v+=u/Q(2*k+1);u*=t2
    return 2*v+I(0,(2*u/((2*K+1)*(1-t2))).hi)
LOG2=log_unit(Q(2))
@lru_cache(None)
def log_q(x):
    x=Q(x);assert x>0;k=0
    while x>=2:x/=2;k+=1
    while x<1:x*=2;k-=1
    return k*LOG2+log_unit(x)
def log_i(x):return I(log_q(Q(x.lo,S)).lo,log_q(Q(x.hi,S)).hi)
# Machin pi; alternating remainder with first omitted term.
def atan_inv(n):
    K=90; v=sum((Q((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(K)),Q(0));e=Q(1,(2*K+1)*n**(2*K+1));return I(v).widen(e)
PI=16*atan_inv(5)-4*atan_inv(239);LOGPI=log_i(PI)
# Bernoulli numbers and Euler--Maclaurin remainder bounds.
B=[Q(1)]
for n in range(1,51):B.append(-sum((comb(n+1,k)*B[k] for k in range(n)),Q(0))/(n+1))
M=256; P=24
# Euler gamma: harmonic expansion, remainder bounded by first omitted Bernoulli term.
H=sum((Q(1,k) for k in range(1,M+1)),Q(0))
GAMMA=(I(H-Q(1,2*M)+sum((B[2*k]/(2*k*M**(2*k)) for k in range(1,P+1)),Q(0)))-log_q(Q(M))).widen(abs(B[2*P+2])/((2*P+2)*M**(2*P+2)))
@lru_cache(None)
def zeta_int(s):
    v=sum((Q(1,k**s) for k in range(1,M)),Q(0))+Q(1,(s-1)*M**(s-1))+Q(1,2*M**s)
    rising=1
    for j in range(1,2*P):
        rising*=s+j-1
        if j%2==1:
            term=B[j+1]*rising/(factorial(j+1)*M**(s+j));v+=term
    # |periodic Bernoulli B_2P| <= |B_2P|, integrated derivative gives bound abs(last term)
    return I(v).widen(abs(term))
def prime_powers(X):
    sieve=bytearray(b'\x01')*(X+1);sieve[:2]=b'\x00\x00'
    for p in range(2,isqrt(X)+1):
        if sieve[p]:sieve[p*p:X+1:p]=b'\x00'*((X-p*p)//p+1)
    for p in range(2,X+1):
        if sieve[p]:
            m=p
            while m<=X:
                yield m,p;m*=p
def arch(a,N):
    B0=2*a-1
    H=[I(Q(1,a)+Q(1,a-1))+ (I(sum((Q(1,k) for k in range(1,a//2)),Q(0)))-GAMMA-LOGPI)/2]
    for n in range(1,N):
        v=I(sum((-Q(B0,(a-t)**2)*(1-Q(B0,a-t))**(n-1) for t in (0,1)),Q(0)))
        for j in range(1,n+1):
            v+=(zeta_int(j+1)-sum((Q(1,k**(j+1)) for k in range(1,a//2)),Q(0)))*Q(comb(n-1,j-1)*B0**j*(-1)**(j+1),2**(j+1))
        H.append(v)
    return H
def moments(a,N,X):
    H=arch(a,N)
    for m,p in prime_powers(X):
        x=(2*a-1)*log_q(Q(m));w=log_q(Q(p))/m**a
        L0=I(1);L1=1-x
        H[0]-=w
        if N>1:H[1]-=w*(L1-L0)
        for n in range(2,N):
            L2=((2*n-1-x)*L1-(n-1)*L0)/n;H[n]-=w*(L2-L1);L0,L1=L1,L2
    return [H[0]]+[v/2 for v in H[1:]]
def tail_bounds(a,N,X,r):
    sig=Q(1,2)+Q(2*a-1,2)*(1-r)/(1+r)
    u=(sig-1).numerator//(sig-1).denominator;assert u>=1
    # replace fractional sigma-1 by smaller integer u; sum log m / m^(1+u) <= integral from X
    B=(log_q(Q(X))/u+Q(1,u*u))/X**u
    return [B]+[B*Q(1,2)/r**n for n in range(1,N)],u

def ldl(c,N):
    L=[[I(0) for _ in range(N)] for _ in range(N)];D=[]
    for i in range(N):
        d=c[0]-sum((L[i][k]**2*D[k] for k in range(i)),I(0))
        if d.lo<=0:return False,D+[d]
        D.append(d)
        for j in range(i+1,N):L[j][i]=(c[j-i]-sum((L[j][k]*L[i][k]*D[k] for k in range(i)),I(0)))/d
    return True,D

def main():
    results=[];X=512;r=Q(1,16)
    for a,N in [(8,6),(16,12),(32,25),(64,40)]:
        raw=moments(a,N,X); bounds,u=tail_bounds(a,N,X,r)
        exact=[c.widen(b) for c,b in zip(raw,bounds)]
        ok,D=ldl(exact,N)
        row=dict(a=a,N=N,X=X,r=str(r),integer_tail_exponent=u,passed=ok,c0=[raw[0].lower(),raw[0].upper()],max_tail_bound=max(b.upper() for b in bounds),pivot_lower=[x.lower() for x in D])
        row["moment_intervals_scaled"]=[[str(x.lo),str(x.hi)] for x in exact]
        row["pivot_intervals_scaled"]=[[str(x.lo),str(x.hi)] for x in D]
        assert ok, (a,N)
        results.append(row); print('CERT',a,N,ok,'max tail',f'{row["max_tail_bound"]:.4g}','min pivot lower',f'{min(row["pivot_lower"]):.4g}',flush=True)
    # Exact negative 2x2 principal minor in raw finite Euler-product truncation.
    raw_tests=[]
    for a in [2,4,8,16,32]:
        c=moments(a,65,X);hits=[]
        for n in range(1,len(c)):
            if c[n].lo>c[0].hi or -c[n].hi>c[0].hi:hits.append(n)
        row=dict(a=a,X=X,first_certified_violation=hits[0] if hits else None)
        if hits:row.update(c0=c[0].midpoint(),c_n=c[hits[0]].midpoint())
        raw_tests.append(row);print('RAW',row,flush=True)
    out=dict(certificates=results,raw_truncations=raw_tests,precision_integer_scale_digits=100,prime_cutoff=X)
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()

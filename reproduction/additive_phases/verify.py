"""Control with piecewise linear W0, not the infinite smoothed Fejer window.
No claim of a bound at the untranslated phase. Python 3 + NumPy.
"""
from math import gcd,lcm,pi,log
from pathlib import Path
from fractions import Fraction
import numpy as np
import json

def sieve(N):
    mu=np.ones(N+1,dtype=np.int64); mu[0]=0
    isp=np.ones(N+1,dtype=bool); isp[:2]=False
    for p in range(2,int(N**.5)+1):
        if isp[p]: isp[p*p::p]=False
    lam=np.zeros(N+1)
    for pp in np.flatnonzero(isp):
        p=int(pp); mu[p::p]*=-1
        if p*p<=N: mu[p*p::p*p]=0
        n=p
        while n<=N:
            lam[n]=log(p); n*=p
    return mu,lam

def W(t): return np.maximum(0,np.minimum(2*t-1,2-t))
def V(t): return W(t)-W(t/2)/2

def fourierW(x):
    # W''=2 delta_{1/2}-3 delta_1+delta_2.
    return (2*np.exp(-1j*pi*x)-3*np.exp(-2j*pi*x)+np.exp(-4j*pi*x))/(-4*pi*pi*x*x)
def fourierV(x): return fourierW(x)-fourierW(2*x)

def coeff(D,mu):
    a=mu[1:D+1]*np.log(D/np.arange(1,D+1)); b=np.zeros(D+1)
    w=np.r_[0,a/np.arange(1,D+1)]
    for m in range(1,D+1):
        # B_q = sum_{q|d} a_d/d. Vectorizing over q for fixed m.
        k=D//m
        b[1:k+1]+=w[m:(k+1)*m:m]
    return a,b

def mass(X,D,b,R=128):
    q=np.arange(1,D+1,dtype=np.int64); s=0.; by=np.zeros(D)
    for r in range(1,R+1):
        j=np.gcd(q,r)==1
        z=2*X*X*b[1:][j]**2*abs(fourierV(X*r/q[j]))**2
        by[j]+=z
    s=float(by.sum())
    # |W^| <= 6/(4 pi^2 xi^2); |V^| <= 7.5/(4 pi^2 xi^2).
    # Omitted +/-r: sum_{r>R} r^-4 <= 1/(3 R^3).
    tail=float(2*(7.5/(4*pi*pi))**2/(3*R**3*X**2)*np.sum(b[1:]**2*q.astype(float)**4))
    return s,tail,float(by[q<=D/10].sum()/s),float(by[q>D/2].sum()/s)

def phase(X,D,a,t):
    out=np.zeros_like(t,dtype=float)
    for d in range(1,D+1):
        if a[d-1]==0: continue
        r=t%d
        for m in range(1,4*X//d+3): out+=a[d-1]*V((d*m-r)/X)
    return out

def meansquare(y):
    # Exact integration of a linear interpolant on equally spaced intervals.
    return float(np.mean((y[:-1]**2+y[:-1]*y[1:]+y[1:]**2)/3))

def local_from_primes(X,lam,t):
    n=np.arange(len(lam)); P=np.cumsum(lam); Q=np.cumsum(n*lam)
    def H(b):
        s=t+b*X; k=np.floor(s).astype(int);return s*P[k]-Q[k]
    def sumW(scale):return (2*H(.5*scale)-3*H(scale)+H(2*scale))/(scale*X)
    return sumW(1)-sumW(2)/2

# exact covariance of centered integer residues on small periods (independent check of additive arithmetic).
checks=0
for d in range(1,17):
    for e in range(1,17):
        L=lcm(d,e); s=sum((2*(n%d)-d+1)*(2*(n%e)-e+1) for n in range(L))
        assert Fraction(s,4*d*e*L)==Fraction(gcd(d,e)**2-1,12*d*e)
        checks+=1

# Direct full-period integration vs Fourier series, without sampling approximation.
full=[]
for X in [1,2]:
    D=5*X; mu,lam=sieve(D);a,b=coeff(D,mu);L=lcm(*range(1,D+1));t=np.arange(0,L*2+1)/2
    y=phase(X,D,a,t); direct=meansquare(y); spectral,tail,_,_=mass(X,D,b,128)
    assert abs(float(np.mean((y[:-1]+y[1:])/2)))<1e-10
    assert spectral-1e-10<=direct<=spectral+tail+1e-10
    full.append(dict(X=X,D=D,period=L,mean_square_direct=direct,spectral_partial=spectral,omitted_modes_upper=tail))

rows=[]; independent=0
for X in [10,100,1000,10000]:
    D=5*X; mu,lam=sieve(D);a,b=coeff(D,mu)
    if X<=1000:
        t=np.array([0.,X/7,X/2,X]); direct=phase(X,D,a,t); prime=local_from_primes(X,lam,t)
        err=float(max(abs(direct-prime))); assert err<1e-8;independent+=len(t)
    else:err=None
    spec,tail,small,large=mass(X,D,b,128)
    t=np.arange(2*X+1)/2; y=local_from_primes(X,lam,t)
    # Neighboring rational frequencies 1/q and 1/(q+1) on an interval of length H=X.
    q=next(q for q in range(D-2,D//2,-1) if b[q]!=0 and b[q+1]!=0 and min(abs(fourierV(X/q)),abs(fourierV(X/(q+1))))>1e-8)
    diff=1/(q*(q+1)); overlap=float(np.sinc(X*diff))
    rows.append(dict(X=X,D=D,period_variance_over_X=spec/X,omitted_upper_over_X=tail/X,
       rms_period_over_sqrtX=float(np.sqrt(spec/X)),rms_local_over_sqrtX=float(np.sqrt(meansquare(y)/X)),
       J2_over_sqrtX=float(y[0]/np.sqrt(X)),fraction_small_denominators=small,
       fraction_large_denominators=large,adjacent_active_denominators=[q,q+1],nearest_frequency_overlap=overlap,identity_max_abs_error=err))
# Negative control: if the volume cancellation is removed, mean is generally not zero.
X=2;D=10;mu,_=sieve(D);a,b=coeff(D,mu);mean_without_dilation=.75*X*b[1]
assert abs(mean_without_dilation)>1e-6
out=dict(window='W0(t)=max(0,min(2t-1,2-t)), lambda=2',exact_integer_residue_checks=checks,independent_translations_checked=independent,full_period_checks=full,rows=rows,negative_control_mean_without_dilation=float(mean_without_dilation))
s=json.dumps(out,indent=2,sort_keys=True)+'\n';Path(__file__).with_name('results.json').write_text(s);print(s,end='')

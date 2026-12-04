"""Finite algebraic checks and numerical controls; analytic claims are in README.md."""
from fractions import Fraction as Q
from itertools import product
from math import log, sqrt, fsum, isqrt
from pathlib import Path
import json

# 1. Character orthogonality and rigidity in finite sign groups.
# Walsh characters on C2^r; formal degree one and principal exponent <=1.
# This is a finite control, not a proof for arbitrary compact groups.
census=[]
for r,bound in [(1,8),(2,5),(3,2)]:
    n=2**r
    matrix=[[(-1)**((j&k).bit_count()) for j in range(n)] for k in range(n)]
    for i in range(n):
        for j in range(n):
            assert sum(matrix[k][i]*matrix[k][j] for k in range(n))==n*(i==j)
    tested=accepted=0
    for tail in product(range(-bound,bound+1),repeat=n-1):
        e=(1-sum(tail),)+tail
        if not -bound<=e[0]<=1:continue
        tested+=1
        F=[sum(a*b for a,b in zip(row,e)) for row in matrix]
        if min(F)>=0:
            accepted+=1
            assert e==(1,)+(0,)*(n-1)
    assert accepted==1
    census.append(dict(rank=r,exponent_bound=bound,tested=tested,nonnegative=accepted))

# 2. First-order prime coefficients of a nonlinear rational expression.
# U=L(s,chi_5)-1, V=zeta(2s-1)-1, W=2^-s.
# R=(1+2U+3V-2W+UV)/(1-U+V+W+U^2).
# log R has linear term 3U+2V-3W. Higher products have composite indices.
N=256
chi=lambda n: (0,1,-1,-1,1)[n%5]

def add(*xs):return [sum(a) for a in zip(*xs)]
def scale(x,k):return [k*a for a in x]
def conv(x,y):
    z=[0]*(N+1)
    for i in range(1,N+1):
        if x[i]:
            for j in range(1,N//i+1):
                if y[j]: z[i*j]+=x[i]*y[j]
    return z

def log_series(x):
    assert x[1]==0
    power=x[:]; out=[Q(0)]*(N+1)
    for k in range(1,N.bit_length()):
        out=add(out,scale(power,Q((-1)**(k-1),k)))
        power=conv(power,x)
    assert not any(power)
    return out

U=[0,0]+[chi(n) for n in range(2,N+1)]
V=[0]*(N+1)
for n in range(2,isqrt(N)+1):V[n*n]=n
W=[0]*(N+1);W[2]=1
num=add(scale(U,2),scale(V,3),scale(W,-2),conv(U,V))
den=add(scale(U,-1),V,W,conv(U,U))
coeff=add(log_series(num),scale(log_series(den),-1))

def prime_list(n):
    s=bytearray(b'\x01')*(n+1);s[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if s[p]:s[p*p::p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if s[p]]

pr=prime_list(N)
for p in pr:assert coeff[p]==3*chi(p)-3*(p==2)
composite=next(n for n in range(2,N+1) if n not in pr and coeff[n])

# 3. Reflected rational local multiplier, all divisor on line, no real poles.
# P=(1+3 x^2)/(1+3 x+3 x^2), x=3^-s.
# T_k(a) = r_+^k+r_-^k with roots of r^2-ar+3.
p=3

def powers(a,kmax):
    t=[2,a]
    for k in range(2,kmax+1):t.append(a*t[-1]-p*t[-2])
    return t

T0,T3=powers(0,244),powers(3,244)
neg=[]
for k in range(4,245,12):
    b=(-1)**(k-1)*(T0[k]-T3[k])
    assert b==-3*p**(k//2)
    assert 1+b<0
    neg.append(k)
# Check reciprocity of the quadratics as polynomial coefficients.
for a in (0,3):
    v=[1,a,3]
    assert all(v[k]==v[2-k]*Q(3)**(k-1) for k in range(3))

# 4. Positive Euler quotient when real-pole prohibition is removed.
# Z=zeta^2/L(s,chi_5), p-good weights (2-chi(p)^k)log p.
checks=0
for p in pr:
    for k in range(1,21):
        val=2-chi(p)**k
        assert val>=1;checks+=1

# 5. Shifted zeta quotient P=1/zeta(s+a), positive Mangoldt but no reflection.
# Finite numerical prime budgets. The PNT gives asymptotics analytically.
Xmax=2_000_000
primes=prime_list(Xmax)
rows=[]
for X in [100,1000,10000,100000,1000000,2000000]:
    pp=[p for p in primes if p<=X]
    vals={str(a):fsum(log(p)/p**a for p in pp)/sqrt(X) for a in (.25,.5,.75)}
    # Unit shift a=0.5 has D_1 ~2sqrt(X); chi5/ zeta unitary
    # quotient has linear deficit on inert primes.
    unit=fsum((1-chi(p))*log(p) for p in pp)/X
    rows.append(dict(X=X,prime_count=len(pp),D1_over_sqrtX=vals,unitary_chi5_deficit_over_X=unit))

out=dict(finite_character_census=census,prime_linear_coefficient_checks=len(pr),
    composite_log_coefficient_example={'n':composite,'value':str(coeff[composite])},
    local_reciprocity_checks=6,local_negative_power_progression=neg,
    real_pole_control_prime_power_checks=checks,prime_budget_rows=rows,
    scope='Finite exact controls and non-certified floating-point samples. No nontrivial admissible multiplier with finite budget constructed. No RH premise.')
s=json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n'
Path(__file__).with_name('results.json').write_text(s)
print(s,end='')

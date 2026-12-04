"""Exact bounds and reproducible numerical controls, not RH or a proof by tests."""
from fractions import Fraction as Q
from math import exp, expm1, sin, pi, comb, factorial, isqrt
import cmath, json
from pathlib import Path
b=Q(3,4); L=65; h=Q(1,4); a=Q(251,4); B=Q(261,4)
q=Q(3,16384)
# Analytic ingredients pi<4, sin(pi/4)>1/2, exp(1/2)>3/2, 2<e<3.
assert L-h>64 and B==L+h and a==L-2-h
assert 12*Q(1,2**16)==q
r=B*q/(1-q); assert r==Q(783,65524)<Q(1,64)
assert Q(31,32)-Q(33,32)*Q(3,4)==Q(25,128)>0
assert B/16<5 and q*3**5<1
assert 1-2*q>0
# Exact divisor-inversion coefficients.
N=4096
mu=[1]*(N+1);mu[0]=0; sieve=[True]*(N+1);sieve[:2]=[False,False]
for p in range(2,N+1):
    if sieve[p]:
        for k in range(p,N+1,p):
            mu[k]*=-1
            if k>p:sieve[k]=False
        for k in range(p*p,N+1,p*p):mu[k]=0
sums=[0]*(N+1)
for d in range(1,N+1):
    for k in range(d,N+1,d):sums[k]+=mu[d]
assert sums[1]==1 and all(v==0 for v in sums[2:])

c=pi/(2*sin(pi/4)*(-expm1(-.5)))
assert c<12

def H(s):
    z=(.75-s)*.25
    return .5 if z==0 else .5*cmath.sinh(z)/z

def F(s):return c*H(s)*cmath.exp(-(s-.75)*65)*(1-cmath.exp(2*(s-1)))

def simpson(fun,lo,hi,n=256):
    step=(hi-lo)/n
    return step/3*(fun(lo)+fun(hi)+sum((4 if j%2 else 2)*fun(lo+j*step) for j in range(1,n)))

def F_integrated(s):
    return c*(simpson(lambda t:cmath.exp((.75-s)*t),64.75,65.25)
        -exp(-.5)*simpson(lambda t:cmath.exp((.75-s)*t),62.75,63.25))

rho=.75+1j*pi
assert abs(F(rho)+1)<1e-12 and F(1)==0
samples=[rho, rho.conjugate(),1,1.25,1.5+3j,.8+.5j,.99+2j]
errs=[abs(F(s)-F_integrated(s)) for s in samples]
assert max(errs)<1e-8
# Direct count from (6). The two weighted boxes have identical mass, opposite signs.
def count_normalized(t):
    def int_box(center):
        z=min(max(t,center-.25),center+.25)
        return 4*exp(-(center-.25)/4)*(-expm1(-(z-(center-.25))/4))
    return 1+c*(int_box(65)-exp(-.5)*int_box(63))
counts=[(t,count_normalized(t)) for t in (0,62,62.75,63,63.25,64,64.75,65,65.25,70,100)]
assert all(abs(v-1)<float(q) for _,v in counts)
assert abs(counts[-1][1]-1)<1e-15

# Box convolution evaluated exactly as rational splines on rational input.
# Formula (tf)*f^(k-1)=t/k*f^k.
def box_power(k,x):
    if k==1:return Q(int(-h<=x<h))
    if abs(x)>=k*h:return Q(0)
    return sum(Q((-1)**j*comb(k,j))*max(Q(0),x+k*h-2*h*j)**(k-1) for j in range(k+1))/factorial(k-1)

def vnorm(t):
    # normalized e^-t v(t); compact support makes the sum finite.
    t=Q(t); x=float(t); ans=-expm1(-x)
    for k in range(1,int(t/a)+1):
        d=sum(comb(k,j)*(-exp(-.5))**j*float(box_power(k,t-k*L+2*j)) for j in range(k+1))
        ans+=(-1)**(k-1)*x/k*c**k*exp(-x/4)*d
    return ans

# Dense sample of v on first six convolution bands; include non-boundary points.
points=[Q(j,4)+Q(1,16) for j in range(1,4*400)]
ratios=[]
for t in points:
    x=float(t); ratio=vnorm(t)/(-expm1(-x));ratios.append(ratio)
    assert 31/32<=ratio<=33/32
# Numerical inversion of prime powers, partial sum with rigorous coarse bound on omitted terms.
prime_samples=[Q(1,16),Q(1),Q(10),Q(63),Q(65),Q(126),Q(130),Q(190),Q(256),Q(400)]
rows=[];K=512
for t in prime_samples:
    x=float(t); baseline=-expm1(-x)
    approx=sum(mu[j]/j*exp(-x*(1-1/j))*vnorm(t/j) for j in range(1,K+1))/baseline
    tail=33/(32*K)
    assert approx-tail>25/128-1e-10
    rows.append({'t':float(t),'truncated_ratio':approx,'tail_bound':tail})
# A control of the nonvanishing multiplier, not used to establish it.
z=rho-.5; hh=__import__('math').log(2)
M=2*(cmath.cosh(hh*z)-1)/(z*z);assert abs(M)>0.01
out={'rational_bound_weighted_norm':str(q),'rational_bound_log_derivative_correction':str(r),
     'rational_prime_density_lower_ratio':str(Q(25,128)),'divisor_inverse_coefficients_checked':N,
     'c_float':c,'rho':[rho.real,rho.imag],'F_rho_error':abs(F(rho)+1),'F_1_error':abs(F(1)),
     'quadrature_transform_checks':len(samples),'max_quadrature_error':max(errs),
     'normalized_count_samples':counts,'v_sample_count':len(ratios),'v_ratio_range':[min(ratios),max(ratios)],
     'prime_density_checks':rows,'triangular_multiplier_abs':abs(M),'RH_assumed':False,
     'note':'Float samples are controls; rational and analytic bounds in README prove positivity.'}
s=json.dumps(out,indent=2,ensure_ascii=False)+'\n'
Path(__file__).with_name('results.json').write_text(s);print(s,end='')

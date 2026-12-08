"""Finite numerical smoke test of the two-zero inverse-moment bound."""
import gzip,hashlib,itertools,json,sys
from fractions import Fraction as F
import mpmath as mp
p=sys.argv[1]
with open(p,'rb') as f: assert hashlib.sha256(f.read()).hexdigest()=='6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da'
with gzip.open(p,'rt') as f: txt=list(itertools.islice(f,100000))
mp.mp.dps=35
t=list(map(mp.mpf,txt))
pairs=sorted((b-a,j,a) for j,(a,b) in enumerate(zip(t,t[1:]),1))[:5]
res=[]
for gap,j,a in pairs:
    eta=gap+mp.mpf('8e-9')
    assert eta<=mp.mpf(1)/16
    T=a-mp.mpf('4e-9')
    # M test uses the anchor height upper endpoint, allowing for rounding.
    M=16*(a+mp.mpf('4e-9'))*(16*eta)**2
    pts=[a+eta*k/4 for k in range(-4,5)]
    values=[abs(mp.zeta(mp.mpc(mp.mpf('0.5')+eta,v))) for v in pts]
    ratio=max(values)/M
    assert ratio < 1
    res.append(dict(index=j,delta=float(gap),height=float(a),point_bound_ratio=float(ratio)))

# Closed-form inverse moment at p=2 of z^r for centered interval [-eta,eta].
# Double-zero unscaled growth 8x per halving; single-zero growth 2x.
for r,c in [(1,mp.pi/2),(2,mp.pi/4+mp.mpf(1)/2)]:
    vals=[]
    for n in range(4,9):
        eta=mp.mpf(2)**(-n)
        v=mp.quad(lambda u: (1+u*u)**(-r),[-1,0,1])*eta**(1-2*r)
        assert mp.almosteq(v,c*eta**(1-2*r))
        vals.append(v)
    for a,b in zip(vals,vals[1:]): assert mp.almosteq(b/a,2**(2*r-1))

# Example p=2, beta=1, A=1+eps where eps=1/10.
p,beta,A=F(2),F(1),F(11,10)
critical=(A+p)/(2*p-1-beta)
assert critical==F(31,20)
assert 2*(2*p-1-beta)>A+p
assert F(3,2)*(2*p-1-beta)<A+p
print(json.dumps(dict(prefix=len(t),pair_checks=res,synthetic_halving_ratios=[2,8],test_example_critical_B=str(critical)),indent=2))

"""Finite numerical sanity check and exact combinatorial controls; no global bound."""
import gzip,sys,re,hashlib,itertools,json,random
from pathlib import Path
import mpmath as mp
p=Path(sys.argv[1] if len(sys.argv)>1 else 'zeros6.gz')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da'
with gzip.open(p,'rt') as f: txt=list(itertools.islice(f,160))
def run(dps):
    with mp.workdps(dps):
        t=list(map(mp.mpf,txt))
        der=[abs(mp.zeta(mp.mpc(mp.mpf('0.5'),x),derivative=1)) for x in t]
        # Along line for y>=1: |zeta''(1/2+iy)| <= 16y+18.
        # On [t_j,t_(j+1)] both endpoints obey Taylor bound.
        max_ratio=max(2*max(a,b)/((v-u)*(16*v+18))
                    for a,b,u,v in zip(der,der[1:],t,t[1:]))
        return dict(t_end=float(t[-1]),minimum_derivative=float(min(der)),
                    max_ratio=float(max_ratio),derivs=[float(d) for d in der])
A,B=run(25),run(38)
err=max(abs(a-b) for a,b in zip(A['derivs'],B['derivs']))
assert err<1e-14 and B['max_ratio']<1
Ds=sorted(B['derivs']); curve=[]
def worst(a,w): return max(sum(a[i:i+w]) for i in range(len(a)-w+1))
def pair_pressure(a): return [min(x,y) for x,y in zip(a,a[1:])]
for k in (8,16,32):
    b=[x<=Ds[k-1] for x in B['derivs']]
    curve.append(dict(flagged=k,adjacent_edges=sum(pair_pressure(b)),max_in_width17=worst(pair_pressure(b),17)))
rng=random.Random(8227)
for trial in range(500):
    n=rng.randrange(18,70);a=[rng.randrange(8) for _ in range(n)]
    w=rng.randrange(1,n); cutoff=rng.randrange(8)
    for i in range(n-w):
        q=a[i:i+w+1]
        z=pair_pressure(q)
        e=sum((x>cutoff and y>cutoff) for x,y in zip(q,q[1:]))
        assert sum(z)<=w*cutoff+e*max(0,max(q)-cutoff)
I=[10000 if i%2==0 else 0 for i in range(32)]
C=sorted(I,reverse=True)
assert sum(I)==sum(C) and worst(pair_pressure(I),16)==0 and worst(pair_pressure(C),16)==150000
print(json.dumps(dict(first_zeros=len(txt),consecutive_edges=len(txt)-1,t_end=B['t_end'],
    min_abs_derivative=B['minimum_derivative'],max_taylor_ratio=B['max_ratio'],
    max_abs_difference_of_precision_runs=err,flags=curve,
    synthetic_isolated_pressure=0,synthetic_clustered_pressure=150000,
    exact_combinatorial_controls=500),indent=2))

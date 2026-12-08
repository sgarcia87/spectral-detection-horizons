"""Controls independent of the unavailable Odlyzko table."""
from fractions import Fraction as F
import random, math,json
from pathlib import Path
import mpmath as mp
rng=random.Random(8227);windows=0
for _ in range(500):
 n=rng.randrange(18,70);a=[rng.randrange(8) for i in range(n)];w=rng.randrange(1,n);h=rng.randrange(8)
 for i in range(n-w):
  q=a[i:i+w+1];edges=[min(x,y) for x,y in zip(q,q[1:])];e=sum(x>h and y>h for x,y in zip(q,q[1:]));assert sum(edges)<=w*h+e*max(0,max(q)-h);windows+=1
rng=random.Random(42231)
for _ in range(1000):
 t=[F(1)]
 for i in range(rng.randrange(2,80)):t.append(t[-1]+F(rng.randrange(0,10),20))
 for A in [1,2,3]:
  v=[t[0]]+[b for a,b in zip(t,t[1:]) if b-a>=(1+b)**(-A)]
  assert all(b-a>=(1+b)**(-A) for a,b in zip(v,v[1:]))
mp.mp.dps=35
halving=[]
for r,c in [(1,mp.pi/2),(2,mp.pi/4+mp.mpf(1)/2)]:
 vals=[mp.quad(lambda u:(1+u*u)**(-r),[-1,0,1])*(mp.mpf(2)**(-n))**(1-2*r) for n in range(4,9)]
 assert all(mp.almosteq(v,c*(mp.mpf(2)**(-n))**(1-2*r)) for n,v in zip(range(4,9),vals))
 assert all(mp.almosteq(b/a,2**(2*r-1)) for a,b in zip(vals,vals[1:]));halving.append(2**(2*r-1))
partial=mp.mpf(0);zero_sums=[]
for i in range(1,21):
 r=mp.zetazero(i);partial+=2*abs((2**r-1)/r)**2
 if i in (1,5,10,20):zero_sums.append({'prefix':i,'ordinary_log_mean_partial_sum':str(partial),'octave_partial_sum':str(partial*mp.log(2))})
xi=mp.mpf('1.5')-mp.log(mp.pi)/2-mp.euler/2+mp.zeta(2,derivative=1)/mp.zeta(2)
result={'threshold_random_models':500,'threshold_windows':windows,'rational_pruning_controls':3000,'inverse_moment_halving':halving,'zero_partial_sums_numerical_only':zero_sums,'conditional_Q_limsup_bound_numeric':str(12*xi),'scope':'exact combinatorial controls and numerical mpmath checks, not a replay of the missing zeros6.gz or an interval certificate'}
Path(__file__).with_name('controls_results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

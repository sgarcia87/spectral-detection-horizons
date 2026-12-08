"""Independent numerical check of first nine Q coefficients; not Arb verification."""
import mpmath as mp, json, math, re, time
from pathlib import Path
D=8;K=60;mp.mp.dps=65
start=time.monotonic()
mu=[1]*(K+1)
for p in range(2,K+1):
 if all(p%d for d in range(2,math.isqrt(p)+1)):
  for j in range(p,K+1,p): mu[j]*=-1
  for j in range(p*p,K+1,p*p):mu[j]=0
acc=[mp.mpf(0)]*(D+1)
for k in range(1,K+1):
 if not mu[k]:continue
 # Laurent-free local expansion in t about 2k, then composition t=3kz/(1-z).
 f=[mp.zeta(2*k,derivative=i)/math.factorial(i) for i in range(D+2)]
 q=[]
 for n in range(D+1):q.append(((n+1)*f[n+1]-sum(f[i]*q[n-i] for i in range(1,n+1)))/f[0])
 acc[0]-=mu[k]*q[0]
 for n in range(1,D+1):acc[n]-=mu[k]*sum(q[j]*(3*k)**j*math.comb(n-1,j-1) for j in range(1,n+1))
out=[acc[n]+(3*acc[n-1] if n>=1 else 0)+(2*acc[n-2] if n>=2 else 0) for n in range(D+1)]
root=Path(__file__).parent
old=[mp.mpf(re.search(r'\[([^ ]+)',line)[1]) for line in (root/'4/intervalos.txt').read_text().splitlines()]
rows=[{'n':n,'Q':mp.nstr(v,47),'abs_difference_from_archived_midpoint':mp.nstr(abs(v-old[n]),8)} for n,v in enumerate(out)]
result={'scope':'numerical only, mpmath differentiated zeta at real points; no Arb recreation','K':K,'precision_digits':mp.mp.dps,'rows':rows,'analytic_tail_upper_n8':mp.nstr(8*mp.mpf(2)**(2-mp.mpf(7)*mp.mpf(K+1)/5)*4**D,15),'elapsed_seconds':time.monotonic()-start}
(root/'coeffs_results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

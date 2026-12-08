"""Independent numerical check using sieve and piecewise integration; not interval certified."""
import numpy as np, math,json
from pathlib import Path
N=2**24
s=np.ones(N+1,dtype=np.bool_);s[:2]=False
for p in range(2,math.isqrt(N)+1):
 if s[p]:s[p*p::p]=False
P=np.flatnonzero(s); L=np.log(P.astype(np.longdouble)); sums=np.r_[np.longdouble(0),np.cumsum(L,dtype=np.longdouble)]; sq=np.r_[np.longdouble(0),np.cumsum(L*L,dtype=np.longdouble)]
c=np.sqrt(np.longdouble(2))-1
rows=[]
for j in range(10,23):
 X=2**j
 # Breakpoints where either theta(x) or theta(2x) changes.
 v=np.unique(np.r_[2*X,4*X,P[(P>2*X)&(P<4*X)],2*P[(P>X)&(P<2*X)]]).astype(np.longdouble)/2
 a=v[:-1];b=v[1:];mid=(a+b)/2;h=(b-a)/2
 lo=np.searchsorted(P,mid,side='right');hi=np.searchsorted(P,2*mid,side='right'); S=sums[hi]-sums[lo];D=sq[hi]-sq[lo]
 def integrate(n):
  nodes,weights=np.polynomial.legendre.leggauss(n); total=np.longdouble(0); plain=np.longdouble(0)
  for z,w in zip(nodes,weights):
   t=mid+h*z; e=(S-t)+c*np.sqrt(t); total+=np.sum(h*w*(e/t)**2,dtype=np.longdouble);plain+=np.sum(h*w*(e/X)**2,dtype=np.longdouble)
  return total,plain
 q3,plain=integrate(3); q5,_=integrate(5)
 diag=np.sum(D*(b-a)/(a*b),dtype=np.longdouble)
 rows.append({'j':j,'X':X,'intervals':len(a),'error_integral_dx_over_x2':float(q5),'error_integral_dx_over_X2':float(plain),'diagonal_dx_over_x2':float(diag),'quadrature_difference':float(abs(q3-q5))})
 print(rows[-1],flush=True)
result={'prime_limit':N,'prime_count':int(len(P)),'rows':rows,'log_average':float(sum(r['error_integral_dx_over_x2'] for r in rows)/(len(rows)*math.log(2))),'scope':'numerical independent control; not certified interval arithmetic'}
Path(__file__).with_name('windows_results.json').write_text(json.dumps(result,indent=2)+'\n')
print('LOG AVERAGE',result['log_average'])

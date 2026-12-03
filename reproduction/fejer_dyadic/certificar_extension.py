"""Integer certificate of the finite extension; analytic proof in README.
Requires published partial zero verification and explicit bounds, not global RH.
No floats, no large sieve, no zero ordinates. Run with Python 3, not -O.
"""
from fractions import Fraction as F
from certificar_banda import S, H as h, root, logint, ceil
from pathlib import Path
import json

def atan_bounds(n,N=30):
    p=sum((F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(N)),F(0))
    e=F(1,(2*N+1)*n**(2*N+1))
    return (p,p+e) if N%2==0 else (p-e,p)

def enc(lo,hi):
    return lo.numerator*S//lo.denominator,ceil(hi.numerator*S,hi.denominator)

a,b=atan_bounds(5);c,d=atan_bounds(239)
pil,pih=enc(16*a-4*d,16*b-4*c)
assert 3*S<pil<=pih<4*S
H=3*10**12
Llo,Lhi=logint(H)
# For t>=H: e(t) <= (0.1038+0.2573)log t + 9.3675 <= log t.
assert Llo>S
assert 6389*Llo>=93675*S
# log(2pi)>=log(2*pil/S), using exact rational logs.
log2pilo=logint(2*pil)[0]-logint(S)[1]
# sum_{gamma>H} 1/gamma^2 <= (log(H/(2pi))+1)/(2pi H) + (2log H+1/2)/H^2.
Sh=ceil((Lhi-log2pilo+S)*S,2*pil*H)+ceil(4*Lhi+S,2*H*H)
r2lo,r2hi=root(2)
C=2*S+ceil(3*S*S,r2lo) # upper for 2+3/sqrt2
CS=ceil(C*Sh,S)
quarterhi=root(r2hi,S)[1]
coef=ceil(h[1]*quarterhi,4*pil) # 2^(1/4) log(2)/(4pi)
base=Path(__file__).with_name('constante_original.json')
cert=json.loads(base.read_text())
m=int(cert['liminf_margin_under_RH']['scaled'][0])*S//10**cert['scale_digits']
# Monotonicity: f(y)=(log(sqrt2*y))^2/sqrt(y) decreasing for log(sqrt2*y)>4.
# q(y)=y+1/y+2 increasing on y>=1. Bound each of five intervals by opposite endpoints.
ys=[871,10**4,10**8,10**9,10**10,18_400_000_000]
assert ys[0]**2>=2*599**2
assert logint(ys[0])[0]+h[0]//2>4*S
# Johnston Proposition 3.1 applies over the entire support [y/sqrt2,sqrt2*y].
assert 2*ys[-1]**2<=(2169*10**22)**2
rows=[]
for a,b in zip(ys,ys[1:]):
    assert 1<a<b
    L=logint(a)[1]+ceil(h[1],2)
    loss_square=ceil(coef*L*L,S*root(a)[0])
    loss_zeros=CS*(b+2)+ceil(CS,b)
    margin=m-loss_square-loss_zeros
    assert margin>0,(a,b,margin)
    rows.append(dict(y_lo=a,y_hi=b,loss_square_hi_scaled=str(loss_square),loss_zeros_hi_scaled=str(loss_zeros),margin_lo_scaled=str(margin)))
# Check exact power ratio against the earlier reported (not interval-certified) range 1.86e19.
assert ys[-1]**2>18*(186*10**17)
result=dict(scale=str(S),H=H,pi_scaled=list(map(str,(pil,pih))),m_lo_scaled=str(m),S_H_hi_scaled=str(Sh),C_hi_scaled=str(C),C_times_S_H_hi_scaled=str(CS),coef_hi_scaled=str(coef),intervals=rows,minimum_margin_lo_scaled=str(min(int(r['margin_lo_scaled']) for r in rows)),X_start=ys[0]**2,X_final=ys[-1]**2,global_RH_assumed=False,large_sieve_used=False)
s=json.dumps(result,indent=2)+'\n'
Path(__file__).with_name('extension_certificada.json').write_text(s)
print(s,end='')

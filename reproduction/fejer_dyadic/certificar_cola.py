"""Certifies numerical constants in the RH-conditional Schoenfeld tail.
The analytic hypotheses are described in README. Does not prove RH.
"""
from fractions import Fraction as F
from certificar_banda import S,H,A,root,logint,ceil
from pathlib import Path
import json

def atan_bounds(n,N=30):
    p=sum((F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(N)),F(0))
    e=F(1,(2*N+1)*n**(2*N+1))
    return (p,p+e) if N%2==0 else (p-e,p)
a,b=atan_bounds(5);c,d=atan_bounds(239)
pi=16*a-4*d
pil=pi.numerator*S//pi.denominator
assert pil>314159265358979*S//10**14
# 2^(1/4) is at most sqrt(upper sqrt(2))
quarterhi=root(root(2)[1],S)[1]
# upper (2h/(8 pi))*2^(1/4)
cte=ceil(H[1]*quarterhi,4*pil)
base=Path(__file__).with_name('constante_original.json')
cert=json.loads(base.read_text())
M=int(cert['liminf_margin_under_RH']['scaled'][0])*S//10**cert['scale_digits']
y=871
# Condition y/sqrt2 >=599 checked by squaring
assert y*y>=2*599**2
Ll,Lh=logint(y);Ll+=H[0]//2;Lh+=ceil(H[1],2)
assert Ll>4*S # ensures decreasing log^2(sqrt2*y)/sqrt(y) for y>=871
loss=ceil(cte*Lh**2,S*root(y)[0]) # scaled
lossA=ceil(A[1],y)
margin=M-loss-lossA
assert margin>0
out=dict(scale=str(S),y0=y,X0=y*y,margin_lo_scaled=str(M),cte_hi_scaled=str(cte),log_hi_scaled=str(Lh),loss_hi_scaled=str(loss),A_over_y_hi_scaled=str(lossA),tail_lower_scaled=str(margin),positive_for_all_y_ge_871_under_RH=True)
print(json.dumps(out,indent=2));Path(__file__).with_name('certificado_cola.json').write_text(json.dumps(out,indent=2)+'\n')

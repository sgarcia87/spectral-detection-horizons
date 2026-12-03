"""Certificado incondicional de Q(log 2), no de RH. Python estándar.
Se reutiliza interval_base.py byte a byte del piloto de ventanas compensadas.
"""
from interval_base import I,Q,S,PI,LOGPI,LOG2,GAMMA
from math import isqrt
from pathlib import Path
import json

M=2048
h=LOG2
sqrt2=I(isqrt(2*S*S),isqrt(2*S*S)+1)
C=-(GAMMA+PI/2+3*h+LOGPI)/2
# 8(cosh(h/2)-1) = 6 sqrt(2)-8
A=6*sqrt2-8
K=sum(((1-I(Q(1,4**k))/sqrt2)/Q(4*k+1,2)**2 for k in range(M)),I(0))
# Tail: a(x)=2x+1/2; f(x)=1/a(x)^2 decreasing.
# Integral_M^inf f=1/(4M+1), upper by integral_(M-1)^inf f=1/(4M-3).
# For k>=M, (1-4^-k/sqrt2) >= (1-4^-M/sqrt2)>0.
lo_tail=((1-I(Q(1,4**M))/sqrt2)/(4*M+1)).lo
hi_tail=I(Q(1,4*M-3)).hi
K+=I(lo_tail,hi_tail)
# p=2 has weight zero at R=log 2, no other prime powers enter.
V=A+C*h+K
margin=h*h/2-2*V
assert V.lo>I(Q(6355,100000)).hi
assert V.hi<I(Q(6356,100000)).lo
assert margin.lo>I(Q(113,1000)).hi
out={'scale_digits':100,'M':M,'Q_log2':{'scaled':[str(V.lo),str(V.hi)],'decimal':[V.lower(),V.upper()]},'liminf_margin_under_RH':{'scaled':[str(margin.lo),str(margin.hi)],'decimal':[margin.lower(),margin.upper()]},'prime_square_limit':{'scaled':[str((h*h/2).lo),str((h*h/2).hi)],'decimal':[(h*h/2).lower(),(h*h/2).upper()]},'A_h':{'scaled':[str(A.lo),str(A.hi)],'decimal':[A.lower(),A.upper()]}}
Path(__file__).with_name('certificado.json').write_text(json.dumps(out,indent=2)+'\n')
print('Q(log 2) in',out['Q_log2']['decimal'])
print('h^2/2 - 2 Q(h) in',out['liminf_margin_under_RH']['decimal'])
print('Certificate passed (unconditional constants; conditional asymptotic margin).')

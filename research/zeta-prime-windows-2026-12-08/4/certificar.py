"""Intervalos de Q_n con aritmética de bolas de Arb; Python-FLINT 0.9."""
from flint import arb, arb_series, fmpz, ctx

D, K = 64, 192
ctx.prec, ctx.cap = 704, D + 2
z = arb_series([0,1])
s = (2+z)/(1-z)
acc = arb_series([0])
for k in range(1, K+1):
    m = int(fmpz(k).moebius_mu())
    if not m:
        continue
    f = (k*s).zeta()
    acc -= m*f.derivative()/f/k
# 1/s'(z)=(1-z)^2/3.
q = acc*(1-z)**2 / 3 * (1+z) * (1+2*z)
# For abs(z)=1/4, Re(s)>=7/5. For u>=2, sum log(j) j^-u
# <= 2*2^(-(u-2)), since sum_{j>=2} log(j)/j^2 <= 2.
# Sum over k>K geometrically; 1/(1-2^-7/5)<2 and
# abs((1+z)(1+2*z))<2. The remainder on the circle is <=
# 8*2^(-(7/5)*(K+1)+2); multiply by 4^n for coefficient n.
tail = 8*arb(2)**(2-arb(7)*(K+1)/5)
for n in range(D+1):
    r = tail.upper()*4**n
    value = q[n] + arb(0, r)
    assert value.is_finite()
    assert value.abs_upper() < 1
    assert value.rad() < arb('1e-30')
    print(n, value.str(42, radius=True))

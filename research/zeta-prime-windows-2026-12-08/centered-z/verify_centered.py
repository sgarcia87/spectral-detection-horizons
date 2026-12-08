"""Independent finite diagnostic for the centered Z quantity, not a proof of RH."""
import numpy as np

# j, R, N, finite Y, Q, reference Q_delta (rounded)
CASES = [
 (10,8,128,1,2,.735456139603),
 (11,8,256,1,4,.785383422902),
 (12,8,512,2,8,.330504037247),
 (13,8,1024,2,16,.170178660388),
 (14,16,1024,2,8,.139481258906),
 (15,16,2048,2,16,.093162901427),
 (16,16,4096,4,32,.108739749150),
 (17,16,8192,5,64,.114190671797),
 (18,32,8192,4,32,.049553737329),
 (19,32,16384,5,64,.045356420537),
 (20,32,32768,8,128,.042418540905),
 (21,32,65536,11,256,.043257518404),
 (22,64,65536,8,128,.019997494133),
]

def mobius(b):
    # Divisor inversion of sum_{d|n} mu(d) = 1_{n=1}.
    mu = np.zeros(b+1, dtype=np.int64)
    mu[1] = 1
    for d in range(1,b+1):
        if mu[d]:
            mu[2*d::d] -= mu[d]
    return mu

def diagnostic(R,N,Y,Q):
    b=6*N
    assert b<=393216
    mu=mobius(b)
    c=np.zeros(b+1,dtype=np.int64)
    for d in range(Y+1,b//(Y+1)+1):
        if mu[d]:
            c[d*(Y+1):d*(b//d+1):d] += mu[d]*mu[Y+1:b//d+1]
    c[:Q+1]=0
    z=np.zeros(b+1,dtype=np.int64)
    for q in np.flatnonzero(c):
        z[q::q]+=c[q]
    n=np.arange(N//2,b+1)
    u=np.log(n/N)
    a=z[n]/np.sqrt(n)*np.exp(-3j*np.pi*R*u)
    edges=np.r_[u-0.5/R,u+0.5/R]
    values=np.r_[a,-a]
    order=np.argsort(edges)
    sums=np.cumsum(values[order])
    assert abs(sums[-1])<1e-8
    return float(np.dot(np.diff(edges[order]),np.abs(sums[:-1])**2))

if __name__=='__main__':
    for j,R,N,Y,Q,expected in CASES:
        q=diagnostic(R,N,Y,Q)
        if abs(q-expected)>2e-10:
            raise AssertionError((j,q,expected))
        print(f'{j},{R},{q:.12g}')
    print('13/13 finite diagnostics agree; no interval or asymptotic certificate.')

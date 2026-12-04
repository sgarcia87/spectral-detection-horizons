"""Exact rational checks of the harmonic-moment rigidity improvement."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def moments(atoms):
    """Atoms are (weight, cos(theta)); Chebyshev gives cosine harmonics."""
    return [sum((w * t for w, t in zip((a[0] for a in atoms), terms)), F(0))
            for terms in zip(*[(F(1), z, 2*z*z-1, 4*z**3-3*z)
                               for _, z in atoms])]


def main():
    c = F(7, 11)
    u, v, E = (1+c)/2, c/2, c-F(1,2)
    assert (u,v,E)==(F(9,11),F(7,22),F(3,22))
    assert E/u==F(1,6)
    assert 4*E-2*E*E/u==F(1,2)
    assert 4*E-2*E*E/v<F(1,2)
    # Real cosine moments can be realized by symmetric atoms on the circle.
    U=moments([(u,F(5,6))]); V=moments([(v,F(-1))])
    diff=[a-b for a,b in zip(U,V)]
    assert diff==[F(1,2),F(1),F(0),F(1,6)]
    assert diff[3].denominator!=1
    grid=[F(i,8) for i in range(-8,9)]
    weights=[F(i,8) for i in range(9)]
    checks=0
    for a,b,w in product(grid,grid,weights):
        atoms=[(w,a),(1-w,b)]
        M,m1,m2,m3=moments(atoms)
        for sign in (-1,1):
            e=M-sign*m1
            x=M-m2
            # Both versions of the cosine-square identity and Jensen bound.
            q=sum(t*(1-sign*z)**2 for t,z in atoms)
            assert x==4*e-2*q
            assert q>=e*e/M
            assert 0<=x<=4*e-2*e*e/M
            checks+=3
    # Verify the scalar threshold on a rational mesh, including endpoints.
    grid_c=sorted({F(1,2)+F(i,1000) for i in range(501)}|{c})
    for t in grid_c:
        e=t-F(1,2); M=(1+t)/2
        r=4*e-2*e*e/M
        assert r==6*(t-F(1,2))/(1+t)
        assert (r>=F(1,2))==(t>=c)
        checks+=2
    # Negative control: the relaxed two-moment extremizer fails the third.
    assert all(t.denominator==1 for t in diff[1:3])
    assert diff[3]!=round(diff[3])
    result={'rational_grid_assertions':checks,
            'threshold':str(c), 'threshold_included':True,
            'relative_increase_over_half':str(c/F(1,2)-1),
            'relaxed_extremizer_U_mass':str(u),'relaxed_extremizer_V_mass':str(v),
            'relaxed_extremizer_moments_0_to_3':[str(x) for x in diff],
            'third_moment_integral':False,
            'scope':'Exact moment identities only. No analytic multiplier constructed, no RH claim.'}
    s=json.dumps(result,indent=2)+'\n'
    Path(__file__).with_name('results.json').write_text(s)
    print(s,end='')

if __name__=='__main__':
    main()

"""Exact witnesses for finite and adaptive spectral detection. Python 3.9+.
Without --generate use archived certificates in this directory (stdlib only).
With --generate propose fresh positive atomic measures using scipy/numpy;
all decisions below are rational checks, not LP tolerance tests.
"""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from math import comb
import json, sys
ROOT = Path(__file__).resolve().parent
G, B = 480, 10**9
WIN = (0,1,2,3,10,11,13)
PREFIX = tuple(range(13))
SIX = [(0,*s,13) for s in combinations(range(1,13),4)]
SEVEN = [(0,*s,13) for s in combinations(range(1,13),5)]
COEFF = [2521059,1125779,-1210211,-452232,1249625,1962520,-1478773]
PREFIX_ATOMS = [[54,18407298],[55,146184185],[157,996531111],[158,856150920],[241,115321745],[242,35116610],[299,56126147],[300,88171928],[361,40478733],[362,97500458],[434,87806063],[435,48723276]]

def key(s): return ','.join(map(str,s))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])

def moments(delta=Q(1,10),N=15):
    # Four independent partial fractions, not the compact quartet formula.
    y=[Q(k==0) for k in range(N)]
    for sign in (-1,1):
        for imag in (-1,1):
            c=Q(1,2)-sign*delta; den=c*c+1
            a=(c/den,Q(imag)/den); q=(1-a[0],-a[1]); v=(Q(1),Q(0))
            y[0]+=a[0]
            for k in range(1,N):
                w=mul(v,q); y[k]+=mul(a,(w[0]-v[0],w[1]-v[1]))[0]/2;v=w
    return y

def nodes():
    result=[]
    for j in range(G+1):
        a,b=G-j,j;t=Q(a*a-b*b,a*a+b*b)
        z=[Q(1),t]
        for k in range(2,15):z.append(2*t*z[-1]-z[-2])
        result.append(z)
    return result

def atom_moments(atoms,grid,S):
    assert atoms and all(type(i) is int and type(w) is int and 0<=i<=G and w>0 for i,w in atoms)
    return [sum(Q(w,B)*grid[i][k] for i,w in atoms) for k in S]

def error(s,atoms,grid,y):return max(abs(z-y[k]) for k,z in zip(s,atom_moments(atoms,grid,s)))

def positive_separator():
    # Chebyshev polynomial followed by exact Bernstein subdivision.
    polys=[[1],[0,1]]
    for k in range(2,14):
        a=[0]+[2*x for x in polys[-1]]
        for i,x in enumerate(polys[-2]):a[i]-=x
        polys.append(a)
    c=[0]*14
    for k,w in zip(WIN,COEFF):
        for i,x in enumerate(polys[k]):c[i]+=w*x
    n=13
    a=[sum(c[k]*comb(k,j)*2**j*(-1)**(k-j) for k in range(j,n+1)) for j in range(n+1)]
    b=[sum(Q(comb(i,j),comb(n,j))*a[j] for j in range(i+1)) for i in range(n+1)]
    def visit(b,depth=0):
        if min(b)>0:return 1
        assert depth<20
        l=[b[0]];r=[b[-1]]
        while len(b)>1:
            b=[(u+v)/2 for u,v in zip(b,b[1:])];l.append(b[0]);r.append(b[-1])
        return visit(l,depth+1)+visit(r[::-1],depth+1)
    return visit(b)

def generate(grid,y):
    import numpy as np
    from scipy.optimize import linprog
    M=np.array(grid,dtype=float).T; v=np.array(y,dtype=float)
    out={}
    for s in SIX+SEVEN:
        P=M[list(s)]; a=v[list(s)]; n=len(s)
        fit=linprog(np.r_[np.zeros(G+1),1],A_ub=np.c_[np.r_[P,-P],-np.ones(2*n)],b_ub=np.r_[a,-a],bounds=(0,None),method='highs')
        assert fit.success,s
        out[key(s)]=[[i,round(w*B)] for i,w in enumerate(fit.x[:-1]) if round(w*B)>0]
    return out

def verify(data):
    y=moments();grid=nodes();assert set(data)=={key(s) for s in SIX+SEVEN}
    L=-sum(y[k]*w for k,w in zip(WIN,COEFF))/sum(map(abs,COEFF)); leaves=positive_separator()
    A=error(PREFIX,PREFIX_ATOMS,grid,y)
    U6=max(error(s,data[key(s)],grid,y) for s in SIX)
    U7=max(error(s,data[key(s)],grid,y) for s in SEVEN if s!=WIN)
    U=error(WIN,data[key(WIN)],grid,y)
    assert U6<Q(1,10000) and max(A,U7)<Q(1,50)<L<=U
    # One common alternative transcript: midpoint on the prefix, exact at 13.
    z=atom_moments(PREFIX_ATOMS,grid,PREFIX)
    w=[(a+b)/2 for a,b in zip(y[:13],z)]+[y[13]]
    d=max(abs(a-b) for a,b in zip(w,y))
    assert d==A/2
    for s in SIX:
        zz=atom_moments(data[key(s)],grid,s)
        assert max(abs(w[k]-a) for k,a in zip(s,zz))<=d+U6<Q(1,100)
    # If a six-query path misses 13, prefix works; if it misses 0,
    # a nonnegative trigonometric density realizes its finite reports.
    # Any path containing both endpoints is covered by one of SIX.
    assert set(SIX)=={(0,*s,13) for s in combinations(range(1,13),4)}
    assert 4*Q(11,10)**14+28*Q(11,10)**13<128
    r=Q(1,10**6); h=128*r
    lower=A/2+U6+3*h/2
    upper=(L-h)/2
    assert lower<Q(75,10000) and Q(101,10000)<upper
    assert max(A,U7)+h<2*Q(75,10000)
    assert y[0]>0 and (y[14]-y[0])/2>Q(1,50)
    return dict(six=len(SIX),seven=len(SEVEN),bernstein_leaves=leaves,
      prefix_upper=float(A),six_upper=float(U6),rival_seven_upper=float(U7),winner_lower=float(L),winner_upper=float(U),
      adaptive_epsilon_floor_at_center=float(A/2+U6),
      adaptive_epsilon_floor_in_box=float(lower),epsilon_ceiling_in_box=float(upper),
      delta_box=[.099999,.100001],epsilon_box=[.0075,.0101],
      fixed_minimum=7,adaptive_minimum=7,unique_fixed_winner=list(WIN),
      pair_0_14_distance=float((y[14]-y[0])/2))

if __name__=='__main__':
    if '--generate' in sys.argv:
        data=generate(nodes(),moments())
    else:
        data=json.loads((ROOT/'certificates.json').read_text())
    print(json.dumps(verify(data),indent=2))

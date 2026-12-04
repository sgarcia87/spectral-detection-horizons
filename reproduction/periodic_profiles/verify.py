#!/usr/bin/env python3
"""Fixed-period profiles in the critical logarithmic Weil grid.
Exact checks of the local limiting Laplacian; floating-point finite-grid controls.
Requires numpy/scipy. Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, log, pi, prod
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import digamma
from numpy.polynomial.legendre import leggauss


def factors(q):
    z=q; out=[]; p=2
    while p*p<=z:
        if z%p==0:
            e=0
            while z%p==0: z//=p; e+=1
            out.append((p,e))
        p+=1
    if z>1:out.append((z,1))
    return out


def local_weights(p,e):
    return [F(p-1,p**(r+1)) for r in range(e)]+[F(1,p**e)]


def local_matrix(p,e):
    # The factor log(p) is omitted: all entries rational.
    w=local_weights(p,e); L=[[F(0) for _ in w] for _ in w]
    for r in range(e+1):
        for s in range(r+1,e+1):
            c=w[s]
            L[r][r]+=c/w[r]; L[s][s]+=c/w[s]
            L[r][s]-=c/w[r]; L[s][r]-=c/w[s]
    return w,L


def inner(x,y,w):return sum((a*b*c for a,b,c in zip(x,y,w)),F(0))


def exact_checks():
    cnt=0; profiles=0; masks=0; projection_checks=0
    for p in (2,3,5,7,11,13,17,19):
        for e in range(1,7):
            w,L=local_matrix(p,e)
            assert sum(w)==1; cnt+=1
            basis=[([F(1)]*(e+1),F(0))]
            for j in range(e):
                tail=sum(w[j+1:]); v=[F(0)]*j+[-tail/w[j]]+[F(1)]*(e-j)
                basis.append((v,F(j)+F(p,p-1)))
            for r in range(e+1):
                for s in range(r+1,e+1):
                    # Independent geometric jump weight, including the saturated tail.
                    c=w[r]*F(1,p**(s-r))
                    if s==e:c/=1-F(1,p)
                    assert c==w[s];cnt+=1
            for i,(v,lam) in enumerate(basis):
                assert inner(v,v,w)>0
                assert all(sum(L[r][s]*v[s] for s in range(e+1))==lam*v[r] for r in range(e+1));cnt+=e+1
                for u,_ in basis[:i]:assert inner(u,v,w)==0;cnt+=1
            if e<=4:
                for b in product((-1,0,1),repeat=e+1):
                    E=sum(w[s]*(b[s]-b[r])**2 for r in range(e+1) for s in range(r+1,e+1))
                    V=inner(b,b,w)-inner(b,[1]*(e+1),w)**2
                    assert E>=F(p,p-1)*V;profiles+=1
    # Independently sum every saturated jump over residues for small prime powers.
    for p,e in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(5,1),(5,2)]:
        q=p**e;w=local_weights(p,e)
        def val(n):
            r=0
            while r<e and n%p==0:n//=p;r+=1
            return r
        for b in product((0,1),repeat=e+1):
            direct=F(0)
            for j in range(1,e+1):
                weight=F(1,p**j)/(1-F(1,p)) if j==e else F(1,p**j)
                direct+=weight*sum((b[val(n*p**j)]-b[val(n)])**2 for n in range(q))/q
            reduced=sum(w[s]*(b[s]-b[r])**2 for r in range(e+1) for s in range(r+1,e+1))
            assert direct==reduced;masks+=1
    for q in range(2,11):
        U=[a for a in range(q) if gcd(a,q)==1]
        for b in product((0,1),repeat=q):
            av=[F(sum(b[a*n%q] for a in U),len(U)) for n in range(q)]
            norm=F(sum(x*x for x in b),q)
            proj=sum(x*x for x in av)/q
            cross=F(sum((b[a*n%q]-b[n])**2 for a in U for n in range(q)),2*q*len(U))
            assert cross==norm-proj;projection_checks+=1
    # Two equal-density masks: odd residues and residues 0,1 modulo 4.
    assert F(1,2)-F(3,8)==F(1,8)
    return dict(local_rational_identities=cnt, local_ternary_profiles=profiles,
                direct_prime_power_masks=masks, unit_projection_binary_checks=projection_checks)


def primes_and_powers(N):
    isp=np.ones(N+1,dtype=bool);isp[:2]=False
    for p in range(2,int(N**.5)+1):
        if isp[p]:isp[p*p::p]=False
    ret=[]
    for p in np.flatnonzero(isp):
        p=int(p);k=p
        while k<=N:ret.append((k,log(p)));k*=p
    return ret


def w(u): return np.exp(-u/2)/(-np.expm1(-2*u))


def compressed(N,kappa,q=60,nquad=24):
    # Compute the full Weil matrix on the period-q profile space by compression,
    # not from the limiting expressions. This evaluates the actual off-diagonal
    # kernel using Gauss-Legendre quadrature. All eigenvalues are float64.
    n=np.arange(1,N+1); a=kappa/N;h=1/np.sqrt(n.astype(float))
    assert a<np.log1p(1/N)
    res=n%q; B=np.zeros((N,q));B[np.arange(N),res]=h
    H=np.sum(B*B,axis=0);assert H.min()>0
    node,weight=leggauss(nquad);x=(node+1)/2;weight=weight/2
    z=np.exp(-a/2)
    d0=digamma(.25)-log(pi)+2*np.dot(weight,a*x*w(a*x))+np.log1p(z)-np.log(-np.expm1(-a/2))+2*np.arctan(z)
    O=np.zeros((q,q)); logs=np.log(n)
    for lo in range(0,N,128):
        hi=min(lo+128,N);d=np.abs(logs[lo:hi,None]-logs[None,:]);
        d[np.arange(hi-lo),np.arange(lo,hi)]=1
        K=np.zeros_like(d)
        for t,wt in zip(x,weight):K+=a*wt*(1-t)*(w(d+a*t)+w(d-a*t))
        K[np.arange(hi-lo),np.arange(lo,hi)]=0
        O+=B[lo:hi].T@K@B
    P=2*np.expm1(a/2)/np.sqrt(a)*np.sqrt(n)
    M=-2*np.expm1(-a/2)/np.sqrt(a)*h
    C=np.outer(B.T@P,B.T@M)+np.outer(B.T@M,B.T@P)
    A=np.zeros((q,q));T=np.zeros((q,q));rdiag=np.zeros(q)
    for k,L in primes_and_powers(N):
        i=np.arange(1,N//k+1);j=k*i
        edge=L/j
        a1=i%q;a2=j%q
        np.add.at(A,(a1,a2),edge);np.add.at(A,(a2,a1),edge)
        np.add.at(T,(a1,a1),edge);np.add.at(T,(a2,a2),edge)
        np.add.at(T,(a1,a2),-edge);np.add.at(T,(a2,a1),-edge)
        np.add.at(rdiag,a1,edge);np.add.at(rdiag,a2,edge)
    assert np.max(abs(np.diag(rdiag)-A-T))<1e-8
    Q=d0*np.diag(H)-O+C-A
    return H,(Q+Q.T)/2,T,O,C


def limit_mask(b,kappa):
    q=len(b);b=np.asarray(b,dtype=float);M2=float(np.mean(b*b));mu=float(np.mean(b));U=[i for i in range(q) if gcd(i,q)==1]
    r=np.arange(q);proj=np.mean([b[(u*r)%q] for u in U],axis=0)
    rel=float(np.mean((b-proj)**2)/M2)
    if rel>1e-12:return dict(kind='noninvariant',leading_ratio=rel)
    ep=0.
    for p,e in factors(q):
        # For other prime-power components multiplication by p is a unit;
        # invariance under units makes the mask stationary on them.
        for j in range(1,e+1):
            wt=log(p)/p**j/(1-1/p) if j==e else log(p)/p**j
            ep+=wt*np.mean((b[(pow(p,j,q)*r)%q]-b)**2)
    return dict(kind='invariant',transition_limit=float(ep/M2),continuous_limit=kappa*mu*mu/M2,
                rayleigh_limit=float(1-log(2*pi*kappa)+kappa*mu*mu/M2+ep/M2))


def numerical():
    rows=[]; spectra=[]; convergence=[]
    for N in [128,512,2048]:
        for kappa in [.7,.9]:
            q0=60;H,Q,T,O,C=compressed(N,kappa,q0)
            if N==128:
                H2,Q2,*_=compressed(N,kappa,q0,40)
                err=float(np.max(abs(Q-Q2)));assert err<1e-8
                convergence.append(dict(N=N,kappa=kappa,max_abs_diff_24_vs_40_gauss=err))
            r=np.arange(q0)
            patterns={'all':np.ones(q0),'odd':r%2!=0,'coprime_6':r%6==1,'odd_not3':np.gcd(r,6)==1,
                      'even':r%2==0,'one_mod4':r%4==1,'zero_or_one_mod4':r%4<=1,
                      'zero_mod4':r%4==0,'signed_parity':np.where(r%2==0,1.,-1.),
                      'mixed_amplitudes':np.where(r%2==0,-.2,1.)}
            # "coprime_6" as a single unit residue is intentionally not invariant.
            patterns['one_mod6']=patterns.pop('coprime_6')
            for name,b in patterns.items():
                b=np.asarray(b,dtype=float);L=float(np.dot(H,b*b));x=float(b@Q@b/L)
                target=limit_mask(b,kappa)
                rows.append(dict(N=N,kappa=kappa,profile=name,Q_over_norm=x,Q_over_norm_logN=x/log(N),
                                 T_over_norm=float(b@T@b/L),arch_cross_over_norm=float(b@O@b/L),pole_over_norm=float(b@C@b/L),**target))
            for q in (1,2,3,4,6,12,30,60):
                E=np.eye(q)[r%q];wq=E.T@H;S=E.T@Q@E/np.sqrt(np.outer(wq,wq))
                ev=eigvalsh(S);low=[1-log(2*pi*kappa)+kappa]
                local=[[0.]+[log(p)*(j+p/(p-1)) for j in range(e)] for p,e in factors(q)]
                low+=sorted(1-log(2*pi*kappa)+sum(t) for t in product(*local) if sum(t)>0)
                spectra.append(dict(N=N,kappa=kappa,q=q,min_eigen=float(ev[0]),limit_min=low[0],
                                    low_eigenvalues=ev[:len(low)].tolist(),limiting_low_eigenvalues=low,
                                    first_noninvariant_eigen=float(ev[len(low)]) if q>len(low) else None,
                                    first_noninvariant_over_log=float(ev[len(low)]/log(N)) if q>len(low) else None))
    # Limits for fixed prime-exclusion masks at kappa=.7.
    mask_limits=[]
    for ps in ((),(2,),(2,3)):
        rho=prod(1-1/p for p in ps);k=.7
        mask_limits.append(dict(primes=list(ps),density=rho,limit=1-log(2*pi*k)+k*rho+sum(log(p)/(p-1) for p in ps)))
    return dict(rows=rows,spectra=spectra,quadrature_crosscheck=convergence,prime_exclusion_limits=mask_limits)

if __name__=='__main__':
    data={'exact':exact_checks(),'numerical':numerical(),
          'scope':'Exact finite rational identities; full finite-grid spectra evaluated in float64, not interval certificates. Analytic fixed-period limit in README. No RH claim.'}
    s=json.dumps(data,sort_keys=True,indent=2)+'\n';Path(__file__).with_name('results.json').write_text(s);print(s,end='')

"""Cada mutacion es una afirmacion FALSA que la verificacion debe rechazar."""
import math, numpy as np, os, sys, importlib.util
from numpy.polynomial import legendre as L
HERE=os.path.dirname(os.path.abspath(__file__))
s=importlib.util.spec_from_file_location('vp',os.path.join(HERE,'verif_poda.py')); vp=importlib.util.module_from_spec(s); s.loader.exec_module(vp)
def rejects(f):
    try: f()
    except AssertionError: return True
    return False
def m1():   # signo del termino 1/(4 sin^2) invertido en Q
    n=10; c=np.zeros(n+1); c[n]=1; c1=L.legder(c); c2=L.legder(c1)
    t=np.linspace(.3,math.pi-.3,9); y=np.cos(t); s_=np.sin(t); P=L.legval(y,c); P1=L.legval(y,c1); P2=L.legval(y,c2)
    w=np.sqrt(s_)*P; a1=-s_/(2*np.sqrt(s_))-y*y/(4*s_**1.5); b1=-1.5*np.sqrt(s_)*y
    wpp=a1*P+(y/(2*np.sqrt(s_)))*(-s_*P1)+b1*P1+(-s_**1.5)*(-s_*P2)
    Q=(n+.5)**2-1/(4*s_*s_); assert np.max(np.abs(wpp+Q*w)/(1+np.abs(Q*w)))<1e-10
def m2():   # monotonia de E en (pi/2,pi): falsa
    n=20; th=np.linspace(math.pi/2,math.pi-1e-3,40001); c=np.zeros(n+1); c[n]=1; c1=L.legder(c)
    y=np.cos(th); s_=np.sin(th); P=L.legval(y,c); P1=L.legval(y,c1); w=np.sqrt(s_)*P; wp=(y/(2*np.sqrt(s_)))*P-s_**1.5*P1
    Q=(n+.5)**2+1/(4*s_*s_); E=w*w+wp*wp/Q; assert np.diff(E).min()>=-1e-10*E.max()
def m3():   # |P_2r(0)| <= 1/sqrt(r+2)  (falso en r=0)
    from fractions import Fraction as F
    a=F(1)
    for r in range(0,50):
        assert a*a*(r+2)<=1; a=a*F(2*r+1,2*r+2)
def m4():   # K_m <= C min(m^2, m^(1/2)/sqrt(1-y^2)): falso
    y=np.cos(np.linspace(1e-4,math.pi-1e-4,6001)); worst=0
    for m in (10,100,400):
        K=sum((2*n+1)/2*vp.legP(n,y)**2 for n in range(m+1)); worst=max(worst,float(np.max(K/np.minimum(m*m,m**.5/np.sqrt(1-y*y)))))
    assert worst<2.0
def m5():   # media por celda mala O(1/m^2) en lugar de O(1/m): falso
    r=[(m,vp.avg_lemma(m)[0]) for m in (20,40,80)]
    assert r[-1][0]**2*r[-1][1]<=1.2*r[0][0]**2*r[0][1]
n=0
for name,f in [('M1 signo de 1/(4 sin^2) en Q',m1),('M2 E monotona tambien en (pi/2,pi)',m2),('M3 cota central 1/sqrt(r+2)',m3),('M4 K_m con m^(1/2) en lugar de m',m4),('M5 media por celda mala O(1/m^2)',m5)]:
    r=rejects(f); print(name,'-> rechazada =',r); assert r,'MUTACION NO DETECTADA'; n+=1
print('MUTACIONES DETECTADAS:',n,'de 5')

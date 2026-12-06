"""Revision de Poda_demostracion_ampliada.md: el paquete NO trae codigo; esto comprueba por separado, de forma
analitica-exacta y numerica, los pasos nuevos (desigualdad de Bernstein para Legendre, cota del nucleo K_m y
lema de promedio sobre cortes). NO certifica la demostracion completa (transporte, modelo de cuantiles, zeta)."""
import math, sys
from fractions import Fraction as F
import numpy as np
from numpy.polynomial import legendre as L
from scipy.special import eval_legendre

def legP(n,y): return eval_legendre(n,y)

def check_ode(ns=(3,10,30)):
    """w=sqrt(sin t) P_n(cos t) cumple w''+Qw=0, Q=(n+1/2)^2+1/(4 sin^2 t)  (paso 1)."""
    out=[]
    for n in ns:
        c=np.zeros(n+1); c[n]=1
        c1=L.legder(c); c2=L.legder(c1)
        t=np.linspace(0.3,math.pi-0.3,9)
        y=np.cos(t); s=np.sin(t)
        P=L.legval(y,c); P1=L.legval(y,c1); P2=L.legval(y,c2)
        # derivadas exactas de w respecto de theta
        # w = s^(1/2) P(cos t); w' = (cos t/(2 s^(1/2))) P - s^(3/2) P'; w'' por derivacion analitica
        w=np.sqrt(s)*P
        wp=(y/(2*np.sqrt(s)))*P - s**1.5*P1
        # d/dt[(cos/(2 sqrt s))] = -(sin)/(2 sqrt s) - cos^2/(4 s^(3/2))
        a1=-s/(2*np.sqrt(s)) - y*y/(4*s**1.5)
        # d/dt[-s^(3/2)] = -(3/2) s^(1/2) cos
        b1=-1.5*np.sqrt(s)*y
        wpp=a1*P + (y/(2*np.sqrt(s)))*(-s*P1) + b1*P1 + (-s**1.5)*(-s*P2)
        Q=(n+.5)**2+1/(4*s*s)
        out.append(float(np.max(np.abs(wpp+Q*w)/(1+np.abs(Q*w)))))
    assert max(out)<1e-10,out
    return out

def check_energy(ns=(1,2,3,6,7,20,21,60,61,200,201)):
    """E=w^2+(w')^2/Q es no decreciente en (0,pi/2]; w^2<=E(pi/2)<=2/(n+1)  (paso 2-3)."""
    worst_mono=0; worstC=0
    th=np.linspace(1e-3,math.pi/2,40001)
    for n in ns:
        c=np.zeros(n+1); c[n]=1; c1=L.legder(c)
        y=np.cos(th); s=np.sin(th); P=L.legval(y,c); P1=L.legval(y,c1)
        w=np.sqrt(s)*P; wp=(y/(2*np.sqrt(s)))*P - s**1.5*P1
        Q=(n+.5)**2+1/(4*s*s); E=w*w+wp*wp/Q
        d=np.diff(E); worst_mono=min(worst_mono,float(d.min()/E.max()))
        assert d.min()>=-1e-10*E.max(), (n,d.min())
        assert np.all(w*w<=E[-1]*(1+1e-12))
        worstC=max(worstC,float(E[-1]*(n+1)))
    assert worstC<=2.0+1e-12,worstC
    return worst_mono,worstC

def check_central():
    """|P_{2r}(0)|=C(2r,r)/4^r <= 1/sqrt(r+1) (exacto, r<=300) y la algebra de la induccion (r<=20000);
       P'_{2r+1}(0)=(2r+1)P_{2r}(0)."""
    a=F(1)
    for r in range(0,301):
        assert a*a*(r+1)<=1
        a=a*F(2*r+1,2*r+2)
    for r in range(0,20001): assert 4*(r+1)**3-(2*r+1)**2*(r+2)==3*r+2>0
    for r in range(0,12):
        c=np.zeros(2*r+2); c[2*r+1]=1; d=L.legval(0.0,L.legder(c)); p=L.legval(0.0,np.r_[np.zeros(2*r),1.0])
        assert abs(d-(2*r+1)*p)<1e-12
    return True

def check_Kbound(ms=(10,50,100,200,400)):
    y=np.cos(np.linspace(1e-4,math.pi-1e-4,6001)); worst=0
    for m in ms:
        K=sum((2*n+1)/2*legP(n,y)**2 for n in range(m+1))
        worst=max(worst,float(np.max(K/np.minimum(m*m,m/np.sqrt(1-y*y)))))
    assert worst<2.0
    return worst

def avg_lemma(m,A=2.0,Lc=1.0,nq=4):
    """Para una celda mala justo por encima de todos los cortes: media sobre cortes T en [A m^2,2A m^2] de la integral de K_{2m} sobre su imagen en y."""
    cuts=np.arange(int(A*m*m),int(2*A*m*m)+1)*Lc
    p=2*A*m*m+1   # inicio de la celda mala: t en [p,p+L)
    ya=np.sqrt((cuts**2+.25)/((p+Lc)**2+.25)); yb=np.sqrt((cuts**2+.25)/(p**2+.25))
    gx,gw=np.polynomial.legendre.leggauss(nq)
    y=(ya+yb)[:,None]/2+(yb-ya)[:,None]/2*gx[None,:]; w=(yb-ya)[:,None]/2*gw[None,:]
    P0=np.ones_like(y); P1=y.copy(); K=0.5*P0**2+1.5*P1**2; Kb=0
    for n in range(1,2*m):
        P2=((2*n+1)*y*P1-n*P0)/(n+1); P0,P1=P1,P2
        K+= (2*(n+1)+1)/2*P1**2
    I=(K*w).sum(1)
    Bern=(np.minimum((2*m)**2,2*m/np.sqrt(1-y*y))*w).sum(1)         # cota con Bernstein
    old=(np.minimum((2*m)**2,2*m/(1-y*y))*w).sum(1)                  # cota de la version anterior
    return I.mean(),Bern.mean(),old.mean()

def main():
    print('ODE (paso 1): residuo relativo max =',check_ode())
    mono,C=check_energy(); print('E no decreciente en (0,pi/2]: peor caida relativa=%.2e ; max (n+1)E(pi/2)=%.4f (<=2)'%(mono,C))
    assert check_central(); print('coeficiente central <=1/sqrt(r+1) (exacto r<=300), algebra de induccion (r<=20000), P\'_{2r+1}(0) OK')
    print('K_m/min(m^2,m/sqrt(1-y^2)) max =',round(check_Kbound(),4))
    res=[]
    for m in (20,40,80,160):
        a,b,o=avg_lemma(m); res.append((m,a,b,o)); print('m=%3d  m*media_real=%.4f  m*media_cota_Bernstein=%.4f  m*media_cota_anterior=%.4f'%(m,m*a,m*b,m*o))
    for m,a,b,o in res: assert a<=b*(1+1e-9)
    assert max(m*a for m,a,b,o in res)<6 and res[-1][1]*res[-1][0]<=1.6*res[0][1]*res[0][0]
    assert res[-1][3]*res[-1][0]/(res[0][3]*res[0][0])>1.15 > 0   # la cota anterior crece (log m)
    print('lema de promedio: m*media estable (O(1/m)); la cota anterior crece como log m: mejora real'); print('OK')
if __name__=='__main__': main()

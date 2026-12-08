#!/usr/bin/env python3
"""Finite dyadic prime-window integral with outward-rounded integer intervals.
No floating point or external packages in the certificate calculation.
"""
from bisect import bisect_right
from pathlib import Path
import argparse, hashlib, json, math, os, sys
B=10**40
TERMS=44
VERSION='prime-window-integer-v1'

def ceildiv(n,d):return -((-n)//d)
def rat(n,d=1):
    if d<=0:raise ValueError('positive denominator')
    return (n*B//d,ceildiv(n*B,d))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def scale(a,k):return (a[0]*k,a[1]*k) if k>=0 else (a[1]*k,a[0]*k)
def mul(a,b):
    if a[0]>=0 and b[0]>=0:l,h=a[0]*b[0],a[1]*b[1]
    else:
        t=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]);l,h=min(t),max(t)
    return l//B,ceildiv(h,B)
def square(a):
    if a[0]>=0:return mul(a,a)
    if a[1]<=0:return mul(neg(a),neg(a))
    return 0,ceildiv(max(a[0]**2,a[1]**2),B)
def div(a,b):
    if b[0]<=0:raise ValueError('strictly positive divisor required')
    return mul(a,(B*B//b[1],ceildiv(B*B,b[0])))
def root(n,d=1):
    if n<0 or d<=0:raise ValueError('square root domain')
    x=math.isqrt(n*B*B//d)
    return x,x if x*x*d==n*B*B else x+1

def log_unit(n,d):
    """1<=n/d<=2. 2*atanh((n-d)/(n+d)), with positive geometric tail."""
    if not d<=n<=2*d or d<=0:raise ValueError('log_unit domain')
    t=rat(n-d,n+d);t2=mul(t,t);p=t;lo=hi=0
    for j in range(TERMS):
        den=2*j+1;lo+=2*p[0]//den;hi+=ceildiv(2*p[1],den);p=mul(p,t2)
        if p[1]<=2:break
    # p now encloses t^(2*j+3); since exact t<=1/3, tail <= (9/4)*p/(2*j+3).
    return lo,hi+ceildiv(9*p[1],4*(2*j+3))
LOG2=log_unit(2,1)
C=sub(root(2),rat(1))
def log_int(n):
    if n<1:raise ValueError('log domain')
    k=n.bit_length()-1
    return add(scale(LOG2,k),log_unit(n,1<<k))
def sieve(limit):
    s=bytearray(b'\x01')*(limit+1);s[:2]=b'\x00\x00'
    for p in range(2,math.isqrt(limit)+1):
        if s[p]:s[p*p::p]=b'\x00'*((limit-p*p)//p+1)
    return [p for p,v in enumerate(s) if v]

def segment(m,n,S,D2):
    """x in [m/2,n/2]; S=sum log p constant. D2=sum log(p)^2."""
    if not 0<m<n<=2*m:raise ValueError('segment domain')
    delta=rat(n-m,2);ell=log_unit(n,m);d=rat(2*(n-m),m*n)
    sa,sb=root(m,2),root(n,2)
    dr=div(delta,add(sa,sb));di=div(dr,mul(sa,sb))
    # integral of (S-x+c*sqrt(x))^2/x^2; compute separate terms exactly enclosed.
    prime_square=mul(square(S),d)
    background=add(sub(delta,scale(mul(C,dr),4)),mul(square(C),ell))
    cross=scale(sub(mul(S,ell),scale(mul(mul(S,C),di),2)),-2)
    J=add(add(prime_square,background),cross)
    if J[1]<0:raise ArithmeticError('negative enclosure for nonnegative integral')
    J=(max(0,J[0]),J[1]);diag=mul(D2,d)
    return J,diag,prime_square,background,cross

def calculate(j,primes):
    X=1<<j;i=bisect_right(primes,X);k=bisect_right(primes,2*X);l=bisect_right(primes,4*X)
    # Excluding boundary events at the endpoints does not change the integral.
    left=primes[i:k];right=primes[k:l];L=[log_int(p) for p in left];R=[log_int(p) for p in right]
    S=(0,0);D2=(0,0)
    for a in L:S=add(S,a);D2=add(D2,square(a))
    J=diag=A=bg=cross=(0,0);a=2*X;u=v=0;segments=0
    while a<4*X:
        b=min(2*left[u] if u<len(left) else 4*X,right[v] if v<len(right) else 4*X,4*X)
        if b>a:
            vals=segment(a,b,S,D2);J,diag,A,bg,cross=[add(x,y) for x,y in zip((J,diag,A,bg,cross),vals)];segments+=1;a=b
        # When x crosses p it leaves (x,2x]; when x crosses p/2 it enters.
        if u<len(left) and 2*left[u]==a:S=sub(S,L[u]);D2=sub(D2,square(L[u]));u+=1
        if v<len(right) and right[v]==a:S=add(S,R[v]);D2=add(D2,square(R[v]));v+=1
    assert u==len(left) and v==len(right)
    return {'version':VERSION,'j':j,'X':X,'prime_limit':4*X,'prime_counts':[len(left),len(right)],'segments':segments,'scale':str(B),'terms':TERMS,'J':list(map(str,J)),'diagonal':list(map(str,diag)),'prime_square':list(map(str,A)),'background_square':list(map(str,bg)),'cross_background':list(map(str,cross)),'net_nondiagonal_and_background':list(map(str,sub(J,diag)))}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--first',type=int,default=10);p.add_argument('--last',type=int,default=16);p.add_argument('--out',type=Path,required=True);p.add_argument('--verify',action='store_true');a=p.parse_args()
    if not 2<=a.first<=a.last<=22:p.error('2 <= first <= last <= 22')
    primes=sieve(1<<(a.last+2));a.out.mkdir(parents=True,exist_ok=True)
    for j in range(a.first,a.last+1):
        r=calculate(j,primes);f=a.out/f'scale-{j}.json';raw=json.dumps(r,indent=2,sort_keys=True)+'\n'
        if a.verify:
            if json.loads(f.read_text())!=r:raise ValueError(f'not reproduced: {j}')
        else:
            tmp=f.with_suffix('.tmp');tmp.write_text(raw);os.replace(tmp,f)
        print(json.dumps({'j':j,'segments':r['segments'],'J_scaled_interval':r['J'],'diagonal_scaled_interval':r['diagonal'],'status':'reproduced' if a.verify else 'computed'}),flush=True)
if __name__=='__main__':main()

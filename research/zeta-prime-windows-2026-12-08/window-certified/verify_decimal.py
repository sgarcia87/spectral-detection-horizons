"""Independent finite control: decimal interval primitive, trial-division primes.
Does not import windows_exact. The decimal transcendental bounds use correctly
rounded Decimal.ln/sqrt and the adjacent representable numbers.
"""
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN
from bisect import bisect_right
import argparse, json, math
from pathlib import Path
C0=Context(prec=80,rounding=ROUND_HALF_EVEN);LO=Context(prec=80,rounding=ROUND_FLOOR);HI=Context(prec=80,rounding=ROUND_CEILING)
def c(n):return D(n),D(n)
def add(a,b):return LO.add(a[0],b[0]),HI.add(a[1],b[1])
def sub(a,b):return LO.subtract(a[0],b[1]),HI.subtract(a[1],b[0])
def mul(a,b):return min(LO.multiply(x,y) for x in a for y in b),max(HI.multiply(x,y) for x in a for y in b)
def div(a,b):
    if b[0]<=0:raise ValueError('denominator')
    return mul(a,(LO.divide(D(1),b[1]),HI.divide(D(1),b[0])))
def transcend(x,name):
    r=getattr(C0,name)(x);return C0.next_minus(r),C0.next_plus(r)
def logarithm(n):return transcend(D(n),'ln')
def plus_all(xs):
    r=c(0)
    for x in xs:r=add(r,x)
    return r
C=sub(transcend(D(2),'sqrt'),c(1))
def trial_primes(n):
    p=[2]
    for x in range(3,n+1,2):
        if all(x%k for k in p if k<=math.isqrt(x)):
            p.append(x)
    return p
# Evaluate antiderivatives separately at endpoints, instead of the fixed-point
# evaluator's stable formulas for the differences of logs, roots and reciprocals.
def primitive(x,S):
    xx=(x,x);s=transcend(x,'sqrt');l=transcend(x,'ln')
    a=sub(c(0),div(mul(S,S),xx))
    bg=add(sub(xx,mul(mul(c(4),C),s)),mul(mul(C,C),l))
    cross=sub(mul(mul(c(-2),S),l),div(mul(mul(c(4),S),C),s))
    return a,bg,cross

def calc(j,primes,logs):
    X=2**j;m=bisect_right(primes,X);k=bisect_right(primes,2*X);l=bisect_right(primes,4*X)
    points=sorted(set([2*X,4*X]+[2*p for p in primes[m:k]]+primes[k:l]))
    pref=[c(0)];pref2=[c(0)]
    for p in primes:pref.append(add(pref[-1],logs[p]));pref2.append(add(pref2[-1],mul(logs[p],logs[p])))
    A=bg=cross=diag=c(0)
    for aa,bb in zip(points,points[1:]):
        a=C0.divide(D(aa),D(2));b=C0.divide(D(bb),D(2));mid=(aa+bb) # 4*x_mid=aa+bb
        i=bisect_right(primes,D(mid)/4);k=bisect_right(primes,D(mid)/2)
        S=sub(pref[k],pref[i]);D2=sub(pref2[k],pref2[i])
        f,g=primitive(a,S),primitive(b,S);x,y,z=(sub(gv,fv) for fv,gv in zip(f,g));A=add(A,x);bg=add(bg,y);cross=add(cross,z)
        diag=add(diag,mul(D2,sub(div(c(1),(a,a)),div(c(1),(b,b)))))
    J=add(add(A,bg),cross)
    return {'J':J,'diagonal':diag,'prime_square':A,'background_square':bg,'cross_background':cross,'net_nondiagonal_and_background':sub(J,diag)},len(points)-1

def main():
    p=argparse.ArgumentParser();p.add_argument('--first',type=int,default=10);p.add_argument('--last',type=int,default=13);p.add_argument('--records',type=Path,required=True);a=p.parse_args();assert 2<=a.first<=a.last<=15
    primes=trial_primes(2**(a.last+2));logs={n:logarithm(n) for n in primes};out=[]
    for j in range(a.first,a.last+1):
        rec=json.loads((a.records/f'scale-{j}.json').read_text());calcvals,segments=calc(j,primes,logs);assert rec['segments']==segments
        factor=D(rec['scale']);checks=0
        for k,(lo,hi) in calcvals.items():
            v=rec[k];# All producer endpoints have at most 50 significant digits in this range.
            l=C0.divide(D(v[0]),factor);h=C0.divide(D(v[1]),factor);assert l<=lo<=hi<=h,(j,k,l,lo,hi,h);checks+=1
        out.append({'j':j,'segments':segments,'independent_enclosures_contained':checks})
    print(json.dumps({'method':'80-digit directed Decimal operations; adjacent correctly rounded ln/sqrt; trial-division sieve; primitive differences','rows':out},indent=2))
if __name__=='__main__':main()

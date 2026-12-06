from fractions import Fraction as Q
from collections import Counter
import random
rng=random.Random(8265)
total=0
for case in range(100):
    n=21
    X=[Q(rng.randrange(1,151),rng.randrange(1,83)) for _ in range(n)]
    Y=[x*Q(1+rng.randrange(7),1+rng.randrange(500000)) if (j+case)%3!=0 else x*Q(1+rng.randrange(17),3) for j,x in enumerate(X)]
    xx=[Q(500)]; yy=[Q(500)]
    for x,y in zip(X,Y): xx.append(xx[-1]-x); yy.append(yy[-1]-y)
    for k in range(n+1):
        loads=Counter()
        for j in range(n):
            i=j if k in (j,j+1) else j-1 if k<j else j+1
            loads[i]+=2
            for t in (Q(0),Q(1,17),Q(4,7),Q(1)):
                u=xx[j]-t*X[j]; v=yy[j]-t*Y[j]
                a=abs(xx[k]-u);b=abs(yy[k]-v)
                if k in (j,j+1): assert a*Y[i]==b*X[i]
                else:
                    assert b>=Y[i]
                    if k<j: assert a<=sum(X[k:j+1])
                    else: assert a<=sum(X[j:k])
                    maximum=max(X[min(j,k):min(max(j,k)+1,n)])
                    assert a*X[i]*Y[i] <= b*maximum*(abs(j-k)+1)*X[i]
                total+=1
        assert max(loads.values())<=4
print(f'{total} cocientes verificados con fracciones exactas; máximo 4 cargas por arista.')

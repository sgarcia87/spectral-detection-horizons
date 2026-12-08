"""Exact rational primitive tests and a record mutation control."""
import random, json, tempfile, subprocess, sys
from fractions import Fraction as F
from pathlib import Path
import windows_exact as w
rng=random.Random(8227);n=0

def contains(I,x):return F(I[0],w.B)<=x<=F(I[1],w.B)
for i in range(1000):
 a=F(rng.randrange(-100000,100001),rng.randrange(1,100001));b=F(rng.randrange(1,100001),rng.randrange(1,100001));A=w.rat(a.numerator,a.denominator);B=w.rat(b.numerator,b.denominator)
 for I,x in [(A,a),(B,b),(w.add(A,B),a+b),(w.sub(A,B),a-b),(w.mul(A,B),a*b),(w.div(A,B),a/b),(w.square(A),a*a)]:assert contains(I,x);n+=1
 t=abs(a);r=w.root(t.numerator,t.denominator);assert F(r[0],w.B)**2<=t<=F(r[1],w.B)**2;n+=1
# S=0,c fixed: analytic J positive, compare general segment against high precision check elsewhere.
primes=w.sieve(2000);assert primes[:6]==[2,3,5,7,11,13] and len(primes)==303
with tempfile.TemporaryDirectory() as d:
 f=Path(d)/'scale-10.json';r=w.calculate(10,w.sieve(4096));r['J'][0]=str(int(r['J'][0])+1);f.write_text(json.dumps(r));p=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('windows_exact.py')),'--first','10','--last','10','--out',d,'--verify'],capture_output=True,timeout=30);assert p.returncode!=0
print(json.dumps({'exact_rational_enclosure_checks':n,'prime_sieve_control':1,'mutated_replay_record_rejected':1},indent=2))

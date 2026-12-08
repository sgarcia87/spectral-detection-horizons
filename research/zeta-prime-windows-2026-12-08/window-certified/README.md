# Prime-window energy: integer interval certificate and independent-density control

8 December 2026. Research direction: Sergi Garcia Mecinas; AI-assisted derivations and implementation. Follow-up to the separate 8 December Horizontes research checkpoint, not a proof of RH or bibliographic priority. The previous numerical replay used quadrature; this one uses rigorous integer interval enclosures of elementary integrals. No FLINT, NumPy or transcendental floating-point evaluation is used in the producer. The finite range is unchanged, and the actual arithmetic estimate at unlimited scales remains open.

## Exact finite calculation

Let θ(x)=Σ_{p≤x} log p, E(x)=θ(x)-x+√x, c=√2−1, S(x)=θ(2x)-θ(x), and F(x)=S(x)-x+c√x. Put J_X=∫_X^{2X} F(x)^2 dx/x². The endpoints at which S changes are p and p/2. For each segment [a,b] with S constant (individual endpoints have zero measure), its integral is exactly

```
(b-a) + (c²-2S) log(b/a) + S²(1/a-1/b)
  + 4Sc(1/√a-1/√b) - 4c(√b-√a).
```

The diagonal term is Σ_{x<p≤2x} log²(p) integrated against dx/x², constant on each segment before integration. The records also include the integrated square of S, the square of the background x-c√x, their negative cross term and the net of everything except the prime diagonal. The latter is not solely prime-pair correlation: it includes the deterministic background terms. This distinction matters because a subtraction of a large deterministic background alone is not evidence of special pair correlation.

### Proof of interval containment

`windows_exact.py` uses integer endpoints in units B^-1, B=10^40. A rational n/d is enclosed by floor(B n/d), ceil(B n/d). Sums and differences are exact on these endpoints; products take the extrema of all corner products divided by B with floor/ceil, and division by a positive interval uses reciprocal endpoints. For sqrt(n/d), floor(B sqrt(n/d))=isqrt(floor(n B²/d)); the upper endpoint is that integer or one more, determined by exact squaring. For 1≤r≤2, let t=(r−1)/(r+1)≤1/3. Then log r=2 Σ_{j≥0} t^(2j+1)/(2j+1), with nonnegative terms; after retaining j=0..m−1, the tail is at most (9/4)t^(2m+1)/(2m+1). The integer interval recurrence encloses every term and the remainder. For log p, separate the power of 2 and a ratio in [1,2). All square roots and logs are thus proved enclosed without relying on numerical rounding of transcendentals. The stable differences sqrt(b)-sqrt(a)=(b-a)/(sqrt(a)+sqrt(b)) and 1/sqrt(a)-1/sqrt(b)=(sqrt(b)-sqrt(a))/(sqrt(a)sqrt(b)) are evaluated by interval operations. Every segment is enclosed and interval addition encloses the finite sum. Intersecting its lower bound with zero is sound because the integrand is a square.

An exact Eratosthenes sieve enumerates primes through 2^24. At each event p/2 a prime enters the band and at p it leaves. This is equivalent to the two inequalities x<p≤2x. There are 1,641,566 integration segments summed over 13 octaves (j=10..22). The endpoints in the JSON are **integers**, not floating approximations; divide by the field `scale`. The widest J_X interval is 3.1938435354579695331e-21. The smallest and largest J_X are about 0.079887237955 and 0.208547056345. The mean per octave and the logarithm-normalized mean are separately enclosed; their midpoints are about 0.1363246526030463 and 0.1966749002613256. These are finite statements only.

An independent Decimal implementation enumerates primes by trial division and evaluates separate endpoint primitives at 80-digit precision. It takes adjacent representable numbers around the correctly rounded Decimal ln/sqrt, and directed rounding for basic operations. All six enclosed quantities for each of the first four scales are contained in the integer producer's bounds (24 comparisons). This is a separate small-range control, not a full independent replay of all 13 scales. The original numerical quadrature agrees to within 4e-15 on all 13. `test_exact.py` exercises 8,000 rational enclosure checks and rejects a mutated reproduction record. No formal proof assistant or external human audit is claimed.

## Arithmetic interpretation and a negative control

Let ν=Σ_p log(p) δ_p − (1−1/(2√t))dt on t>1. Then F(x)=ν((x,2x]). On an octave [X,2X], Fubini gives exactly

```
J_X = ∫∫ K_X(t,u) dν(t)dν(u),
K_X(t,u) = max(0, 1/L − 1/U),
L=max(X,t/2,u/2), U=min(2X,t,u),
```

where the kernel is zero if U≤L (and the integrals can be restricted to [X,4X]). It is positive semidefinite because it is the Gram kernel of the indicator functions of the bands in L²(dx/x²). The pair expression includes the atom-atom, atom-continuous and continuous-continuous terms. This is the precise second-order observation; the homometry analogy alone does not give a bound for it.

A useful obstruction to explaining the bounded energy from density alone is the following elementary random model. For integers n≥3 let B_n be independent Bernoulli variables with p_n=(1−1/(2√n))/log n (in [0,1]). Replace S(x) by S_B(x)=Σ_{x<n≤2x} B_n log n. The expectation of S_B differs from x−c√x by O(1), by sum-integral comparison of the increasing function 1−1/(2√t). Independence gives

```
Var S_B(x) = Σ_{x<n≤2x} [(1−1/(2√n)) log n − (1−1/(2√n))²]
           = x log x + O(x).
```

Hence E[J_X(B)]=log(2) log X+O(1). Even the almost-sure bounded-log-average condition fails in this specific model: centered independent summands have fourth moment sum O(x log³x), and the sum of pair variances is O(x² log²x); the O(1) bias changes neither bound. Thus E[F_B(x)^4]=O(x² log²x). Cauchy–Schwarz in the double integral gives E[J_X(B)^2]=O(log² X). Paley–Zygmund therefore yields constants c0,c1>0 with P(J_{2^j}(B)≥c0 j)≥c1 for all sufficiently large j. For even j the variables used in the integrals lie in disjoint open intervals (2^j,2^{j+2}); integer endpoints contribute zero to the integrals. The events are independent, and the strong law for independent bounded indicators (Σ Var(I_j)/j²<∞) gives a positive lower density of successful even indices almost surely. Their contributions sum to Ω(N²) over the first N octaves, so the log-normalized accumulated energy diverges at least linearly in N almost surely. This is a control for independent random weighted integers only: it is not a stochastic assertion about ζ or the primes. It shows why the correctly compensated mean density and independence cannot explain the observed cancellation. It does not identify a sufficient arithmetic correlation bound.

## Reproduction / restart

Python 3 standard library, assertions enabled. Use a copy; each octave is written atomically. The `--verify` mode recomputes every requested record and checks exact JSON equality. To resume an interrupted computation, start at the first missing scale; do not infer mathematical validity merely from the presence of a checkpoint.

```sh
sha256sum -c SHA256SUMS
python -B windows_exact.py --first 10 --last 22 --out results --verify
python -B verify_decimal.py --records results
python -B test_exact.py
python -B summarize.py --records results --previous ../windows_results.json
```

The companion `summary.json` refers to the previous numerical `windows_results.json` in the parent research checkpoint. The next research problem is an actual arithmetic estimate for the centered pair energy across unlimited scales, not more finite evidence or an extra RH equivalence. The new random control is an elementary argument, with novelty and human review not established. The original stable manuscript and Zenodo remain unchanged.

All 13 records were recomputed in a separate execution and matched exactly (`reproduce.log`, `reproduce.exit`); all earlier finite numerical comparisons and negative controls are preserved.

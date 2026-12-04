# Positive Beurling models with off-line zeros and exact-tail rigidity

Working research note, 4 December 2026. Research direction: Sergi Garcia Mecinas; AI-assisted mathematical derivations and independent checks. Condensed English presentation of the reviewed construction. No priority claim or human peer review.

## 1. A continuous positive model

Use logarithmic coordinate t=log x>=0 and additive convolution of measures. Put b=3/4, L=65, h=1/4, a=251/4, B=261/4 and

    c=pi/[2 sin(pi/4)(1-exp(-1/2))],
    f(t)=c exp(bt)(1_[L-h,L+h](t)-exp(-1/2)1_[L-2-h,L-2+h](t)),
    F(s)=integral f(t) exp(-st)dt, Z(s)=s/(s-1)(1+F(s)).

With H(s)=integral_(-h)^h exp((b-s)v)dv,

    F(s)=c H(s)exp(-(s-b)L)(1-exp(2(s-1))).

Consequently F(1)=0 and F(3/4±i pi)=-1. The real part of F'/F at the displayed zeros of 1+F is -L-2exp(-1/2)/(1-exp(-1/2))<0, so they are simple. Z has a single pole at 1 with residue 1, and Z-1/(s-1) is entire of order at most one. For real 0<s<1, F(s)>0.

To establish positivity, use q=3/16384. Both L^1 and L^infinity norms of exp(-t)f(t) are <=q: c<12, L-h>64, and the two intervals have total length one. In particular |F(s)|<=q<1 for Re s>=1. The inverse Laplace transform of -Z'/Z is

    v(t)=exp(t)-1+sum_(k>=0)(-1)^k (tf)*f^{*k}(t).

The sum is locally finite by support and Young's inequality bounds the weighted perturbation by Bq/(1-q)=783/65524<1/64. It vanishes for t<a. Since exp(t)-1>=exp(t)/2 there,

    (31/32)(exp(t)-1) <= v(t) <= (33/32)(exp(t)-1).

Thus Pi=v(t)dt/t is a positive locally finite prime-power measure and Z is its continuous Euler exponential in Re s>1 (integrate the log derivative, with normalization at infinity). The actual prime density, obtained by exact inversion of the powers, is

    p(t)=(1/t)sum_(j>=1) mu(j) v(t/j)/j.

Using exp(t/j)-1<=(exp(t)-1)/j and sum_(j>=2)j^-2<=3/4 gives

    t p(t)>=(25/128)(exp(t)-1)>0.

Absolute convergence on compact sets justifies divisor inversion and Pi=sum_(k>=1) (1/k)(t -> kt)_*(p(t)dt). The same convolution estimate with weight exp(-15t/16) is valid because q exp(B/16)<q 3^5<1. Hence v(t)=exp(t)-1+O(exp(15t/16)); integrating gives the generalized PNT.

## 2. Exact counting, Selberg and oscillation

The generalized integer measure N=exp_*(Pi) is positive, with convolution inverse exp_*(-Pi). Inverting Z(s)/s gives the cumulative count

    N([0,t])=exp(t)[1+integral_0^t exp(-u)f(u)du].

Its continuous density is at least (1-2q)exp(t). Since F(1)=0 and the perturbation is compactly supported, N([0,log X])=X exactly for X>=exp(B). This is an equality for a continuous count, not a discrete integer counting function. The derivation D given by multiplication by t obeys the convolution product rule; setting U=N^(-1) and P=v(t)dt gives U*D^2 N=DP+P*P>=0, the full Selberg identity.

For a nonnegative continuous W supported in [1/2,2] with M_W(s)=integral W(u)u^(s-1)du and M_W(3/4+i pi)!=0, let A=M_W(1) and E_B(X)=integral W(exp(t)/X)v(t)dt-AX. The Mellin transform on X>=1 equals M_W(s)(-Z'/Z)(s)-A/(s-1) plus an entire compact-scale correction. The pole at 1 cancels and there is no real positive pole. The off-line zero yields a genuine pole at 3/4+i pi. If either E_B or -E_B had an eventual upper bound C X^eta with 0<eta<3/4, subtract it from C X^eta and make a compact adjustment to obtain a nonnegative function. Landau's lemma forces a real singularity at its abscissa of convergence, at least 3/4 by the nonreal pole, a contradiction. Thus limsup E_B/X^eta=+infinity and liminf=-infinity in that range. The log-triangular window and the smooth dyadic window of [MOBIUS_CANCELLATION.md](MOBIUS_CANCELLATION.md) have the required nonvanishing multiplier. No exact endpoint oscillation exponent is asserted.

## 3. Discrete model with unique factorization

Let P_c(t)=integral_0^t p(u)du. It is strictly increasing from 0 to infinity and p=O(1) near zero. In each open unit-mass quantile interval of P_c choose t_j=r_j+epsilon_j sqrt(l_j) with rational r_j, rational epsilon_j>0 and distinct ordinary primes l_j. Density permits the choice, and linear independence of 1 and the square roots of distinct primes (by multiquadratic automorphisms) makes the t_j rationally independent. Therefore g_j=exp(t_j)>1 generate products with unique factorization even as real numbers. Their count P_d differs from P_c by Delta with |Delta|<=1 and Delta=O(t) near zero.

For Re w>0 put D0(w)=w integral_0^infinity Delta(t)exp(-wt)dt. Integration by parts in Re w>1 identifies the difference of prime Laplace transforms. The bound |Delta(t)|<=C t globally gives |D0(ks)|<=C|s|/(k(Re s)^2). Thus H_d(s)=sum_(k>=1)D0(ks)/k converges normally in Re s>0. The Euler products agree with

    Z_d(s)=Z(s)exp(H_d(s))

in Re s>1, yielding meromorphic continuation and the same divisor in Re s>0. Wiener-Ikehara gives N_d(x)~exp(H_d(1))x and psi_d(x)~x. Landau gives the same two-sided weighted oscillation for eta<3/4. This system retains positive primes, Selberg's identity and unique multiplicative factorization. It does not retain ordinary addition or the Riemann functional equation. No quantitative integer-count error or continuation in Re s<=0 is claimed.

## 4. Rigidity of an exact discrete tail

Conversely, if a discrete generalized prime system, counted with multiplicity by generator factorizations, satisfies N_B(x)=floor(x) for all sufficiently large real x, then its generators are exactly the ordinary primes, each once.

Indeed all sufficiently large integers occur exactly once and no other support points occur in that tail. Multiplying any generalized integer u by two consecutive sufficiently large ordinary integers n,n+1 gives integers un,u(n+1); subtract to obtain u integral. Every sufficiently large ordinary prime q must then be a unique generator. For any ordinary m, choose two such primes q,r distinct and not dividing m. The factorizations of mq and mr, extended by r and q respectively, give the unique factorization of mqr. Comparing multisets shows q is already present in the representation of mq, and removing it gives a representation of m. Two such representations would violate uniqueness for mq. Every ordinary integer therefore occurs once, forcing precisely the ordinary prime generators. The same conclusion holds for an o(1) count difference, by integrality. This is exact-tail rigidity, not a stability theorem for O(1) errors.

## 5. Scope and checks

F(sigma+i tau)=O(1/|tau|) uniformly in 1/2<=sigma<=1 by the explicit box transform. Together with |F|<1 to the right, this gives only finitely many zeros of the continuous model in Re s>=1/2, and the same for its discretization in that region. The count of these zeros and their maximal real part are not determined. Neither model includes the full Riemann functional equation. They demonstrate insufficiency of the specified hypotheses only.

[Verifier](../reproduction/beurling/verify.py) and [original JSON](../reproduction/beurling/results.json) check the rational positivity constants, 4,096 inversion coefficients, and numerical transforms and density samples. The infinite discretization is analytic, not simulated. The underlying proofs have independent AI-assisted review; the numerical samples are not interval certificates. Background: Diamond, Montgomery and Vorhauer, *Beurling primes with large oscillation*, Math. Ann. 334 (2006); Hilberdink, *Well-behaved Beurling primes and integers*, J. Number Theory 112 (2005); Broucke and Vindas, [A new generalized prime random approximation procedure and some of its applications](https://arxiv.org/abs/2102.08478). A full priority comparison is still required.

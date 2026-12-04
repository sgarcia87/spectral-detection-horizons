# Cancellation barriers and additive-phase energy of a compensated Möbius kernel

Working research note, 4 December 2026. Research direction: Sergi Garcia Mecinas; AI-assisted proofs, computations and independent checks. Condensed English presentation of the reviewed additive-phase theorem and its relation to the earlier barriers. No human peer review or priority claim.

## 1. Relation to the arithmetic window

Let W be a nonzero real continuous weight supported in [1/2,2], with second distributional derivative a finite measure. The smooth positive weight of [MOBIUS_CANCELLATION.md](MOBIUS_CANCELLATION.md) qualifies; the numerical control below uses a different, piecewise linear weight. Fix lambda>1, A=integral W, E(X)=sum_n Lambda(n)W(n/X)-AX, and

    V(u)=W(u)-lambda^(-1)W(u/lambda),
    J_lambda(X)=E(X)-lambda^(-1)E(lambda X)=sum_n Lambda(n)V(n/X).

Then integral V=0. Choose fixed c>=2lambda+1, D=floor(cX), a_d=mu(d)log(D/d), and L=lcm(1,...,D). Define

    U_X(t)=sum_(d<=D) a_d sum_(m in Z) V((dm-t)/X).              (1)

This has period L, not necessarily minimal. On 0<=t<=X, for X>2, the positive integers in support lie between 2 and D. Divisor inversion therefore gives U_X(t)=sum_n Lambda(n)V((n-t)/X), in particular U_X(0)=J_lambda(X). Outside this interval the periodic extension need not agree with an untranslated-cutoff prime sum. The distinction matters for the norm below.

## 2. Exact spectrum and full-period energy

Use hat V(xi)=integral V(u)exp(-2pi i xi u)du. The assumed regularity gives |hat V(xi)|<=K min(1,|xi|^-2). Poisson summation on each dZ yields an absolutely and uniformly convergent series, with zero constant mode. Grouping reduced rational frequencies r/q gives

    B_q=sum_(d<=D,q|d) a_d/d,
    U_X(t)=X sum_(q<=D) B_q sum_(r!=0,gcd(|r|,q)=1)
                       hat V(-rX/q)exp(2pi i rt/q).

Parseval over [0,L] yields

    P_X=(1/L)integral_0^L |U_X(t)|^2 dt
       =X^2 sum_(q<=D)|B_q|^2
                   sum_(r!=0,gcd(|r|,q)=1)|hat V(rX/q)|^2.     (2)

**Theorem.** P_X=Theta(X) and P_X/X tends to a strictly positive constant depending on W,lambda,c.

For the upper bound, |B_q|<< (1+log(D/q))^2/q, and the inner sum is <<(q/X)^4 by summability of |r|^-4. Thus P_X<<X^-2 sum_(q<=D) q^2(1+log(D/q))^4<<X. The contribution for q<=epsilon D is O(X epsilon^3(1+log(1/epsilon))^4). For q in (D/2,D), B_q=mu(q)log(D/q)/q. Since V is nonzero (otherwise dilation and compact support force W=0), its entire Fourier transform is not identically zero. There is a compact subinterval I of (c/2,c) where |hat V(1/t)| and log(c/t) are bounded below positively. Each squarefree q with q/X in I supplies a positive constant lower bound to the r=1 term of (2). There are Theta(X) such q, proving the lower bound.

For the limit, define d_sf(k)=zeta(2)^(-1) product_(p|k) p/(p+1), the density of squarefree integers coprime to k by elementary inclusion-exclusion. For t<=c/m let L_m(t)=log(c/(tm)). Expanding B_q^2, using mu(qm)=mu(q)mu(m) for squarefree q coprime to m (zero otherwise), and changing q/X to t gives

    C = sum_(r!=0) sum_(m,n>=1) mu(m)mu(n)/(mn) d_sf(|r|mn)
          * integral_0^(c/max(m,n))
                t^-2 |hat V(r/t)|^2 L_m(t)L_n(t) dt.           (3)

For fixed r,m,n the density gives weighted Riemann convergence, including the endpoints by decay of hat V. For uniform domination put k=max(m,n), l=min(m,n). On t<=c/k, t^-2|hat V(r/t)|^2<=K^2(c/k)^2/|r|^4. The product of logarithms is nonnegative and decreasing, so its discrete sum divided by X is bounded by the integral (c/k)(2+log(k/l)). Thus a summable majorant is a constant times (2+log(k/l))/(mn k^3 |r|^4). Use a slightly larger fixed c for rounding. This proves absolute convergence and P_X/X->C; positivity follows from the lower bound, not a termwise sign claim. No independence of Möbius signs was assumed.

## 3. Resolution barrier of the large sieve

For an integer H>=1 and any real a, dual additive large sieve gives

    integral_a^(a+H)|U_X(t)|^2 dt <= (H+D^2)P_X.                (4)

Write t=a+j+v, j=0,...,H-1, v in [0,1]. Group the frequencies by their class modulo 1; distinct reduced fractions with denominator <=D have circular separation >=D^-2. Apply the dual large sieve for each v, then integrate over v, using orthogonality of the integer shifts within each class. This yields (4), first for finite sums and then by uniform absolute convergence. It gives average O(X) for H>=D^2 but only O(X^2) for H of order X.

The loss of local resolution occurs among active frequencies: consecutive q,q+1 of order D give frequencies 1/q,1/(q+1) separated by 1/[q(q+1)]. Their normalized overlap for H=X has modulus

    |sin(pi X/[q(q+1)])/(pi X/[q(q+1)])|=1-O(X^-2).

In the interval XI from Section 2, a positive proportion of adjacent q,q+1 are both squarefree: the union bound for multiples of p^2 and their predecessors costs at most 2|XI| sum_p p^-2+O(sqrt(X)), and sum_p p^-2<=pi^2/8-3/4<1/2. Shrink I to stay in the active range for both denominators. Their r=1 coefficients are nonzero. Thus replacing the local Gram matrix by its diagonal term by term is unjustified. This is a barrier for the general large-sieve bound, not a proof that every short-interval method must lose this factor. Neither the global mean-square estimate nor a numerical local estimate implies a bound at t=0.

## 4. Numerical control and earlier barriers

Use W0(u)=max(0,min(2u-1,2-u)), lambda=2,c=5. For xi!=0,

    hat W0(xi)=(2exp(-pi i xi)-3exp(-2pi i xi)+exp(-4pi i xi))
                    /(-4pi^2 xi^2),
    hat V(xi)=hat W0(xi)-hat W0(2xi).

The [original verifier](../reproduction/additive_phases/verify.py) uses |r|<=128 in (2), with analytic omitted-mode bound 2(7.5/(4pi^2))^2 sum_q B_q^2 q^4/(3*128^3 X^2), evaluated in float64 rather than interval arithmetic. Two exact piecewise-linear integration procedures (subject to rounding) on periods 60 and 2520 agree within the tail and rounding tolerance. The verifier checks 256 exact residue covariances (gcd(d,e)^2-1)/(12de), 12 independent translated sums and a noncompensated negative control. The original [JSON](../reproduction/additive_phases/results.json) gives:

| X | full-period RMS/sqrt(X) | local [0,X] RMS/sqrt(X) | J_2(X)/sqrt(X) |
|---:|---:|---:|---:|
| 10 | .360808 | .071458 | .005661 |
| 100 | .366784 | .065256 | .096828 |
| 1000 | .365600 | .082349 | .047028 |
| 10000 | .365797 | .071432 | -.031223 |

The independent AI-assisted extension of the global energy calculation up to X=300000 corroborated the normalized global variance near .134 for W0. These are numerical observations for that control, not a proof of a local RMS asymptotic or a pointwise square-root bound.

For completeness, [MOBIUS_CANCELLATION.md](MOBIUS_CANCELLATION.md), Sections 2–5, retains the earlier results: the power-cut head and tail carry artificial Mellin poles at 1-a+a rho (0<a<1) which cancel only in the full expression; the dilation-compensated kernel keeps the genuine poles without these artificial ones; absolute mass and small-factor block estimates cannot yield the desired square-root error; and a positive trigonometric test gives limsup J_2(X)/sqrt(X)>=.0518, disproving the proposed eventual upper bound .15(1-2^(-1/2))sqrt(X). These results describe specific estimators, not all possible arithmetic arguments. They use the smooth dyadic window specified there; the W0 energy observations must not be used as smooth-window residual estimates.

## 5. Status

The analytic full-period theorem, the limiting constant, the large-sieve estimate and the negative controls received independent AI-assisted mathematical review. No local or pointwise theorem is established. The absolute Weil form for zeta remains uncontrolled. The earlier finite Fejér certificates have not been extended. See Montgomery and Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, https://doi.org/10.1112/S0025579300004708; and *Multiplicative Number Theory I: Classical Theory*, Cambridge, 2007. This is a mathematical working note, not a proof of RH or a complete bibliographic-priority search.

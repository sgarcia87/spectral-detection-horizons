# Scope of unilateral rigidity: degree-one classification and meromorphic controls

Working research note, 4 December 2026. Research direction: Sergi Garcia Mecinas; AI-assisted mathematical derivations and independent checks. Condensed presentation of the reviewed meromorphic-scope study. The cited classical classification is used as an external theorem. No human peer review or priority claim.

## 1. Setting

Use precisely the hypotheses of [UNILATERAL_RIGIDITY.md](UNILATERAL_RIGIDITY.md): P is nonzero meromorphic of finite order on C, real under conjugation, normalized to 1 along the positive real axis at infinity, without positive real poles, and -P'/P=sum b(n)n^(-s) absolutely convergent sufficiently far to the right, with real coefficients. It has reflection Q^(s/2)P(s)=epsilon Q^((1-s)/2)P(1-s), Q>0, epsilon=±1. Put Z=zeta P and assume Lambda_Z(n)=Lambda(n)+b(n)>=0 except at finitely many indices. Write D_1(X)=sum_(p<=X) max(0,-b(p)) and D(X)=sum_(n<=X) max(0,-b(n)).

The unilateral Landau lemma gives absolute convergence of sum |b(n)|n^(-s) for Re s>1 (since D=O(X)). Integrating the logarithmic derivatives gives normalized, absolutely convergent Dirichlet series

    P(s)=exp(sum_(n>=2) b(n)n^(-s)/log n),
    Z(s)=exp(sum_(n>=2) Lambda_Z(n)n^(-s)/log n).

Thus Z has no zeros in Re s>1, and its Dirichlet coefficients are real. No Euler product is required. If D_1=O(sqrt(X)), the prime-power budget gives D=O(sqrt(X)); the same lemma gives absolute convergence for Re s>1/2 and confines the relative divisor of P to Re s=1/2 by reflection.

A useful elementary lemma is that a finite divisor of P alone forces P=1 under the normalization, finite meromorphic order and Dirichlet-series hypotheses. Hadamard gives P=R exp(H) with R rational and H polynomial. Reality and the limit on the positive real axis force H constant and equal numerator and denominator degrees of R. Integration of the absolutely convergent logarithmic derivative gives P(sigma)=1+O(2^(-sigma)) as sigma tends to infinity. A nonconstant rational function tending to 1 cannot have this exponential decay.

Under the stated structural hypotheses Z also has a simple pole at 1. Its only possible positive real pole is 1, of order at most one. If that pole cancels, Landau applied to its eventually nonnegative logarithmic derivative excludes every divisor in Re s>0 (a real zero would give the wrong sign of residue). Reflection then makes the completed function entire and zero-free. Finite order would make it the exponential of a polynomial, contradicting log|Gamma(sigma/2) Z(sigma)(Q/pi)^(sigma/2)|=(sigma/2)log sigma+O(sigma) by Stirling.

## 2. Finite-pole subclass: consequence of existing classification

If Z has only finitely many poles, the structural assumptions of Section 1 already imply Z=zeta, with no bound on D_1.

Indeed, Z has an absolutely convergent real Dirichlet series in Re s>1, a simple pole at 1, a polynomial removing its finitely many poles, and the degree-one functional equation with Gamma(s/2). Polynomial growth in vertical strips follows from finite order, Stirling on the strip boundaries and Phragmen–Lindelof after removing poles. These are the P1–P3 hypotheses of the first part of Raghunathan's Theorem 5.1. Its conclusion is that the coefficients a_n become periodic after an imaginary shift: a_n n^(-iA) is periodic, for some real A. Since a_1=1 and a_n is real, a_(1+kq)=(1+kq)^(iA) for a period q implies A log(1+kq) lies in pi Z. Consecutive differences tend to zero; hence A=0.

The corollary of Saias–Weingartner for periodic Dirichlet coefficients, using absence of zeros in Re s>1, then gives Z=R_0 L(s,chi), where R_0 is a Dirichlet polynomial. At all but finitely many primes Lambda_Z(p)=chi(p)log p. Positivity on every reduced residue class forces chi principal, by the prime number theorem in arithmetic progressions. Absorb the finite Euler factors into R_0 to obtain Z=zeta R_1. The finite-polynomial rigidity result (D_1 bounded) of the companion note finishes the proof.

This is a deduction from existing classification results, not a new degree-one classification. It does not cover infinitely many nonreal poles of Z. The existence of a nontrivial admissible multiplier with finite critical budget is not established.

## 3. Filters for prime coefficients and finite L-function constructions

Let G=(Z/MZ)^*, and T be the closure of u -> (exp(-it_j u))_j for finitely many real t_j. For continuous F on G×T, weighted prime equidistribution gives

    (1/log X) sum_(p<=X,p coprime M) (log p)/p F(p mod M,z(log p))
      -> integral F dmu,

where mu is uniform on G times normalized Haar measure on T. For a character of combined frequency omega, partial summation using the PNT in a reduced residue class gives the main integral of u^(-1-i omega), divided by phi(M), and an o(log X) error. Dividing by log X gives the Haar character moment. Uniform approximation by characters proves the general statement.

Suppose b(p)/log p=sum_a p^(-a) F_a(p mod M,z(log p)), a finite sum of real exponents and continuous functions. If D_1=O(sqrt(X)), all the profiles with a<1/2 vanish identically. Otherwise take the smallest nonzero a, multiply by p^a, and apply weighted equidistribution to the absolute value. This gives a positive logarithmic mean, while absolute convergence for some 1/2<sigma<1-a bounds sum_p |b(p)|p^(a-1). Contradiction. Iterate over the finitely many exponents. If no nonzero exponent 1/2 remains, D_1=o(sqrt(X)) and unilateral rigidity applies.

For a finite product P=product_j L(s+a_j+it_j,chi_j)^(m_j), with primitive characters and integer exponents, combine identical factors. Orthogonality of the compact-group characters eliminates every a_j<1/2. For the remaining factors the Euler product and nonvanishing on Re s=1 exclude zeros in Re s>=1/2; only finitely many shifted poles at the critical boundary may remain. Reflection confines the whole relative divisor there, so it is finite. Section 1 then gives P=1 for any finite critical budget.

More generally, rational compositions of finitely many L(k_js+w_j,chi_j), k_j positive integers, and fixed p^(-s), normalized and regular at their limiting arguments at infinity, have prime coefficients only from linear terms of the expansion of the logarithm and k_j=1 (products of two nonconstant series have composite indices). Therefore, in the absence of a nonzero critical-shift profile, the same filter excludes them. This is a necessary-condition argument; allowing critical real shifts in a general rational composition is not resolved.

For a finite unitary-shift product Z of formal degree one, positivity supplies another filter. The prime profile is a real nonnegative character polynomial F on G×T, F(identity)=sum m_j=1. Its mean is the integer exponent of the unshifted principal factor, at most 1 by the real-pole restriction. The mean is positive, hence 1. Each integer Fourier coefficient has magnitude <=1; equality forces the associated character constant on the support of F, with coefficient +1 because the identity belongs to that support. Since the coefficients sum to 1, only the unshifted principal coefficient survives. This does not classify general degree-one functions.

## 4. Explicit controls

Each control below violates one of the structural assumptions, and is not an admissible counterexample.

- A: P=(1+3^(1-2s))/(1+3*3^(-s)+3^(1-2s)). Reflection holds with Q=1 because both polynomials have the same reciprocity factor. All relative zeros and poles are nonreal on the critical line; the two root angle sets are disjoint. The prime budget is bounded. If T_k(a) is defined by T_0=2, T_1=a, T_k=aT_(k-1)-3T_(k-2), then b(3^k)/log 3=(-1)^(k-1)(T_k(0)-T_k(3)). For k=4 modulo 12 this is -3*3^(k/2); hence the total coefficient Lambda_Z(3^k) is negative infinitely often. Eventual arithmetic positivity fails.
- B: P=1/zeta(s+1/2). The coefficients Lambda_Z(n)=(1-n^(-1/2))Lambda(n) are nonnegative, and D_1(X)/sqrt(X)->2 by partial summation of the PNT. No positive real pole of P exists. Its shifted trivial-zero poles have no reflected positive real counterparts, so reflection fails.
- C: P=zeta/L(s,chi_5), with chi_5 the primitive even quadratic character modulo 5. The reflection has Q=1/5; Lambda_Z(p^k)=(2-chi_5(p)^k)log p>=log p, D_1=0. But P has a real pole at 1. The corresponding Z=zeta^2/L(s,chi_5) has infinitely many poles: otherwise the same degree-one classification and periodic zero-free corollary would force a single character outside finitely many primes, incompatible with Lambda_Z(p)=3log p on the classes with chi_5(p)=-1. This last use of classification does not require the simple-pole restriction. No claim is made that every pole of a multiplier survives in Z.

## 5. Reproduction and references

The [verifier](../reproduction/meromorphic_scope/verify.py) checks 29,760 finite integer-character profiles (one admissible profile in each tested rank), the prime coefficient expansion of a rational composition, the local reciprocity and negative coefficients in A, and the weights in C. The finite prime budget samples for B are floating point. They are controls, not proofs of the asymptotic statements.

- R. Raghunathan, *Beyond the extended Selberg class: d_F<=1*, Theorem 5.1, [arXiv:2005.11381v2](https://arxiv.org/abs/2005.11381v2).
- E. Saias and A. Weingartner, *Zeros of Dirichlet series with periodic coefficients*, Acta Arith. 140 (2009), 335–344, [DOI](https://doi.org/10.4064/aa140-4-4).
- A. R. Booker, *L-functions as distributions*, Math. Ann. 363 (2015), 423–454, [DOI](https://doi.org/10.1007/s00208-015-1178-z). The L-data framework has additional normalized-coefficient bounds and a different notion of positivity. Membership of every multiplier considered here has not been proved.

The relative rigidity threshold remains a sufficient bound, not an optimal constant or a result about the absolute zero divisor of zeta. The construction question in the infinite-pole class remains open.

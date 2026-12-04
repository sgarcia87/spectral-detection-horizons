# Absolute Weil form: support compression and logarithmic energy

Working research note, 4 December 2026. Research direction: Sergi Garcia Mecinas. Mathematical derivations and independent checks assisted by AI. Condensed presentation of the reviewed support and energy results. No human peer review, priority claim, or RH proof.

## 1. Normalization

On I=[0,R] extend f by zero to the real line. Use F(t)=integral f(x)e^(itx)dx, g(u)=integral f(x+u)conj(f(x))dx, and L=||f||². The Riemann–Weil explicit formula gives the absolute form

    Q_zeta(f)=G(f)+<C_R f,f>-<A_R f,f>,
    G(f)=(1/(2pi)) integral |F(t)|² Omega(t)dt,
    Omega(t)=Re digamma(1/4+it/2)-log pi,
    A_R f(x)=sum_(2<=n<exp R) Lambda(n)/sqrt(n) [f(x+log n)+f(x-log n)],
    C_R(x,y)=exp((x-y)/2)+exp(-(x-y)/2).

The sum includes prime powers. The zero-side expression is sum_rho Phi(rho), with Phi(s)=integral g(u)exp((s-1/2)u)du. It is not replaced by a squared absolute value away from the critical line. Positivity of this form for all admissible tests is equivalent to RH. All estimates below are unconditional; they do not establish that positivity.

## 2. Exact asymptotic compressed norm

Put X=exp R, Psi(Y)=sum_(n<=Y)Lambda(n), H(Y)=sum_(n<=Y)Lambda(n)/n, u(x)=exp(-x/2), v(x)=exp(-(R-x)/2), w=u+v. The identities

    A_R u=u[H(exp(R-x))+Psi(exp x)],
    A_R v=v[H(exp x)+Psi(exp(R-x))]

give the Schur ratio

    A_R w/(sqrt(X) w)
       = [v Psi(exp x)/exp x + u Psi(exp(R-x))/exp(R-x)]/(u+v)
         + O((1+R)/sqrt(X)).

By the ordinary PNT this converges uniformly to 1: in the interior both PNT ratios tend to 1; near either endpoint the potentially inaccurate ratio has exponentially small weight. Positive-kernel Schur and the Rayleigh quotient of w therefore give

    ||A_R||~sqrt(X),       M_R=2 sum_(n<=X)Lambda(n)/sqrt(n)~4sqrt(X).

The scalar mass overestimates the compressed norm by an asymptotic factor four. For finite X, with y=exp x and k=sqrt X, the upper Schur bound is the essential supremum of

    [k(H(X/y)+Psi(y))+y(H(y)+Psi(X/y))]/(k+y).

Between consecutive points of {1,X} and {n,X/n: Lambda(n)>0}, this is fractional linear. Hence lateral endpoint limits suffice. An exact lower Rayleigh expression is

    ||w||²=2(1-1/X)+2R/k,
    <A_R w,w>=4 sum_(n<=X) Lambda(n)/n (1-n/X)
       +(2/k) sum_(n<=X)Lambda(n)(1+1/n)log(X/n).

Finite tests in the underlying audit compare these bounds with numerical spectral norms of the compressed operator. Neither an uncompressed Fourier symbol nor a discretization is identified with the exact operator norm.

## 3. Compensation and the topology of the observer

Define K_R=A_R-C_R and E=span{u,v}. The PNT gives ||A_R u/sqrt X-v||_2->0 and its reflected analogue. Since C_R/sqrt X=u tensor v+v tensor u and the Gram matrix of u,v tends to I, it follows that

    ||K_R restricted to E||/sqrt X ->0.

Self-adjointness, the norm bound in Section 2 and the block decomposition E plus E-perp give limsup ||K_R||/sqrt X<=1. At each fixed R, simultaneous approximation of the finitely many phases exp(it log n) produces an unbounded sequence t_j with all phases tending to 1. Modulation M_t f=exp(itx)f then gives M_tj^* A_R M_tj -> A_R in operator norm. The modulated vectors tend weakly to zero for each fixed f, so every compact correction disappears on them. Because the positive-kernel Rayleigh supremum of A_R equals its norm,

    ||A_R||_ess=||K_R||_ess=||A_R||,        ||K_R||~sqrt X.

Here the essential norm is distance from compact operators. In particular removing a fixed finite-dimensional space cannot eliminate that Rayleigh supremum. This statement concerns L², not the full unbounded Weil form.

There is nevertheless an unconditional positive complement. Choose T with Omega(T)>=b_R+1, where b_R bounds ||A_R||, and eta=1/[2(Omega(T)-Omega(0))]. The time-band limiting operator on I with frequency band [-T,T] is positive compact, trace RT/pi. Take the span V of its eigenvectors with eigenvalue >eta together with u,v. For f in V-perp the pole term vanishes, and the Fourier mass in the band is at most eta||f||². Monotonicity of Omega gives

    Q_zeta(f)>=(1/2)||f||²,
    dim V <= 2+floor(RT/(pi eta)).

This bounds the dimension of any nonpositive subspace, not the sign of the remaining Schur complement. A choice T=2pi exp(b_R+2) has log(dim V bound)<=(1+o(1))exp(R/2), still a double-exponential bound in R. No new universal support certificate follows.

## 4. Compensation relative to logarithmic energy

Set m(t)=1+Omega(t)-Omega(0) and D(f)=(1/(2pi))integral m(t)|F(t)|²dt. For a bounded self-adjoint operator B on I put

    b_R^E(B)=sup_(f!=0) |<Bf,f>|/D(f).

The digamma series gives the elementary lower bound

    m(t)>=1+(1/2)log(1+4t²).

Indeed its positive series is 1+sum_(j>=0) z²/[(j+a)((j+a)²+z²)] with z=|t|/2, a=1/4; compare the decreasing summand to the integral starting at a.

Use the real symbol of the compensated, truncated convolution:

    S_R(t)=2 Re[sum_(n<=X)Lambda(n)n^(-1/2+it)
              -integral_1^X (y^(-1/2+it)+y^(-3/2+it))dy].

Including the endpoint n=X leaves the compressed form unchanged. Put E(y)=Psi(y)-y and I_X=integral_1^X |E(y)|y^(-3/2)dy. Stieltjes integration by parts with E(1)=-1 gives

    |S_R(t)|<=a_X+b_X |t|,
    a_X=2|E(X)|/sqrt X+2+I_X+4(1-1/sqrt X),   b_X=2I_X.

The total mass also bounds |S_R(t)| by M_X=2 sum_(n<=X)Lambda(n)/sqrt n+4(sqrt X-1/sqrt X)~8sqrt X. Thus b_R^E(K_R)<=sup_t min(M_X,a_X+b_X|t|)/m(t).

The PNT gives a_X,b_X=o(sqrt X). Divide by sqrt X, split at a fixed frequency T, then send T to infinity, to obtain

    b_R^E(K_R)=o(sqrt X).

The classical Vinogradov–Korobov error with H(R)=R^(3/5)/(log R)^(1/5) gives |S_R(t)|<<sqrt X (1+|t|)exp(-c H(R)) for some c>0: split the integral I_X at sqrt X. Taking T=exp(c H(R)/2) yields

    b_R^E(K_R)=O(sqrt X/H(R)).

Without the compensation, b_R^E(A_R)=Theta(sqrt X). For the lower bound take the normalized sum of fixed-length endpoint intervals; its D-norm stays bounded, whereas its pole contribution divided by sqrt X tends to (4/a)(1-exp(-a/2))²>0 for interval length a. The compensated energy estimate then gives the same positive limit for the arithmetic contribution. The upper bound follows from Section 2.

For fixed R the energy domain embeds compactly in L²(I): its unit ball has uniformly vanishing Fourier tail, and the finite-band Fourier operator is Hilbert–Schmidt. If L_R>=I is the operator associated with D, then L_R^(-1/2)K_R L_R^(-1/2) is compact. Full positivity requires the top spectral value of

    L_R^(-1/2)[K_R+(1-Omega(0))I]L_R^(-1/2)

to be at most 1. The bound just proved can still grow with R. Smooth compactly supported interior tests are a core, by affine contraction of support followed by mollification in the log-weighted Fourier norm. The compactness and algebraic criterion do not prove the required bound.

## 5. A specific high-frequency control

At R=log 4 use f=w/||w||. Its zero extension has total variation <4, hence |F(xi)|<=4/|xi|. For |t|>700000 the Fourier mass of f outside [-|t|/2,|t|/2] is at most 32/(pi |t|)<.001. After modulation the remaining mass has m>=14. Consequently D(M_t f)>13.986 and G(M_t f)>7.086, using Omega(0)>-5.9. Here ||A_R||<2.3 from the two nontrivial prime shifts and ||C_R||<3 from its rank-two matrix. It follows that

    Q_zeta(M_t f)>893/500=1.786.

This includes the recurrence frequency 2pi*79335/log 2. The result is a rigorous bound on one family of modulated profiles, not a bound for all functions supported on [0,log 4]. High-frequency recurrence of the arithmetic term alone does not establish a negative Weil direction.

## 6. Scope and background

The underlying support and energy arguments have independent AI-assisted review. Numerical quadrature and spectral tests remain non-interval diagnostics; the inequalities above are analytic. The norm results concern the particular support compression and energy, not an extension of a published all-profile certificate for a compact support length. Background includes the Weil criterion, the classical PNT and Vinogradov–Korobov error, the standard Schur test and time-band concentration, and Connes–Consani's [Weil positivity and Trace formula, the archimedean place](https://arxiv.org/abs/2006.13771). Comparison with the semilocal and compact-support literature, including [arXiv:2608.24827](https://arxiv.org/abs/2608.24827), remains necessary; no claim to reproduce or surpass its certificates is made.

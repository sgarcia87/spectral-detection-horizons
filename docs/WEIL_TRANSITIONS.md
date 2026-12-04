# Weil form on logarithmic grids: transitions and periodic profiles

Working research note, 4 December 2026. Research direction: Sergi Garcia Mecinas. AI-assisted proofs and independent checks. Condensed presentation of reviewed transition, divisibility-graph and fixed-period results. These are restricted-profile theorems, not a proof of RH. Bibliographic priority and human review remain open.

## 1. Transition identity and two-note criterion

Use the absolute form of [WEIL_SUPPORT_ENERGY.md](WEIL_SUPPORT_ENERGY.md). Put w(u)=exp(-u/2)/(1-exp(-2u)), c(u)=2cosh(u/2) for u>0, Omega0=Omega(0). The integral representation of digamma and Plancherel give

    T_f(u)=||f(.+u)-f||²=2(L-Re g(u)),
    G(f)=Omega0 L+integral_0^infinity w(u)T_f(u)du,
    Q_zeta(f)=G(f)+2 integral_0^infinity c(u)Re g(u)du
                -2 sum_(n>=2)Lambda(n)/sqrt(n) Re g(log n).

For h_a=1_[0,a], tau_a(v)=(a-|v|)_+, and two disjoint copies f_d=h_a+h_a(.-d), d>a, their interaction is

    Q_zeta(f_d)=2Q_zeta(h_a)+H_a(d),
    H_a(d)=2 integral_(d-a)^(d+a) [c(u)-w(u)]tau_a(u-d)du
                  -2 sum_n Lambda(n)/sqrt(n) tau_a(log n-d).

For 0<a<log 2 and X=exp d, define W_a(v)=v^(-1/2)tau_a(log v), M_a(z)=2(cosh(az)-1)/z² with removable value a², and E_a(X)=sum Lambda(n)W_a(n/X)-M_a(1/2)X. The exact cancellation of the exp(-u/2) part gives

    H_a(log X)=-2E_a(X)/sqrt X
       -2 integral_(d-a)^(d+a) exp(-5u/2)/(1-exp(-2u)) tau_a(u-d)du.

The last term is O_a(X^(-5/2)). The Mellin transform of E_a on [1,infinity) is M_a(s-1/2)(-zeta'/zeta)(s)-M_a(1/2)/(s-1), with the pole at 1 canceled; M_a has no zeros in Re z>0. If RH fails a nonreal pole remains to the right of 1/2, and there is no real pole there. Applying Landau to an eventually nonnegative C sqrt X minus E_a (or plus E_a) contradicts the corresponding one-sided bound. Thus an eventual finite lower bound of Q_zeta(f_d) as d tends to infinity is equivalent to RH. Under RH nonnegativity follows from the Weil criterion and density in its form domain. Under failure of RH both signs occur with unbounded magnitude. This is the familiar triangular Mellin/Landau mechanism, not a new proof of RH.

## 2. Timing and the limits of second-order observations

Take three copies of h_a with a=1/16, starting at (0, (log 3)/2, log 3) or (0, log 2, log 3). The only prime overlaps are the log 3 pair in both and the log 2 pair in the second. The kernel c-w is strictly concave over the range of the two variable triangular interactions: for 0<u<=.8, c''<11/16 while w''>= (25/4)exp(-2)>25/36. Jensen's inequality plus the extra prime overlap gives

    [Q(second)-Q(first)]/(3a) < -2 log 2/(3sqrt 2).

Both profiles have Q/(3a)>1107/6800>4/25. For the latter lower bound, use Omega0>-5.38 and the positive series
G(h_a)/a=Omega0+sum_(j>=0)2(1-exp(-a(2j+1/2)))/(a(2j+1/2)^2)>31/25.
The underlying rational certificate uses the first 100 terms, the degree-four exponential polynomial lower bound, and downward rounding. Every pair lies above u=1/3, hence w<=5/2; the archimedean loss is at most 5/16. The pole term is nonnegative for these profiles and the prime loss is bounded by (2/3)(.7/1.4+1.1/1.7). These give the stated rational lower bound. Numerical normalized balances 1.1910771 and .8591487 are diagnostics, not the lower bound itself.

For the known homometric Bloom pair (0,1,4,10,12,17) and (0,1,8,11,13,17), every pair distance has the same multiplicity. Replace each point by the same sufficiently short rectangular pulse. Then the autocorrelations are identical, so every term of Q is identical; triple correlations distinguish the sets (the first has offsets (1,4) and the second does not). Weil is quadratic. Adding third-order descriptions does not automatically supply a new Weil inequality.

## 3. Divisibility graph on separated logarithmic pulses

Let N>=2, 0<a<log(1+1/N), e_n=a^(-1/2)1_[log n,log n+a], n=1,...,N. These are orthonormal. For f=sum v_n e_n put b_n=sqrt n v_n, h_n=1/sqrt n. The arithmetic matrix has exactly the entries

    A_(n,kn)=A_(kn,n)=Lambda(k)/sqrt k,  kn<=N, k>=2,

and zero elsewhere. Indeed any overlap requires |log(m/(kn))|<a, which for distinct positive integers with m<=N is impossible. The graph ground-state identity is

    r_n=(Ah)_n/h_n=log n+sum_(k<=N/n)Lambda(k)/k,
    sum_n r_n |v_n|²-v*Av
        =T_N(b)=sum_(kn<=N,k>=2) Lambda(k)/(kn)|b_kn-b_n|².

The identity follows by expanding the squares and sum_(k|n)Lambda(k)=log n. The graph is connected, so equality T_N=0 holds precisely on constant b. For an indicator this is a weighted cut, not a count of the number of zero entries. Weighted Schur gives ||A||<=log N+4 using the elementary bound sum_(k<=x)Lambda(k)/k<=log x+4 (factorial identity and Chebyshev bound). The Rayleigh quotient of h is

    h*Ah/||h||²=2sum_(n<=N)(log n)/n / H_N=log N-gamma+O(1/log N).

Therefore ||A||=log N+O(1) on this separated grid. It does not replace the norm on the entire continuous interval.

The archimedean matrix is d_a I-O and the pole matrix is C, where

    d_a=Omega0+(2/a)integral_0^a u w(u)du+2integral_a^infinity w(u)du,
    O_nm=(1/a)integral_-a^a (a-|t|)w(|log(m/n)|+t)dt (n!=m), O_nn=0,
    C=u_+u_-^T+u_-u_+^T,
    (u_+)_n=2(exp(a/2)-1)sqrt(n)/sqrt a,
    (u_-)_n=2(1-exp(-a/2))/(sqrt a sqrt n).

For a<=1/(2N), w(u)<=1+1/(2u), the separation of the logarithmic positions and Schur give ||O||<=3aN(1+log N). The two pole vectors give ||C||<=4aN(1+log N). For a<=1, w(u)>=1/(2u)-1/4 on (0,1], Omega0>-6, hence d_a>=log(1/a)-13/2. Thus for arbitrary complex amplitudes

    Q_zeta(f)>=T_N(b)+[log(1/a)-log N-21/2-7aN(1+log N)]||f||².

In particular 0<a<=1/[2^18 N(1+log N)] ensures Q_zeta(f)>=T_N(b)+[1+log(1+log N)]||f||². This covers all amplitudes at each N under the stated shrinking-width condition.

## 4. Macroscopic variance and coherent profile

Write R=log N, a=kappa/N with 0<kappa<1 fixed, for sufficiently large N. If b_n=g(log n/R) with bounded Riemann-integrable g on [0,1], the normalized harmonic and Mangoldt-weighted logarithmic measures both tend weakly to uniform measure. The product measures and the triangular region u+t<=1 give

    T_N(b)/R² -> integral_(0<=u<=v<=1)|g(v)-g(u)|² du dv
               =integral |g|²-|integral g|²,
    ||f||²/R -> integral |g|².

This uses Mertens' estimate sum_(k<=x)Lambda(k)/k=log x+O(1). Since d_a=log(1/a)+1-gamma-log(2pi)+o(1), the off-diagonal archimedean and pole terms are O(R) for fixed bounded g, and the leading arithmetic form is R²|integral g|², it follows for nonzero g in L² that

    Q_zeta(f)/(R||f||²) -> 1-|integral g|²/integral |g|².

For constant b=1 a separate order-one calculation is required. The pole Rayleigh quotient is 16N(cosh(a/2)-1)/a->2kappa. For m<n, d=log(n/m), one has O_nm=a/(2d)+O_kappa(a+a²/d²). After summation with 1/sqrt(mn), the error is O(1), and the main sum can replace 1/[sqrt(mn)log(n/m)] by 1/(n-m) with total O(N) error before multiplication by a. Hence h*Oh/H_N->kappa. The diagonal expansion follows by integrating w: integral_a^infinity w=atanh(exp(-a/2))+atan(exp(-a/2)). Together with the exact arithmetic Rayleigh quotient, these give

    Q_zeta(f_h)/||f_h||² -> ell_kappa=1-log(2pi kappa)+kappa>0.

This is a profile limit, not the minimum of the full N-dimensional matrix. It is not uniform over arbitrary varying macroscopic profiles.

## 5. All profiles of fixed period

Let q be fixed and b_n=b(n mod q), b possibly complex. Write M2=E_q|b|², mu=E_q b, L_N=sum_(n<=N)|b_n|²/n, U=(Z/qZ)^*, and Pi b(n)=|U|^(-1)sum_(u in U)b(un). This is the orthogonal projection onto functions of gcd(n,q), using uniform measure on residues.

Uniformly for fixed q and M2=1,

    L_N/R -> M2,
    sum_n (d_a-r_n)|v_n|²/R -> c_kappa M2, c_kappa=1-log(2pi kappa),
    v*(C-O)v/R -> kappa |mu|².

For the diagonal use sum_(k<=x)Lambda(k)/k=log x-gamma+o(1), obtained by partial summation of the classical PNT error and the Laurent expansion of -zeta'/zeta at 1. The upper tail n>N/X_0 has bounded harmonic mass for fixed X_0, so it does not affect the limit. The pole formula is 16(cosh(a/2)-1)/a times Re[(sum b_n)conj(sum b_n/n)], giving 2kappa |mu|² after division by R. The O estimate of Section 4 reduces to a sum of the periodic additive autocorrelation B(r)=E_q[b(n+r)conj b(n)] weighted by (N-r)/r. Its period-average is |mu|²; hence the O limit is kappa |mu|². All errors are uniform in finite dimension with q fixed.

Split T_N into jumps k coprime to q and powers of primes dividing q. The latter satisfy

    T_N^P/R -> E(b)=sum_(p|q) log p sum_(j>=1)p^(-j) E_q |b(p^j n)-b(n)|².

This follows from harmonic averaging and domination by the summable geometric weights. The former satisfy

    T_N^U/R² -> M2-||Pi b||²_q.

For each reduced residue u the inner harmonic sum of squared differences equals E_q|b(un)-b(n)|² log(N/k)+O_q(||b||_infinity²). The PNT in fixed arithmetic progressions gives sum_(k<=N,k=u mod q)Lambda(k)/k log(N/k)~R²/(2phi(q)). Averaging yields the projection identity. The unit-jump form vanishes exactly on invariant profiles for large N and has no coupling to that subspace.

If b is not invariant, Q/(R L_N)->1-||Pi b||²_q/M2>0. For invariant b,

    Q/L_N -> c_kappa+[kappa|mu|²+E(b)]/M2.

To evaluate E, write q=product p^e. The truncated valuations r=min(v_p(n),e) are independent under uniform residue measure, with weights w_r=(1-1/p)p^(-r) for r<e, w_e=p^(-e). The p-part of E divided by log p is exactly

    sum_(0<=r<s<=e) w_s |x(s)-x(r)|².

The weight for r<s<e is w_r p^(-(s-r))=w_s; for the terminal state s=e sum the entire geometric tail. The local operator acts by sum_(i<r)(x_r-x_i)+sum_(s>r)(w_s/w_r)(x_r-x_s). The constant and the e orthogonal contrasts which vanish below j, equal -sum_(s>j)w_s/w_j at j, and equal 1 above j, give the complete spectrum

    0, log p*(j+p/(p-1)), j=0,...,e-1.

Direct substitution proves the eigenvalue identities. Tensorization over p gives the sums of these spectra and a sharp local/global lower bound

    E(b)>=lambda_q(M2-|mu|²),
    lambda_q=min_(p|q) p log p/(p-1)>=2 log 2,

with the global constant attained for q=2. Consequently the limiting invariant profile Rayleigh quotient is >=ell_kappa+(lambda_q-kappa)(1-|mu|²/M2). Only a constant reaches ell_kappa.

For any q fixed, even when b varies with N, the minimum of Q/L_N over all q-periodic profiles tends to ell_kappa. Normalize M2=1. The unit-jump penalty is at least R(1-o(1))||(I-Pi)b||² after division by R; all remaining terms converge uniformly in this finite-dimensional sphere. Any minimizing sequence must approach the invariant subspace (the constant profile gives a bounded upper comparison). Compactness, the invariant inequality and nonnegativity of the unit-jump penalty give the lower limit. The first tau(q) generalized eigenvalues converge to the spectrum of c_kappa I+kappa Pi_const+L_E on the invariant subspace, while the other q-tau(q) eigenvalues divided by R tend to 1. This follows by the same compactness argument and min-max; it gives no estimate uniform in q.

For a mask excluding multiples of a fixed finite set S of primes let rho=product_(p in S)(1-1/p). Then M2=mu=rho, E=rho sum_(p in S)log p/(p-1) and the exact limit is

    1-log(2pi kappa)+kappa rho+sum_(p in S)log p/(p-1).

At kappa=.7 the limits for S empty, {2}, {2,3} are .218797877529, .561945058089, .994584535757. Two masks of density 1/2, the odd residues and {0,1} modulo 4, behave differently: the latter has ||Pi b||²=3/8 and hence Q/L_N~(1/4)log N. The inequality does not imply monotonicity of Q when any arbitrary set of pulses is removed at finite N.

## 6. Numerical controls, scope and antecedents

[Periodic-profile verifier](../reproduction/periodic_profiles/verify.py) checks 7,080 rational identities and masks, then computes 48 spectra and 60 Rayleigh quotients with the finite full form, not its limit. At N=2048, q=60 and kappa=.7, the minimum is .21888233, versus the predicted limit .21879788. These are floating-point diagnostics. The exact formulas use the PNT, the PNT in fixed progressions, CRT, ground-state transform and standard min-max. The original homometric example is due to Bloom; the triangular-window equivalence uses established Mellin/Landau methods (cf. Suzuki's work on screw functions and Weil positivity). A complete priority comparison is still required.

The grid remains separated and sparse on every fixed logarithmic interval as N grows; normalized functions supported there converge weakly to zero locally by the vanishing support measure. The results do not prove positivity on the whole a=kappa/N grid, on fixed-width pulses at arbitrary distances, or for all test functions. No growing-period theorem or dense-grid extension is included in this reviewed snapshot. No new all-support RH certificate is claimed.

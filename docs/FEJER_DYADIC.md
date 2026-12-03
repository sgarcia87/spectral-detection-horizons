# Local dyadic prime criterion and explicit finite certificates

**Repository supplement v0.1.7 · 3 December 2026.** Working research directed by Sergi Garcia Mecinas, with GPT-assisted derivations and independent Claude-assisted audits. The local criterion and the first finite certificate have been AI-audited. The symmetric-tail extension and the subsequent general sampling theorem have passed independent AI-assisted audit. No human peer review, Lean certification, priority claim, or independent proof of RH. The original paper v0.1 is unchanged.

## 1. Definitions and claim ledger

Let h = log 2, R = log X, y = sqrt(X), T(v) = (h-|v|)_+, and A = 6 sqrt(2)-8. Define

    P(R) = sum_p log(p)/sqrt(p) T(log(p)-R),
    B(R) = A exp(R/2) - P(R).

Only ordinary primes in X/2 < p < 2X occur; boundary weights vanish.

| Statement | Status |
|---|---|
| RH iff B(R)>=0 eventually | Independently AI-audited |
| RH iff B(R)>=0 for every real X>=2 | Independently AI-audited; uses finite integer certificate and conditional Schoenfeld tail |
| Eventual positivity on X=n^4 suffices | Independently AI-audited; interpolation, not a finite-grid assertion |
| S2(R) tends to h^2/2 | Unconditional, by the prime number theorem |
| liminf B >= m=h^2/2-2Q(h)>0.11311527 | Conditional on RH; equality under RH plus linear independence of distinct positive ordinates |
| B>0 on [2,758641] with unique minimum at X=3 | Integer interval certificate independently AI-audited |
| B>0 up to about 1.86e19 | Claude's explicit-formula extension with floating-point prime-counting blocks; not an interval certificate |
| B>0 on [2,338560000000000000000] | Proof with integer-bounded constants and published partial RH verification; independently AI-audited |
| Signed-ramp transfer identity and its obstruction | Independently AI-audited; generalization clarified below |
| Unconditional positivity for unbounded scales | Not established by this research |

The function Q(R)=R D_R(0) is Suzuki's screw function Ψ. Neither it nor the classical Landau argument is original here. The exact local presentation, discretization, and finite certificates require a full priority assessment, especially in light of related moving-interval criteria.

## 2. Analytic reductions

Write a_k=2k+1/2, C=-(EulerGamma+pi/2+3 log 2+log pi)/2, and

    K(R)=sum_(k>=0) (1-exp(-a_k R))/a_k^2,
    S(R)=sum_(n>=2) Lambda(n)/sqrt(n) (R-log n)_+,
    Q(R)=8(cosh(R/2)-1)+C R+K(R)-S(R).

This is exactly the compensated Fejér observer at t=0 multiplied by R. For Re z>1/2 its Laplace transform is xi'/xi(1/2+z)/z^2; integration term by term is absolutely justified there by the convergent prime and archimedean terms. There are no poles on the positive real axis, since xi has no real zeros there. An off-critical zero to the right of the line gives a nonzero residue. Landau's classical nonnegative-transform lemma therefore excludes such poles if Q is eventually nonnegative (or bounded below by -C_eta exp(eta R) eventually for every eta>0). The lemma follows by expanding the Laplace transform at a real point immediately to the right of a hypothetical finite abscissa of convergence: all terms evaluated a little to the left are nonnegative, so Tonelli would give convergence beyond the abscissa if the transform were analytic there. Modifying the function on a compact set adds an entire transform. Adding C_eta exp(eta R) handles the relaxed lower bound. Positivity on an arbitrary unbounded sequence at t=0 alone does not suffice.

For the centered second difference Delta_h^2, the identity Delta_h^2 (R-u)_+ = T(R-u) gives

    L(R)=sum_n Lambda(n)/sqrt(n) T(log n-R)
        =A(exp(R/2)+exp(-R/2))+Delta_h^2 K(R)-Delta_h^2 Q(R).
    L=P+S2+S_ge3.

Here S2 is the prime-square contribution and S_ge3 the higher prime powers. In particular

    B=Delta_h^2 Q+S2+S_ge3-A/y-Delta_h^2 K.

The prime number theorem implies d theta(yt)/y converges weakly to dt on compact subsets of (0,infinity). The weight t^(-1) T(2 log t) is continuous and compactly supported, and its integral is h^2/2. Hence S2 tends to h^2/2, unconditionally. The higher prime-power contribution is nonnegative and O_h(R^2 exp(-R/6)) by a trivial integer count. The archimedean difference tends to zero; K is concave. Under RH, with multiplicities and both signs of ordinates,

    Q(R)=sum_gamma (1-cos(R gamma))/gamma^2,
    |Delta_h^2 Q(R)| <= 2Q(h).

Consequently B(R)=h^2/2+Delta_h^2 Q(R)+o(1) unconditionally, with the positive lower bound on its liminf conditional on RH. Under RH+LI, Kronecker approximation makes cos(R gamma) arbitrarily close to -1 simultaneously on any finite set of distinct positive ordinates at arbitrarily large R. Absolute summability controls the remainder, so the liminf then equals m. The constant itself is unconditional: 0.06355555<Q(h)<0.06355562 and 0.11311527<m<0.11311540. At R=h the prime sum is zero; the integer interval computation uses Machin's formula, atanh series, Euler–Maclaurin for Euler's constant, and 2048 terms of K with integral tail bounds.

### Converse using primes alone

The Laplace transform of T is M(z)=2(cosh(h z)-1)/z^2, with removable value M(0)=h^2, and A=M(1/2). Its nonzero zeros are purely imaginary. The support of every translated prime window lies in R>=0 since p>=2. For Re z>1/2,

    Laplace B(z)=A/(z-1/2)-M(z) sum_p log(p) p^(-1/2-z).

At s=1/2+z, the prime sum is -zeta'/zeta(s)-H(s), where H(s)=sum_p sum_(k>=2) log(p) p^(-ks) is holomorphic for Re s>1/2 by locally uniform absolute convergence. The pole at z=1/2 cancels exactly. Every zero with Re s>1/2 yields a nonzero residue at z=s-1/2, and there are no positive-real poles. If B(R)>=-C_eta exp(eta R) eventually for every eta>0, Landau excludes every such pole. The functional equation then gives RH. Thus RH, eventual B>=0, eventual lower boundedness, and eventual subexponential lower bounds of this form are equivalent. If an off-line zero has positive displacement delta, then for every 0<eta<delta the liminf of exp(-eta R)B is -infinity and its limsup is +infinity, by applying the same argument to B and -B.

### Sampling at fourth powers

On [u,v]=[4 log n,4 log(n+1)], put ell=v-u<=4/n and let L_f denote the affine interpolant. T is the sum of three hinges with coefficients 1,-2,1. Convexity of each hinge bounds the excess of P above its chord by (ell/2) sum_(u<log p<v) log(p)/sqrt(p); only the central negative hinge matters. For f=A exp(R/2), its chord error is at most A exp(v/2) ell^2/32. If B is nonnegative at the two sample endpoints, then

    B(R)>= -A exp(v/2) ell^2/32
           -(ell/2) sum_(u<log p<v) log(p)/sqrt(p).

The first error is O(1), the second O(log n) by the trivial number of integers in (n^4,(n+1)^4). This gives B>=-O(R), hence RH by Landau. The same argument works for integer powers 1<=k<=4; its error is O(n^(k/2-2) log n). No special geometry or arithmetic significance is attributed to the exponent 4.

## 3. Audited finite certificate and global equivalence

The breakpoints of P are X=p/2,p,2p; q=2X is an exact integer. The slope in R changes by +w,-2w,+w, with w=log(p)/sqrt(p). On each piece B is a convex exponential minus an affine function. Check monotonicity at its endpoints using outward-rounded intervals; otherwise use the lower bound

    B(R)>=min(B(u),B(v))-f(v)(v-u)^2/32.

The exact sieve to 1517282 returns 115400 primes. The 208513 pieces on [2,758641] are 97980 increasing, 110393 decreasing and 140 bounded by curvature. All are positive. The two pieces adjacent to X=3 are monotone toward that point; all others have lower bound at least 0.16408775224904358. The unique minimum on this finite interval is at X=3, with certified deficit

    [0.128650190661799198316774, 0.128650190661799198317801].

The code uses scaled integers (10^24), 32 terms of the atanh series with its geometric tail, and integer square roots. The original JSON is the authority for exact endpoints. This is not a global minimum for all X.

Under RH, Schoenfeld's bound |theta(u)-u|<sqrt(u) log^2(u)/(8 pi) for u>=599 gives, by Stieltjes integration by parts against g(u)=T(2 log(u/y))/u,

    B(R)>=m - c log^2(sqrt(2)y)/sqrt(y) - A/y,
    c=2^(1/4)h/(4pi).

Indeed g vanishes at the ends, rises to h/y and then falls to zero, so its total variation is 2h/y and its integral is h^2/2. The support lower endpoint y/sqrt(2) is at least 599 when y>=871. The error terms decrease for y>=871 (log(sqrt(2)y)>4). The certificate bounds the right side at y=871 below by 0.00000379040291698, strictly positive. Use the exact interval for c, not the rounded 0.0656 in the first audit. Combining this tail with the finite check proves RH iff B(log X)>=0 for every X>=2.

## 4. Symmetric extension — independently AI-audited

The following proof and its constants were prepared after the second audit and subsequently reviewed in the third audit. They use no global RH assumption, no new large sieve and no computed zero ordinates. Published partial verification and explicit bounds are essential.

Hadamard factorization of the even order-one function xi(1/2+z), grouping opposite zeros a=rho-1/2 and -a, gives its logarithmic derivative as the sum of 2z/(z^2-a^2) over pairs. The canonical products converge by sum |a|^-2<infinity; parity removes the linear exponential factor, and there is no zero at a=0. Laplace inversion (absolute convergence in Re z>1/2) yields Q(R)=sum_rho (cosh(aR)-1)/a^2. Therefore

    I=2Q(h)=sum_rho M(a),
    Z(R)=Delta_h^2 Q(R)=sum_rho exp(aR) M(a),
    B(R)=Z(R)+S2(R)+S_ge3(R)+sum_(k>=1) X^(-2k-1/2) M(2k+1/2).

All spectral series are absolutely convergent at each fixed R. The last identity follows by differencing K: its k=0 term cancels A/y exactly. This reconciles the auditor's direct explicit formula and the previous formula. The final two terms are nonnegative.

Put H=3e12 and S_H=sum_(gamma>H) 1/gamma^2 over positive ordinates with multiplicities. By Platt–Trudgian, all nontrivial zeros with 0<gamma<=H are on the line. Their M(i gamma)=2(1-cos(h gamma))/gamma^2 is nonnegative, and their contribution to Z is at least minus their contribution to I. For the other zeros, |M(a)|<=C/gamma^2, C=2+3/sqrt(2). Symmetry beta -> 1-beta at each positive ordinate gives an average bound on X^(beta-1/2) of (y+1/y)/2; conjugation includes negative ordinates. Thus

    |Z_high|<=C(y+1/y)S_H,   |I_high|<=2CS_H,
    Z>=-I-CS_H(y+1/y+2).

Hasanalizade–Shen–Wong give N(t)=t log(t/(2pi e))/(2pi)+E(t), with |E(t)|<=0.1038 log t+0.2573 log log t+9.3675 for t>=e. For t>=H this is at most log t. Keeping the lower endpoint in Stieltjes integration by parts,

    S_H= -N(H)/H^2+2 integral_H^infinity N(t)t^(-3) dt
        <= (log(H/(2pi))+1)/(2pi H)+(2 log H+1/2)/H^2.

Here N(H) includes zeros at H, and S_H excludes them. The program encloses CS_H above by 6.098332676550e-12. Johnston (Proposition 3.1, from Büthe and partial RH verification) gives the same theta bound as Schoenfeld without global RH for 599<=u<=2.169e25. If using the half-jump convention, the non-strict bound at jumps follows by taking one-sided limits within this range. The support in our application is strictly inside the range.

Combining these facts and the square-weight integration above gives

    B(log X)>=m-c log^2(sqrt(2)y)/sqrt(y)-CS_H(y+1/y+2).

For y>=871 the square loss is decreasing and the zero loss increasing. Each interval [a,b] is bounded by the square loss at a and the zero loss at b. The integer certificate checks every range and all five lower bounds:

| a | b | Lower bound, rounded down |
|---:|---:|---:|
| 871 | 10000 | 0.00056088 |
| 10000 | 100000000 | 0.05259418 |
| 100000000 | 1000000000 | 0.10470660 |
| 1000000000 | 10000000000 | 0.05121108 |
| 10000000000 | 18400000000 | 0.00054762 |

Together with the audited finite certificate, this gives the certified range [2,338560000000000000000]. The integer lower bound for the extended part is 547626081800727120321 / 10^24, not the exact minimum. The endpoint is a safe chosen bound, not an optimal threshold. The high-zero term grows with X, so increasing the finite range does not resolve the all-scale criterion. The method is standard in spirit; no novelty claim.

## 5. Divisibility, signed ramps and negative controls

Set W(t)=t^(-1/2)T(log t), F(t)=tW(t), V(Y)=sum_n a_n(Y/n-1)_+. In distributions the second derivative of F is the finite signed measure

    mu=sqrt(2) delta_(1/2)-2 delta_1+1/sqrt(2) delta_2
       -(1/4)t^(-3/2)T(log t)dt.

This follows from the three jumps in F' and the ordinary derivative F'' on each smooth interval. Integrating twice from the right of the compact support gives W(x)=integral(t/x-1)_+ dmu(t). Consequently

    sum_n a_n W(n/X)=integral V(tX)dmu(t).

Both mass and first moment of mu are zero, while integral t log(t)dmu(t)=integral W(t)dt=A. For a_p=log p and zero at composites, B(log X)=-X^(-1/2) integral E(tX)dmu(t) for E(Y)=V(Y)-Y log Y-cY, any c. A von Mangoldt sum needs the square and higher-power corrections.

The mixed signs prevent transferring an upper bound on an otherwise unrestricted E directly: arbitrarily negative E near the central negative atom can produce arbitrarily positive integrals. More generally, if W is a nonzero compactly supported function or distribution in (0,infinity) and (tW)'' is a finite signed Radon measure, its mass and first moment vanish by distributional integration against cutoffs equal to 1 and t on the support. The measure must have both signs, since a compactly supported affine distribution is zero. When the second derivative is not a measure, the signed-measure formulation is inapplicable. Additional arithmetic constraints could still allow other inequalities; the obstruction is not an impossibility theorem for every method. Inert-prime ramp bounds in the reported external proof are not automatically bounds for all primes.

Two earlier negative controls remain relevant. The fictitious positive density 1-1/(2sqrt x)+epsilon x^(delta-1/2)cos(gamma log x), x>=1, 0<delta<1/2, 0<epsilon<=1/4, gamma!=0, obeys an analogue of the PNT yet gives local deficit h^2/2-epsilon Re(exp((delta+i gamma)R)M(delta+i gamma)), oscillating with unbounded amplitude. This is not a prime distribution, only a demonstration that mean density and the square bias alone are insufficient. A fixed step-function majorant of W with positive excess mass likewise loses order X in the unnormalized prime sum by PNT, too much for the desired O(sqrt X) control.

A concrete sufficient target using exact divisibility is

    sum_(d<=2X) mu_Mobius(d) sum_(m>=1) log(m) W(dm/X)
        <= A X+(3/20)sqrt(X)

for all sufficiently large X, by Lambda=mu_Mobius*log. It would imply positive B by S2->h^2/2. It is not a proved bound: merely rewriting the problem in terms of Möbius does not control cancellation. This remains the structural frontier.

## 6. Provenance and audit boundaries

The two [local criterion](../archive/audit-notes/2026-12-03-fejer-local-diadica.md) and [finite certificate](../archive/audit-notes/2026-12-03-fejer-certificado.md) Claude reports are included verbatim; historical proposed thresholds, estimates and wording remain as originally supplied. In particular, the first report's crossing h≈0.4044 and apparent optimal relative margin h≈1.75 are numerical, not certified global thresholds. For each fixed h with certified m(h)>0, the analogous eventual criterion follows (for h>log 2, the finitely many prime translates crossing R=0 contribute an entire correction to the Laplace transform). The claim in the second report about 2469 approximate ordinates is a numerical consistency check, not by itself a rigorous completeness certificate. Its large-sieve extension used floating-point block sums with a safety margin; the new symmetric extension replaces that calculation, not retroactively certifies it.

The original local pilot (9 manifest entries), first audit (13), finite certificate supplement (13), second audit (14; the 13 mentioned in its LEEME refers to the audited GPT package, not the audit's own manifest), and symmetric extension (7) were checked against their direct manifests in consolidation. Their original full ZIPs, all raw data, and the private master remain preserved outside this public snapshot. The selected original code, integer JSONs and both audit notes are included byte for byte; the full five new ZIP containers and the auditors' large raw-data and independent scripts are not uploaded in this update. The earlier 24 public archives are unchanged. See [source archive hashes](../reproduction/fejer_dyadic/SOURCE_ARCHIVES.md) and [reproduction instructions](../reproduction/fejer_dyadic/README.md).

The separate lemniscatic factorization pilot is retained in the private research history as a negative control: 131/600 factorizations versus 357/600 for Pollard rho under their respective experimental budgets; no speed advantage, no large-integer breakthrough, and no implication from the prime-band certificate to factorization. The separate audit reproduces its results and confirms the negative conclusion; the private pilot and its audit are not included in this spectral supplement. Industrial applications remain separate.

The [third audit summary](../archive/audit-notes/2026-12-03-fejer-extension-audit-summary.md) records independent review of the analytic steps, the check of Johnston's exact domain, the replay and conservative integer enclosures. The original complete combined audit ZIP is retained privately; only its Fejér findings are summarized publicly. The first constant enclosure uses integers scaled by 10^100, but its interval width for m is about 1.2e-7, not 100 decimal digits of accuracy. No change to the certified endpoint or proof is needed.

## 7. References

- M. Suzuki, *Aspects of the screw function corresponding to the Riemann zeta-function*, J. Lond. Math. Soc. 108 (2023), 1448–1487, https://doi.org/10.1112/jlms.12785 ; https://arxiv.org/abs/2206.03682.
- M. Suzuki, *On variants of Chebyshev's conjecture*, Ramanujan J. 68 (2025), 95, https://doi.org/10.1007/s11139-025-01238-9 ; correction https://doi.org/10.1007/s11139-025-01289-y.
- L. Schoenfeld, *Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II*, Math. Comp. 30 (1976), Theorem 10 (6.3), https://doi.org/10.1090/S0025-5718-1976-0457374-X.
- D. Platt and T. Trudgian, *The Riemann hypothesis is true up to 3·10^12*, Bull. Lond. Math. Soc. 53 (2021), 792–797, https://arxiv.org/abs/2004.09765.
- E. Hasanalizade, Q. Shen and P.-J. Wong, *Counting zeros of the Riemann zeta function*, J. Number Theory 235 (2022), 219–241, https://arxiv.org/abs/2107.06506.
- D. R. Johnston, *Improving bounds on prime counting functions by partial verification of the Riemann hypothesis*, Proposition 3.1, https://arxiv.org/abs/2109.02249.
- Related literature: J. C. Lagarias, Acta Arith. 89 (1999), 217–234; P. Danesh, https://arxiv.org/abs/2611.10726 (only abstract consulted during derivation; no priority assessment).
- External context as recorded on 3 December 2026: L. Alpöge, https://alpo.ge/remark.pdf, and M. Rubinstein, https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/. Their reported formal verification and shorter outline motivate the comparison with divisibility ramps, but neither a full human-readable proof nor the Lean code was independently checked by this project. None of the equivalences or finite bounds assumes the announced proof.

The symmetric extension has now received independent AI-assisted review. The next task is structural control at unbounded scales, rather than enlarging a finite numerical range. The genuine zeta leading constant, classical Cantor comparison and all earlier conditional hypotheses are unaffected.

## 8. General sampling theorem (independently AI-audited, v0.1.7)

The fourth-power result in Section 2 remains valid, but the explicit formula removes its restriction on the exponent. Fix any k>0, and let R_n=k log n. The following are equivalent:

1. RH.
2. B(R_n)>=0 for every sufficiently large integer n.
3. B(R_n) is bounded below eventually.
4. For every epsilon>0 there exist C_epsilon and n_epsilon such that B(R_n)>=-C_epsilon exp(epsilon R_n) for all n>=n_epsilon.

More generally, the same equivalences hold for any increasing sequence R_n tending to infinity with R_(n+1)-R_n=O(exp(-c R_n)) for some c>0. The constants may depend on the fixed sequence. This is not a statement about arbitrary sparse subsequences.

Proof. The unconditional explicit formula in Section 4 gives B(R)=Z(R)+O(1) as R tends to infinity. In the critical strip, M(a)=O((1+|Im a|)^(-2)), where a=rho-1/2. For every 0<alpha<1, the zero count N(T)=O(T log(T+2)) implies sum_rho |a|^alpha |M(a)|<infinity. Let delta=sup_rho Re(a). The supremum need not be attained. For 0<=d<=1, |exp(ad)-1|<=C min(1,|a|d)<=C |a|^alpha d^alpha, uniformly in the strip. Absolute summation yields

    |Z(R+d)-Z(R)| <= C_alpha exp(delta R) d^alpha.

For power sampling the forward gap is k log(1+1/n)=O(exp(-R_n/k)). In the general case use the stated c. Suppose RH fails, so delta>0. Choose alpha in (0,1), then epsilon in (0,delta), and eta strictly between max(0,epsilon,delta-alpha c) and delta. Assumption 4, with this epsilon and the estimate on Z, implies B(R)>=-C exp(eta R) eventually at all real R, by taking the last sample R_n<=R and using B-Z=O(1). Since eta<delta, some zero has Re(a)>eta.

The Laplace transform of B in Section 2 has meromorphic continuation to Re z>0; the real pole at 1/2 cancels, there are no positive-real poles, and M(z) has no zeros there or elsewhere in Re z>0. The chosen off-line zero therefore gives a genuine pole with Re(a)>eta. The eventually nonnegative function B(R)+C exp(eta R), corrected on a compact interval if necessary, must have real abscissa of convergence at least Re(a), by the pole and uniqueness of analytic continuation. Its abscissa is finite above by initial convergence in a right half-plane. Landau's lemma forces a singularity at that real abscissa, whereas the known continuation is analytic at every real point greater than eta. This contradiction proves 4 implies RH. Under RH the previously established positive eventual margin gives 2, which implies 3 and then 4.

This argument, and the weaker sample bound in item 4, have received independent AI-assisted review; see [audit summary](../archive/audit-notes/2026-12-03-fejer-sampling-audit-summary.md). It requires analytic interpolation of the spectral expression, not an arithmetic interpolation bound across all real X. There is no claim of faster factorization, faster evaluation of an individual prime-band sum, or a proof of RH. Bibliographic priority remains to be determined. The published finite certificate is unchanged.

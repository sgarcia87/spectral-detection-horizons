# Unilateral rigidity of zeta perturbations and the relative Weil form

Working research note, 4 December 2026. Research direction: Sergi Garcia Mecinas; AI-assisted derivations, computations and independent mathematical checks. A condensed English presentation of the reviewed results in the consolidation of 4 December 2026. The presentation itself has not received human peer review. Bibliographic priority and optimality are open.

**Abstract.** We bound the relative divisor of a meromorphic multiplier of the Riemann zeta function by only the negative part of the coefficients of its logarithmic derivative. Under reflection with the same gamma factor and eventual arithmetic positivity, an O(sqrt(X)) prime deficit confines the relative divisor to the critical line. A three-harmonic argument gives a sufficient rigidity constant 7/11, including equality. A quadratic Euler polynomial has an explicit triangular Weil defect. These are relative results, not a proof of RH.

## 1. Hypotheses and a unilateral Landau lemma

Let P be a nonzero meromorphic function on C of finite meromorphic order, real under conjugation, normalized by P(sigma) -> 1 as real sigma -> +infinity, and without poles on the positive real axis. Suppose

    B(s)=-P'(s)/P(s)=sum_(n>=2) b(n)n^(-s)

converges absolutely in some right half-plane, with real coefficients. Write Z=zeta P, Lambda_Z=Lambda+b, b_-=max(0,-b), b_+=max(0,b), A=sum b_- n^(-s), C=sum b_+ n^(-s), D(X)=sum_(n<=X)b_-(n), D_1(X)=sum_(p<=X)b_-(p).

Let alpha=max(0, abscissa of convergence of A). Then A,C,B converge absolutely in Re s>alpha and P has no divisor there. Indeed, if the abscissa of C were sigma_c>alpha, Landau's theorem for nonnegative coefficients would force a real singularity at sigma_c. Since C=B+A, the only possible singularities come from the divisor of P. A zero of order m>=1 gives B(sigma)=-m/(sigma-sigma_c)+O(1) from the right, incompatible with C(sigma)>=0. Positive real poles of P are excluded. Thus the abscissa of C is at most alpha, and analyticity of B excludes the divisor. If A(beta)<infinity at real beta>0, the same argument excludes the divisor on Re s=beta: B>=-A excludes a real zero there, C(beta) is finite by monotone convergence, and the absolutely convergent boundary sums bound B radially at every point.

Add the reflection

    Q^(s/2)P(s)=epsilon Q^((1-s)/2)P(1-s),
    Q>0, epsilon in {-1,+1}.

This follows when the completed Z has the same gamma factor as zeta and conductor Q. Entire completion of Z implies the no-positive-real-poles condition on P, since xi has no zeros on the positive real axis. The reflection is not by itself the complete conductor-one functional equation of zeta. If alpha<1/2 or A(1/2)<infinity, reflection excludes the remaining divisor. Hadamard gives P=exp(R) with R a polynomial; reality and normalization force R constant modulo 2 pi i, so P=1, Q=1 and epsilon=1.

## 2. Necessary cost of a relative zero or pole

Let rho=beta+i tau, beta>0, m=ord_rho P !=0, and m0=ord_beta P>=0. Then

    limsup_(X->infinity) D(X)/X^beta >= (|m|+m0)/(2 beta).       (1)

If the limsup L is finite, A,C,B converge absolutely to the right of beta by Section 1. For sigma=beta+delta, |B(sigma+i tau)|<=A(sigma)+C(sigma)=2A(sigma)+B(sigma). Multiply by delta and use the residues -m,-m0 to obtain liminf delta A(sigma)>=(|m|+m0)/2. Partial summation gives A(sigma)=sigma integral_1^infinity D(x)x^(-sigma-1)dx and limsup delta A(sigma)<=beta L, proving (1).

A sharper phase inequality is

    Re(exp(i phi)B(sigma+i tau))-B(sigma)
      <= sum_n b_-(n)n^(-sigma)[1-cos(phi-tau log n)].           (2)

The difference between right and left is the same nonnegative sum with b_+ instead. Choosing phi=pi for m>0 and phi=0 for m<0 bounds |m|+m0 by the liminf of delta times the right side. Neither (1) nor (2) requires the reflection or positivity of Lambda_Z. They are necessary constraints on modifications, not sufficient conditions for realizing a divisor.

## 3. Rigidity at the square-root scale

Assume in addition the reflection and Lambda_Z(n)>=0 except at finitely many indices. If D_1(X)=O(sqrt(X)), the divisor of P is on Re s=1/2. If

    c=limsup_(X->infinity) D_1(X)/sqrt(X) <= 7/11,               (3)

then P=1, Z=zeta, Q=1 and epsilon=1.

Proof. Apart from finitely many exceptions, b_-(n)<=Lambda(n). The ordinary PNT gives

    sum_(p^k<=X,k>=2) log p=(1+o(1))sqrt(X).

Hence D(X)=O(sqrt(X)), alpha<=1/2, and Section 1 and reflection confine the divisor to the line. Let sigma=1/2+delta. For the prime-power budget K(s)=sum_(p,k>=2)(log p)p^(-ks), the powers k>=3 are absolutely convergent at Re s=1/2. The square part is -zeta'(2s)/zeta(2s) minus an analytic series there. The simple pole at 1 and the classical nonvanishing of zeta on Re s=1 imply

    delta K(sigma) -> 1/2,
    delta K(sigma+i t) -> 0 (each fixed real t !=0).             (4)

Partial summation gives limsup delta sum_p b_-(p)p^(-sigma)<=c/2. In particular 0<=m(0)=ord_(1/2)P<1 follows from B>=-A, the budget (1+c)/2<1 and absence of real poles, so m(0)=0. Using (2) and (4) alone proves the earlier sufficient condition c<1/2: for a nonreal divisor, 1<=|m|<=1/2+c. The following moment argument includes larger c.

Suppose m(tau)!=0 for some fixed tau!=0, and put theta_n=-tau log n modulo 2pi. On the circle define positive measures

    V_delta = delta sum_p b_-(p)p^(-sigma) Dirac(theta_p),
    K_delta = delta sum_(n not prime) M(n)n^(-sigma) Dirac(theta_n),
    U_delta = delta sum_n b_+(n)n^(-sigma) Dirac(theta_n)
              + K_delta - delta sum_(n not prime) b_-(n)n^(-sigma) Dirac(theta_n),

where M(n)=max(Lambda(n),b_-(n)) for nonprimes; it differs from Lambda on only finitely many indices. Their difference U_delta-V_delta-K_delta has Fourier coefficients delta B(sigma+i k tau). By (4), K_delta tends weakly to half the normalized Haar measure (all its nonconstant Fourier coefficients tend to zero). The masses of V_delta are bounded in limsup by c/2; those of U_delta are bounded since delta B(sigma)->0. Pass to a weakly convergent subsequence U,V. Their masses u,v and moments satisfy

    v<=c/2, u=v+1/2,
    integral cos(k theta)d(U-V)=-m(k tau) in Z (k>=1).

Rotate both measures by pi if needed; integrality and masses are preserved. Since the first moment is a nonzero integer with magnitude <=u+v<=1/2+c<2, it is now 1. Set

    e_U=integral(1-cos theta)dU, e_V=integral(1+cos theta)dV,
    E=e_U+e_V=2v-1/2<=c-1/2,
    x=integral(1-cos 2theta)dU, y=integral(1-cos 2theta)dV.

E>=0 implies c>=1/2, v>=1/4, u>=3/4. The integral second moment is 1/2-x+y, so max(x,y)>=1/2. The identities 1-cos 2theta=4(1 +/- cos theta)-2(1 +/- cos theta)^2 and Cauchy-Schwarz give x<=4e_U-2e_U^2/u and y<=4e_V-2e_V^2/v. For c<=7/11, E<=3/22<min(u,v). Monotonicity in the deficit and in the mass gives

    1/2 <= max(x,y) <= 4E-2E^2/u
         <= 6(c-1/2)/(1+c).                                   (5)

This rules out c<7/11. At equality the inequalities force v=7/22, u=9/11, E=3/22, x=1/2 and e_U=E,e_V=0 (the bound for y is strictly smaller because v<u). Equality in Cauchy-Schwarz then forces cos theta=5/6 U-almost everywhere and cos theta=-1 V-almost everywhere. But the third moment would be

    (9/11)[4(5/6)^3-3(5/6)]-(7/22)(-1)=1/6,

contradicting integrality. Thus the divisor is empty, and Hadamard and normalization finish the proof. QED.

The relaxed two-moment problem has the indicated extremizer; it is not an extremal analytic multiplier. The constant 7/11 is sufficient, not proved optimal. The proof does not assume that the ordinates tau, 2tau or 3tau are isolated from other zeros. A finite Dirichlet polynomial P is a special case: its logarithmic derivative is supported on the monoid of finitely many primes, hence the negative coefficients permitted by eventual arithmetic positivity give A absolutely convergent in Re s>0.

## 4. Relative Weil identity and an exact triangular detector

For complex f in C_c^infinity(R), let g=f*tilde f, where tilde f(u)=conj f(-u), and Phi(s)=integral g(u)exp((s-1/2)u)du. On the critical line Phi(1/2+i t)=|integral f(u)exp(i t u)du|^2. Under the initial hypotheses and reflection,

    W_P(f)=sum_rho ord_rho(P) Phi(rho)
          =(log Q)||f||_2^2
             -2 Re sum_n b(n)n^(-1/2)g(log n).                 (6)

The sum on the right is finite. Integrate the logarithmic derivative of H=Q^(s/2)P(s) against Phi on a rectangle with right edge far into the half-plane of absolute convergence and left edge its reflection. Finite meromorphic order bounds divisor counts polynomially and permits a sequence of horizontal sides away from the divisor with polynomially bounded logarithmic derivative, by Hadamard factorization. Rapid decay of Phi eliminates the horizontal integrals and gives absolute convergence of the residue sum. Reflection yields the right-edge integral of H'/H times Phi(s)+Phi(1-s). Substituting log Q/2-B(s) and Fourier inversion proves (6). This is the difference of the Weil forms for the two completed functions when the completion of Z is entire, with common gamma and pole terms canceled. It is not the absolute form for zeta. If f has support in an interval of length R, Cauchy-Schwarz and the support of g also give

    |W_P(f)-(log Q)||f||_2^2|
      <= 2 exp((sigma-1/2)_+ R)(2A(sigma)+B(sigma))||f||_2^2

for sigma>alpha.

For p prime and a>0, take P(s)=1+a p^(-s)+p^(1-2s) and Q=p^2. Let r_+,r_- be the roots of r^2-ar+p=0. When a>2sqrt(p) the added zeros have real parts log(r_+)/log p and log(r_-)/log p, at odd multiples of pi/log p in ordinate. For 0<a<2sqrt(p), the roots are conjugate of modulus sqrt(p), and the added zeros lie on the critical line; equality gives double zeros on the line. Use the indicator of an interval of length R=2log p, so g(u)=(R-|u|)_+. In (6) only b(p)=a log p contributes. Approximation by smooth convolutions is justified here by the vertical arithmetic progressions of zeros and inverse-square decay of the indicator autocorrelation transform. Thus

    W_P(f)=(4-2a/sqrt(p))(log p)^2.                             (7)

This single triangular defect detects precisely the transition to off-line added zeros within this family. For p=a=5, it equals approximately -1.222969228888095. No sign is asserted for W_zeta+W_P in this test.

## 5. Counterexamples and scope

With integers 2sqrt(p)<a<p+1, the above Z=zeta P has positive integer multiplicative coefficients z(n)=1+a 1_(p|n)+p 1_(p^2|n), a single pole, weighted count P(1)x+O(1), and an entire completion satisfying reflection with conductor p^2. Yet it has off-line zeros because 1<r_-<sqrt(p)<r_+<p. Its modified von Mangoldt coefficients obey

    Lambda_Z(p^k)/log p=1+(-1)^(k-1)(r_+^k+r_-^k),

negative for even k (at p=a=5, Lambda_Z(25)=-14 log 5). It is therefore not a counterexample to Section 3. The formal Selberg identity holds by Dirichlet differentiation and inversion but does not restore positivity. At beta=log(r_+)/log p the negative-coefficient budget satisfies delta A(beta+delta)->1/2, attaining the residue bound in Section 2 for a simple relative zero in the larger class without arithmetic positivity.

If positive real poles are allowed, P=1/(1-a p^(-s)+p^(1-2s)) with the same p,a has reflection with Q=p^(-2), D=0 and positive real poles at log(r_±)/log p. Thus the analytic hypothesis cannot simply be dropped.

Arithmetic coefficient positivity is not Weil positivity. The latter, for all admissible tests of the genuine zeta function, is equivalent to RH. The above results exclude certain changes of divisor; they do not prove anything about the truth of RH for the unmodified divisor.

## 6. Reproduction and antecedents

[Exact moment verifier](../reproduction/rigidity/verify.py) and [original JSON](../reproduction/rigidity/results.json) check 16,610 rational identities and inequalities, including the nonintegral third moment. An independent AI-assisted check also used linear programming over 2,001 angles, agreeing with the scalar bound (5) within 1e-6 for the tested values; the analytic argument, not the numerical mesh, proves (3). No analytic extremizer or optimality certificate is claimed.

Relevant antecedents include Landau and Hadamard, Hamburger-type uniqueness, and strong multiplicity-one results. See K. Soundararajan, *Strong Multiplicity One for the Selberg Class*, Canad. Math. Bull. 47 (2004), 468–474; D. W. Farmer, A. Pitale, N. C. Ryan and R. Schmidt, [Multiplicity one for analytic L-functions and applications](https://arxiv.org/abs/1305.3972); and A. Connes and C. Consani, [Weil positivity and Trace formula, the archimedean place](https://arxiv.org/abs/2006.13771). The hypotheses and coefficient budget here must be compared carefully with these works; no priority or global strengthening of their theorems is asserted. The results of the underlying research received independent AI-assisted mathematical checks; this condensed English note is a working presentation, not peer review.

## 7. Subsequent comparison

[MEROMORPHIC_SCOPE.md](MEROMORPHIC_SCOPE.md) derives finite-pole uniqueness from classical degree-one results without an Euler-product hypothesis, and records the explicit controls and finite L-product filters. This comparison does not imply that the wider meromorphic class has nontrivial finite-budget examples. The 7/11 theorem remains a sufficient relative rigidity bound.

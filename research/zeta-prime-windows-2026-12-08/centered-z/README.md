# Centered first-band diagnostic — 8 December 2026

Research direction: Sergi Garcia Mecinas; AI-assisted research, implementation and checks. **Separate experimental research checkpoint.** Not a proof of the Riemann hypothesis, not a release, not peer reviewed. Private mathematical notes and independent audit reports are not redistributed here. The historical manuscript, exact finite window certificates, rights and previous deposits are preserved.

## Status of the arithmetic line

- Exact prime-window certificates: 13 octaves in the preceding checkpoint (1,641,566 segments).
- Correlation imitators: distinguish leading correlation statistics from the quantitative error control needed for mean-square energy; no implication about actual primes from those models.
- Compensated Möbius convolution, dyadic Mertens blocks, regrouping of smooth terms with the full compensator: 39 finite Gram matrices (three cuts, 13 octaves) retained privately. Independent numerical replay agreed within 6.83e-13 per entry. Neither the edge nor fixed blocks have been controlled asymptotically.
- Growing-block tail: research derivations isolate a range above X^(1/3+epsilon). The R comparable to X^(1/4) region remains the target. Do not extrapolate fitted constants.
- First resonant band: the two counterexamples, interior Mellin-weight calculation and small-factor estimate received favorable independent AI-assisted review within their stated hypotheses. The private A–D note still awaits human mathematical review and priority checking. The G-sector numerical reproduction does not establish its analytic lemmas. Z and the first band as a whole remain open.
- Rational-frequency regrouping: identical fractions must be combined with signed coefficients. Exact cancellations do occur; e.g. 2/91-4/182=0, but additional representations must be included before asserting that a complete group vanishes. The 83.56% decrease in the last finite scale concerns coefficient-square mass, not Mellin energy. The diagonal estimate and off-diagonal interactions remain separate.
- Seven-window follow-up: signs reduce a weighted coefficient quadratic form relative to its diagonal; no asymptotic decay is established. Centering the spectral majorant improves finite estimates, not the known asymptotic order.

## Reproduce the final centered quantity

Run `python3 verify_centered.py` with NumPy. This self-contained new replay uses integer divisor inversion for Möbius, integer convolutions and a sweep over log-window events. All 13 rounded reference values agree in the local test with absolute tolerance 2e-10; no interval enclosure is claimed. The maximum divisor is 393216, the existing limit, not a larger sieve. It does not recompute the 39 earlier matrices or all Mellin energies. It is not the original private reproduction package.

Conventions: X=2^j, R dyadic near X^(1/4), N=X/R, a=N/2, b=6N, D=floor(sqrt(X)). The finite Y and Q cuts are frozen in CASES. They must not be substituted for the asymptotic auxiliary cut in an analytic proof.

Let c(q)=1_{Q<q<=b} sum_{de=q,d,e>Y} mu(d)mu(e), z(n)=sum_{q|n}c(q). The diagnostic is

    Q_delta = integral |sum_{|log(n/N)-h|<=delta/2, a<=n<=b}
                 z(n)/sqrt(n) exp(-i t0 log(n/N))|^2 dh,
    delta=1/R, t0=3*pi*R.

For T(t)=sum z(n)/sqrt(n) exp(-it log(n/N)), the exact box-convolution/Plancherel identity is

    (1/(2*pi)) integral_R |T(t)|^2 sinc^2(delta*(t-t0)/(2*pi)) dt
       = delta^(-2) Q_delta,

where sinc(v)=sin(pi*v)/(pi*v). The centered weight still has tails. With the exact first-band Mellin weight W_R and M=sup W_R/sinc^2 on [2*pi*R,4*pi*R], E_1(T)<=2 M delta^(-2)Q_delta (both conjugate bands). This is an upper bound, not an equivalence or an identity with local x-energy. The original seven-window integrations were direct; later band energies were retained references, not new integrations.

For the last five windows the finite values R*Q_delta are approximately 1.59, 1.45, 1.36, 1.38, 1.28. A possible Q_delta=O(1/R) bound is **not established**. Elementary Cauchy with divisor bounds yields Q_delta << (N/R^2)log^8(2N), losing a power of order X^(1/4) in this region. A sufficient goal for summable norms in this band is Q_delta=O(log^(-4-eta)X), eta>0. A proof must exploit arithmetic signs or other genuine structure; bounded arbitrary coefficients can align with the modulating phase.

## Resume here

Work only on the short signed modulated sums of z(n) of length about N/R. Retain the phases, cut Q, exact endpoints, and the distinction between local energy and a global spectral upper bound. Audit pending estimates before promoting them. Do not expand the sieve, claim a proof of RH, or merge the new material into the original manuscript. No new Zenodo deposit. Private originals, proof drafts, auditor reports and the reproducible full chain are maintained separately by the research owner. This public checkpoint intentionally contains only the status and a finite diagnostic.

# Arithmetic observers and compensated windows (snapshot v0.1.4)

This record preserves the independently AI-audited mathematical pilots, not a proof of the Riemann hypothesis, a novelty claim, or human peer review.

## Sources

- [Compensated Fejér windows](../archive/pilots/AIv1_Riemann_ventanas_compensadas.zip), SHA-256 `83f4fdd94be47dde92c546544b991a1701e5aa219631dade6a417e0074728750`.
- Its nested `previous/AIv1_Riemann_observador_aritmetico.zip` is byte-identical to the original (SHA-256 `f8e983eb5d015f6f09cac737867ea38e9d752830b34ad2a7a43c73e9318385e4`). This contains the prior threshold-removal Julia pilot.
- [Independent arithmetic and window audit](../archive/audits/auditoria_riemann_observador_ventanas.zip), SHA-256 `133d6693394c461c8482dc092b7165ba29899145aa73a3149da28fdc25637282`, 24 manifest entries verified.
- [Independent threshold-removal audit](../archive/audits/auditoria_renormalizacion_sin_umbral.zip), 16 manifest entries verified; see [fractal supplement](FRACTAL_SUPPLEMENT.md).

## Audited results

| Claim | Scope |
|---|---|
| Prime-based Cayley observer of xi'/xi | Classical Herglotz positivity equivalence at fixed center a>1; explicit Laguerre coefficients with rigorous tail bounds. |
| Finite Toeplitz certificates | Centers a=8,16,32,64 with N=6,12,25,40 respectively, certified without assuming RH or using zeros. These are not a single growing sequence at fixed center. |
| Finite-prime cutoff failure | Uncompensated finite sum leaves an artificial pole at s=1. Violations at indices 2,8,22,49 for a=2,4,8,16 with cutoff 512; not failures of RH. |
| Compensated Fejér criterion F | Within the analytic hypotheses of the pilot, RH is equivalent to D_R(t)≥0 for every real t along some unbounded sequence R; derives from explicit-formula/Herglotz theory. The audit notes that the Montel argument must exclude every constant unimodular limit, not only 1, using nonconstancy on the original half-plane. |
| Global finite-window certificates | R=1 and R=2, all real t, certified lower bounds approximately 0.00011632048 and 0.00011750577. Positive approximants at these fixed scales, not positivity of the original xi for all dimensions. R=3: inconclusive global certificate, positive sampled values. |
| Rectangular compensated control | At R=1,t=9.5, interval approximately [−0.286187,−0.285565]. Pole compensation alone does not ensure positivity. |
| Artificial quartet detection | Conditional on a positive discrete zeta-type background and fixed non-atomic target, sufficient scale R=O(|δ|^(-1/2)); no matching lower-bound proof. |

The audit compares the arithmetic moments against an independent Euler–Maclaurin/Cauchy calculation and approximately 2469 zero ordinates with a synthetic density tail. It reproduces 40/40 quartet checks. The archived Fejér numerical checks compare the explicit formula with a truncated spectral sum, with differences at most about 5e-7. Its five archived result JSONs match the original pilots byte for byte, which this consolidation checked directly. The auditor could not run the mpmath-dependent independent script and used a separate method. No new full replay was performed here.

## Numerical observations — not uniform theorems

- The observed logarithmic loss of precision of the fixed-center Toeplitz certificates corresponds to about 1.5, 1.0, 0.66 decimal digits per additional dimension at a=8,16,32, respectively. These are finite-regime empirical rates, not a proven asymptotic law.
- In the sampled height range and 1≤R≤64 the positive Fejér margin was of order 0.03–0.04/R, while the separate prime/pole terms grow at scale exp(R/2)/R. These fits quantify cancellation difficulty; neither a global minimum nor an arithmetic lower-bound on computational complexity has been established.
- The fine scan at γ=10 and δ between 0.002 and 0.2 reports a fitted window exponent 0.488. It supports the sufficient exponent 1/2 but does not establish optimality or a limit. A cutoff e^R counts integers, not exactly prime powers; the prime-power count has logarithmic corrections. This is not a direct complexity comparison with Toeplitz degree.

## Open frontier

Prove a structural estimate for the compensated prime sum that ensures D_R(t)≥0 for every t along an unbounded sequence of R without assuming RH. That is the unresolved arithmetic content of the equivalent criterion, not something implied by two finite certificates. Avoid circular use of the positive spectral representation. The classical Cantor comparison and the genuine zeta leading constant remain open in the respective models. Keep earlier working manuscript v0.1 unchanged; no statement here depends on the status of an external RH announcement.

## Follow-up, snapshot v0.1.7 (3 December 2026)

The [local dyadic prime criterion](FEJER_DYADIC.md) is the current continuation of this arithmetic line: RH is equivalent to nonnegativity of the local ordinary-prime deficit on all sufficiently large scales, and the new independently AI-audited general sampling theorem suffices on X=n^k for any fixed k>0, even with an eventual subpower lower bound on the deficit; see Section 8 of the supplement. The prime-square term tends unconditionally to (log 2)^2/2; the strictly positive asymptotic margin is conditional on RH. The first integer finite certificate and the global equivalence have received an independent AI-assisted audit. The subsequent symmetric finite extension to 3.3856e20, using published partial zero verification rather than global RH, has now received an independent AI-assisted audit, including analytic review and byte-for-byte replay of its integer certificate. The original statements and limits above remain unchanged. The all-scale structural estimate, not the finite numerical range, remains the objective.

## Subsequent cancellation results (v0.2.0)

The [arithmetic supplement](MOBIUS_CANCELLATION.md) records the current structural results and obstructions, separately from the original finite-window certificates.

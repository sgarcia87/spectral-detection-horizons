# Claim and audit ledger (v0.1)

All statuses describe the supplied working research and its archived AI-assisted checks, not a human or formally certified result. The present consolidation does not rerun every historical experiment. Historical reports are preserved byte for byte; the current manuscript controls the wording of current claims.

| Claim | Current scope | Evidence / audit |
|---|---|---|
| Positivity criterion for xi'/xi and Toeplitz matrices | Classical, equivalent to RH; no new priority | `nucleo_Gram`, `auditoria_riemann_nucleo_gram`; Lagarias, Li, Bombieri–Lagarias |
| Quartet rank and inertia | Exact finite update for N≥4, γ>0, nonzero small δ; on-line rank two | `horizonte_radial`, `auditoria_horizonte_radial` |
| Radial threshold and variational coefficient | Fixed N, fixed γ, positive definite background | `horizonte_variacional`, `auditoria_horizonte_variacional` |
| Horizon first and second order | Prescribed positive discrete background with counting and separation hypotheses; fixed height, actual finite δ handled | `horizonte_segundo_orden`, `auditoria_segundo_orden`; Montgomery theorem conditional on RH for actual xi measure |
| Exact weighted ordinate-space Christoffel formula | Parity restriction essential; N-dependent weights | `auditoria_segundo_orden` §4, `constante_limite`, `constante_modelos_suaves` §1 |
| Reduction to fixed compact measure; height factor | Fixed target outside support; no uniformity or atomic-target extension | `constante_limite`, `auditoria_modelos_suaves` |
| Smooth model constant e/4; equispaced e/2 | Model-specific normalizations; not the genuine zeta limit | `constante_limite`, `constante_modelos_suaves`, `auditoria_modelos_suaves` |
| Transfer upper bound e/4; equality under exp(−A(log k)^B) lower gap bound | RH and fixed non-atomic target for zeta; equality requires extra hypothesis | `transferencia_constante`, `auditoria_transferencia` |
| Double/split-pair counterexamples | Artificial distributions, not zeta counterexamples; do not assert full Montgomery pair-correlation law | `constante_modelos_suaves`, `transferencia_constante`, subsequent audits |
| Sharper root location and uniform separation improvement of the audit | Further derivations, retained in `auditoria_transferencia` and later pilot; not core theorems of this manuscript | `auditoria_transferencia`, `localizacion_y_separacion` |
| Latest root index O(m³ log^(3/2)m), sparse-exception condition and equispaced limit 4/π² | Pending independent audit; no conclusion for actual zeta without extra conditions | `localizacion_y_separacion` |
| e/4 for genuine xi under RH alone | Open in this project | Counting alone and simplicity alone do not suffice in the model class |
| Uniform horizon in height; fixed finite N detection of arbitrary anomaly | Not established; finite N can miss small or high quartets | Original artificial-quartet controls |

## Numerical qualifications and corrections

- Early two-algorithm agreement was not a certificate of moment accuracy. The audit identified 7–10 reliable digits at N=31 instead of the earlier implied 15. Use the higher-precision independent moments for comparison; they remain non-interval computations.
- The 44/44 brackets are successful broad comparisons, but the simple estimates fail near all 53 tested thresholds (0/53); four wide intervals succeed. Keep the negative result.
- The earlier finite estimate 0.22–0.24 for the limiting constant was withdrawn. It is not evidence for a specific limit. The smooth model with exact limit e/4 also converges slowly.
- The large-N calculations use approximate genuine ordinates followed by synthetic nodes or quadrature. The real-versus-smooth comparison has identical tails after the first 2469 ordinates. It does not test an infinite perturbation and cannot prove the true-zeta constant.
- The exact ordinate-space formula is parity restricted; the ordinary sum of even and odd kernels would be the wrong observer. Distinguish the fixed-N radial expansion from a uniform finite-offset estimate at growing N.
- The new manuscript has no compiled Lean proof. A small algebraic candidate from the separate arithmetic discussion is preserved in the radial ZIP but is not a formalization of this work or RH.

## Priority and publication

Classical foundations are cited in the manuscript. A targeted search in this consolidation checked Lagarias, Li/Bombieri–Lagarias, Montgomery and discrete-polynomial equilibrium references; it is not an exhaustive MathSciNet/zbMATH or expert review. Related lines to examine include finite moment criteria for meromorphic functions, truncated moment problems, perturbations of indefinite moment matrices, discrete Christoffel asymptotics, and constrained equilibrium. The author should obtain specialist feedback and approve the license and publication version before making the repository public. No claim is made about the status of an external RH proof: the manuscript's conditional logic is independent of it.

## Supplement v0.1.2

The [new supplementary ledger](FRACTAL_SUPPLEMENT.md) records the continuous, fractal and transition branch separately. It does not revise the conditional claims of the paper v0.1.

Theorem W for weighted Julia endpoints (fixed c≥3 and strictly positive stationary Markov probabilities) is now supported by the archived independent audit; see the [supplement](FRACTAL_SUPPLEMENT.md). The cycle extension and minimal log-periodic period remain conjectural/numerical. No result in manuscript v0.1 is changed.

## Supplement v0.1.3

The new independently AI-audited mathematics-only pilot closes Theorem P for periodic targets and the corresponding Green–Christoffel comparison in weighted Julia, and Theorem R for the balanced positive endpoint with c>3+sqrt(3). Its exact interval certificate gives minimum log-degree period log 2 for c=6,20. See [the updated supplement](FRACTAL_SUPPLEMENT.md) and original audit for scope. Historical pending labels above refer to the earlier snapshot. The classical Cantor comparison, full amplitude/extrema, dyadic one-sided derivatives, lower-c extension in the audited record, weighted profiles and actual horizon prefactor are not claimed here. The original paper remains v0.1.

## Supplement v0.1.4

The new audits support the threshold-removal Julia theorem, its quantitative Hölder bound, certified amplitude bounds and J1 joint finite-offset asymptotic, within the precise domains of [FRACTAL_SUPPLEMENT.md](FRACTAL_SUPPLEMENT.md). The arithmetic observers and compensated Fejér criterion are documented separately in [ARITHMETIC_SUPPLEMENT.md](ARITHMETIC_SUPPLEMENT.md). Finite positivity certificates are unconditional within their model and stated ranges; the all-scale inequality equivalent to RH is open in this research. The measured Fejér exponent 0.488, precision-growth fits, sharp regularity and R=3 positivity outside the tested mesh are not theorems. All checks remain AI-assisted, not human peer review or Lean formalization. Manuscript v0.1 is unchanged.

## Supplement v0.1.5

See [FEJER_DYADIC.md](FEJER_DYADIC.md) for the audited local ordinary-prime criterion, fourth-power discretization, unconditional square bias, conditional margin, exact finite certificate, and signed-ramp transfer obstruction. The equivalence for every X>=2 is audited; positivity unconditionally on all X is not established by this research. The symmetric-tail extension to X=338560000000000000000 is a new finite proposition using published partial RH verification; its original integer certificates are reproduced in the public subset. The subsequent independent AI-assisted audit confirms the proof, the numerical enclosures and the byte-for-byte replay. The auditor's prior extension to approximately 1.86e19 used floating-point blocks, not intervals. External RH announcements are not premises. No claims of original priority, formalization in Lean, or peer review. The working manuscript remains v0.1.

## Supplement v0.1.6

The symmetric extension to 338560000000000000000 is now independently AI-audited; see the [audit summary](../archive/audit-notes/2026-12-03-fejer-extension-audit-summary.md). Its finite scope, published inputs and all-scale limitation remain unchanged. No proof of RH, human peer review or Lean formalization is claimed. The working manuscript v0.1 is unchanged.

## Supplement v0.1.7

The general sampling theorem and its subpower lower-bound variant are independently AI-audited; see [Section 8](FEJER_DYADIC.md#8-general-sampling-theorem-independently-ai-audited-v017) and the [sampling audit summary](../archive/audit-notes/2026-12-03-fejer-sampling-audit-summary.md). The analytic equivalence does not imply a computational advantage or establish the requisite lower bound. The original paper and finite certificate remain unchanged.

## Supplement v0.2.0

The [arithmetic-cancellation supplement](MOBIUS_CANCELLATION.md) consolidates the independently AI-reviewed centered Möbius identities, lower bounds for separated estimates, dilation kernel, the refuted small threshold, Selberg identities and Beurling controls, and parity identities. Explicit constants for a polylogarithmic smoothing cutoff are not certified here. The proposed eventual bound J_2(X)<=0.15(1-2^(-1/2))sqrt(X) fails at arbitrarily large X; it is not an open target. The original structural goal at all scales is unresolved. The paper v0.1 and the triangular finite certificate are unchanged.

## Supplement v0.3.0

| Result | Scope |
|---|---|
| [Unilateral and harmonic rigidity](UNILATERAL_RIGIDITY.md) | Analytic theorem for the specified normalized meromorphic multiplier with reflection and eventual von Mangoldt positivity; sufficient constant 7/11, including equality. Not an absolute zero-free theorem; optimality is not established. |
| Relative Weil identity and quadratic triangular defect | Exact identity with signed relative divisor; conductor p^2 in the quadratic example, not conductor one. No absolute Weil positivity claim. |
| [Continuous/discrete Beurling constructions](BEURLING_MODELS.md) | Positive generalized primes with off-line zeros; exact continuous count, but only asymptotically linear count after discretization. Exact ordinary discrete tail is a separate rigidity hypothesis. |
| [Additive-phase energy](ADDITIVE_PHASES.md) | Analytic P_X/X -> C>0 for the full common period of the specified observer. Large-sieve local bound is insufficient; the local square-root RMS is numerical only. |

All underlying proofs received independent AI-assisted review. The English notes are a condensed working presentation, not an additional peer review or an established priority claim. Three original verifiers and their JSONs are preserved byte for byte and replayed; no new all-scale estimate or finite certificate is claimed. Manuscript v0.1 and earlier certificates are unchanged.

## Supplement v0.4.0

| Result | Scope |
|---|---|
| [Meromorphic scope](MEROMORPHIC_SCOPE.md) | Finite-pole deduction from existing degree-one classification; filters for finite shifted L-products and specified rational compositions; explicit controls each outside the admissible class. No nontrivial admissible finite-budget example known here. |
| [Support compression](WEIL_SUPPORT_ENERGY.md) | Analytic norm asymptotic; finite-rank cancellation on two exponential profiles; no reduction of the L² essential norm. |
| Relative logarithmic energy | Analytic o(exp(R/2)) bound and quantitative classical-PNT-error estimate for the compensated operator. The bound may diverge; the absolute threshold 1 is not established. A concrete high-frequency profile has a positive rational lower bound, not a universal certificate. |
| [Divisibility and transition identity](WEIL_TRANSITIONS.md) | Exact ground-state transform and unconditional positive inequality for sufficiently narrow separated logarithmic pulses; two-note criterion remains equivalent to RH. |
| Fixed-period profiles | Analytic positive limiting minimum ell_kappa=1-log(2pi kappa)+kappa for 0<kappa<1 and each fixed period, with exact local valuation spectra. No growing-period, full-grid or fixed-width theorem is asserted. |

See [audit scope](WEIL_AUDIT_STATUS.md). The underlying results received independent AI-assisted mathematical checks; the new editorial condensation is not a new audit. Numerical eigenvalues are not interval certificates. No prior certificate or original manuscript has been changed.

## Finite observation extension (6 December 2026)

See [FINITE_OBSERVATION.md](FINITE_OBSERVATION.md) for the exact artificial-quartet error certificates, unique fixed support, new adaptive worst-case lower bound and uniform parameter box. These statements require the specified free-mass positive null and bounded adversarial error; they are not statements about genuine zeta zeros. Full external mathematical review and priority assessment are pending. The previously proposed sparse-pruning localization argument has not been independently refereed and is not promoted here.

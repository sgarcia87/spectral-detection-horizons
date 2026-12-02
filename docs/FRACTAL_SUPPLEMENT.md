# Spectral observability beyond the discrete zeta model — supplement (2026-12-02)

Repository snapshot v0.1.1; the PDF and citation metadata remain manuscript v0.1. Working research, independent AI-assisted checks, not human peer review or formal certification. No priority claim and no proof of RH. This supplement records work through the Cantor/crossover audit; the subsequent weighted Julia (Bernoulli/Markov) theorem remains outside this snapshot pending its own audit.

## Results and scope

All statements refer to the artificial symmetric quartet perturbation of a specified positive moment Toeplitz background, using the conventions in the original notes. Write L=log(1/\|δ\|), K_N for the fixed-dimension radial threshold, and N* for the first loss of positive definiteness (strict sign brackets in the numerical tests). A statement about K_N alone is not a joint finite-δ theorem.

| Model or claim | Result within its hypotheses | Review status |
|---|---|---|
| Continuous positive density | N* ~ (12 w(θ₀)/h³)^(1/3) \|δ\|^(−2/3), with h=(γ²+1/4)⁻¹ and density relative to normalized angular measure | Analytic derivation and independent AI audit |
| Power-type density at a non-real conjugate target | For w ~ A\|θ−θ₀\|^α, α≥0, K_N ~ A B_(α+2)/(h³ N^(α+3)), B_b=Γ(b+1)Γ(b+2)/Γ(b/2+1)²; joint horizon exponent 2/(α+3) | Danka–Totik-based derivation and independent audit |
| Open gap in regular positive-capacity support, Bernstein–Markov measure | N* ~ L/g_E(q₀) for fixed target outside support | Derived and numerically independently checked in specified arc models; not a uniform moving-target limit |
| Full-circle doubling measure with local mass comparable to r^d | K_N comparable to μ(B(q₀,1/N))/N², horizon comparable to \|δ\|^(−2/(d+2)) | Derivation and independent audit in the stated class |
| Balanced Julia endpoint | K_N comparable to N^(−(1+2/d)), horizon comparable to \|δ\|^(−2d/(d+2)), d=log 2/log(2b) for b fixed point of y²−c, c≥3 | Derivation, independent review and computations |
| Bounded log-periodic density | Nonconstant periodic prefactor in the specified model; distinct from singular Julia | Derivation and independent audit |
| Jacobi hard edge | K_N ~ B N^(−2d−4); N* ~ B^(1/(2d+4)) \|δ\|^(−1/(d+2)) for the weights specified in the note | Independent audit of constants and joint transition |
| Classical Cantor, rational support target | K_(2m+1) comparable to R(m+1)^(−d−2) via external CD-kernel-cycle theorem; R is the first/second-kind norm product | Derived application; auditor found reasonable, did not verify external preprint line by line |
| Classical Cantor, relation to Christoffel | Under Ahlfors d-regularity, 0<d<1, λ_n R(n)^d comparable to 1 from Jitomirskaya–Last and the Stieltjes transform estimate. Thus the preceding intrinsic-clock claim becomes K_(2m+1) comparable to λ_(m+1)^(1+2/d). | New analytic argument in latest audit; external theorem supplies the norm comparison |
| Classical Cantor, degree vs Green clock | λ_n(x₀) comparable to μ(B(x₀,r_G(n))) is an open target, r_G distance to a Green level curve | Numerical evidence only |
| Cantor crossing cascade | Repeated changes of numerical detection horizon near successive gaps | Numerical evidence only; not a proof of asymptotic periodicity |

## Latest audit: what is actually in the data

`auditoria_cantor_transicion.zip` has 20 direct manifest entries (the prose in its LEEME says 11). All match. Archived independent calculations place all 19 fixed + 18 moving Cantor horizons and 30 Jacobi transition horizons within the original candidate brackets. The 2×2 block decomposition eliminates mixed A/B terms in the real centered Laurent representation. These are computations for approximate measures; the reported signs are not interval-certified for the infinite Cantor measure. The new consolidation checked hashes and inspected the stored data/code, not a full replay of all scripts.

The direct Green-distance comparison uses N=9,15,21,31,45,63,91,127,181; the longer regression of the intrinsic clock uses degrees up to approximately 3100. In particular, three decades of variation in R are not three decades of polynomial degrees for a direct Green comparison. For the exterior target, the archived R*r_G values are approximately 0.091–0.108; the absolute normalization of K/(r_G² μ(B(r_G))) is target-dependent and ranges from about 8.49e3 to 2.14e4 (not a universal constant). Green is estimated via orthogonal polynomial log-increments and a finite directional/radial grid, not a rigorous distance to a level set.

For the crossing scan (600 log-spaced positions per path and δ), δ=1e−5 gives first odd detected dimension 143 at the initial position, minimum 55, maximum 751; δ=1e−6 gives 321, 67, 2575. The maxima are classified in the stored data as lying in gaps of levels 7 and 8, not as exact points of the Cantor support. The position scan suggests resolution of successive gaps; do not conclude that every maximum identifies support, that the fitted 1.6 levels per decade is a theorem, or that a single maximum in an exterior scan proves uniqueness for all δ. Finite δ, finite grid and discretization matter. Fixed-target log-periodic profiles in singular Julia likewise remain numerical; the rigorous bounded-density example is a different model.

## Original records and how to reproduce

- [Cantor and transition pilot](../archive/pilots/AIv1_Riemann_Cantor_y_transicion.zip): includes earlier original Julia, gap/fractal, power-weight and continuous pilots and their retained audits as nested ZIPs. See README and scripts `verify.py`, `crossover.py`, `check.py`.
- [Julia audit](../archive/audits/auditoria_julia.zip): independent balanced Julia, bounded-density log-periodicity and edge transition checks; also proposes weighted Julia extension.
- [Cantor and transition audit](../archive/audits/auditoria_cantor_transicion.zip): `LEEME.md`, `cantor_indep.py`, `auditoria_borde.py`, `escalas_cascada.py`, JSONs and `cascada_cantor.png`. `cantor_indep.py` takes the original pilot's `results.json` as argument. Read original notes and imports before execution; use separate temporary copies and compatible NumPy/SciPy/mpmath dependencies. The audit uses a decimal shim for some replays; compare numerical tolerances rather than demanding identical floating-point output across systems.

The three direct ZIPs are byte-preserved. The root verifier checks their direct manifests, not every nested manifest; the new consolidation separately checked all nested manifests in these three additions. Original errors and chronological comments are not silently rewritten. No original private AIv1 manuscripts or master continuity archives are included. The new supplement does not modify the paper, its assumptions, or its citation version.

## Prior work and next step

- B. Eichinger, A. Kheifets, M. Lukić, P. Yuditskii, *New universality classes associated to fractals*, [arXiv:2607.28379](https://arxiv.org/abs/2607.28379), July 2026: CD kernel limit cycles and degree scaling at a particular balanced Julia fixed point. Do not claim discovery of fractal kernel cycles.
- T. Varga, *Christoffel functions for doubling measures on quasismooth curves and arcs*, [DOI](https://doi.org/10.1007/S10474-013-0306-Z), 2013: matching Christoffel/Green level-line estimates in its specified geometric class, not automatically on disconnected Cantor sets.
- T. Danka and V. Totik, *Christoffel functions with power type weights*, [arXiv:1504.03968](https://arxiv.org/abs/1504.03968).
- Jitomirskaya–Last subordinacy estimates (1999); see the audit for the precise norm convention.
- J. B. Lasserre, E. Pauwels and M. Putinar, *The Christoffel–Darboux Kernel for Data Analysis*, [Cambridge University Press (2022)](https://doi.org/10.1017/9781108937078): support inference and anomaly detection are established applications, not claimed new here.

The central open problem for the Cantor branch is to establish or refute the two-sided Christoffel/Green comparison at specified rational targets. It is not a prerequisite for preserving the already established model-specific results. The weighted Julia draft needs separate audit. A new integrated paper should await review of these precise hypotheses, a serious literature search, and human expert review. No physical interpretation, statistical robustness under measurement noise, or real-world detection advantage has been established.

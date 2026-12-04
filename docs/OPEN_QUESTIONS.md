# Research questions remaining

1. Does the normalized constant exist and equal e/4 for the genuine zeta background under RH alone? Theorem 6.1 of the working manuscript gives an upper limit, and equality under an additional pointwise gap condition. The split-pair example rules out relying solely on counting and simplicity in the general model class.
2. Can one prove a statistical stability condition requiring only a sparse set of exceptionally small gaps, and derive it from a known or conjectural pair-correlation statement? The latest `localizacion_y_separacion` archive proposes such a condition and requires independent review. The worst-gap and sparsity thresholds are sufficient conditions, not claimed sharp.
3. What is the correct order of the smallest root for the zeta-type orthogonal polynomials? The m² behavior observed numerically and proved in a particular lattice model in the latest unaudited pilot is not yet a theorem for the zeta background.
4. Determine the leading-constant behavior at a target coinciding with a background atom, and uniform joint limits as γ grows and δ shrinks. The fixed-height results do not settle either regime.
5. Classify detection laws for other backgrounds, including continuous measures and other discrete accumulation rates. Do not extend the zeta-density result without proving the appropriate count, spacing, weight and interpolation hypotheses.
6. Obtain human expert review and conduct a full priority assessment, especially on moment-matrix criteria, low-rank perturbations and discrete Christoffel asymptotics. Formalize the elementary finite lemmas first. Do not present this as a proof of RH.

## Subsequent continuous and fractal work

See [FRACTAL_SUPPLEMENT.md](FRACTAL_SUPPLEMENT.md) for audited model-specific results, the unresolved Cantor Christoffel/Green estimate, and the audited weighted Julia endpoint and general periodic-target theorems.

- Theorem P now closes the order law and Green–Christoffel comparison for periodic weighted Julia. The classical Cantor Christoffel/Green comparison is still open.
- The audited threshold-removal extension of R covers c≥3 (the audit also identifies c>45/16 as sufficient). Establish R3′ for 2<c<45/16, nonconstancy outside c=6,20, exact extrema, sharp regularity/non-Lipschitz behavior and weighted or arbitrary periodic-target profiles.
- J1 gives an audited joint finite-offset asymptotic and distinct subsequential limits at c=6,20. A continuous periodic inverse for all phases, its minimal period and exact amplitude are not established.
- Distinguish the inverse problem (recovering support or weights from observed horizons) from the established forward laws. A single exponent determines only the combination (2+d)/eta; finite threshold coincidences do not establish non-identifiability from the entire response.

## Arithmetic observers and Fejér windows

See [ARITHMETIC_SUPPLEMENT.md](ARITHMETIC_SUPPLEMENT.md). The finite arithmetic certificates do not establish RH. The main open arithmetic inequality is positivity of D_R(t) for every t along an unbounded sequence of R, without assuming RH. A structural cancellation estimate is required; simply increasing precision or the window size is not a proof. A matching lower bound for the artificial-quartet window horizon, uniformity in height, and the atomic-target case remain open. R=3 is positive on the tested mesh but lacks a global interval certificate.

## Local arithmetic frontier (v0.1.7)

See [FEJER_DYADIC.md](FEJER_DYADIC.md). Prove an eventual, unconditional lower bound on the ordinary-prime deficit B(log X) sufficient for Landau's criterion, or eventual nonnegativity on X=n^k for any one fixed k>0. The audited general sampling theorem also permits an eventual lower bound -C_epsilon X^epsilon on that sequence for every epsilon>0. This relaxes the set of sampling centres, not the arithmetic cancellation estimate. The square bias is unconditional but the all-scale spectral bound is not. The new finite range is limited by the unverified-high-zero tail; extending it indefinitely by larger computations does not answer the structural question. The signed measure transferring a compact window to ramps has both signs, so a one-sided bound on an arbitrary error is insufficient. Study genuine divisibility constraints, not just mean density or formal Möbius inversion. The symmetric extension is now independently AI-audited. Clarify bibliographic priority (including Danesh), and keep external RH announcements distinct from these results. The original open problems and hypotheses above remain active.

## Joint arithmetic cancellation (v0.2.0)

For the smooth weight in [MOBIUS_CANCELLATION.md](MOBIUS_CANCELLATION.md), establish the one-sided bound E(X)<=0.15 sqrt(X) eventually on a fixed power mesh, without assuming RH. Centering, separating ranges and taking absolute values of divisor blocks do not yield this estimate; the proposed smaller dilation threshold has been disproved. The Beurling controls show that positivity, unique factorization in a free multiplicative system and the Selberg identity alone do not suffice. The relevant additional structure of ordinary integers remains to be identified. No local or pointwise additive-phase bound is established in this snapshot.

## Consolidated relative rigidity and additive phases (v0.3.0)

The sufficient constant 7/11 is established under the hypotheses of [UNILATERAL_RIGIDITY.md](UNILATERAL_RIGIDITY.md); it is not claimed optimal. This relative theorem does not establish absolute Weil positivity. The exact-tail proposition in [BEURLING_MODELS.md](BEURLING_MODELS.md) gives no quantitative stability estimate for approximate ordinary counting. [ADDITIVE_PHASES.md](ADDITIVE_PHASES.md) establishes the global periodic mean-square limit, not a local law or a bound at the untranslated phase. The outstanding absolute arithmetic inequality and bibliographic comparison remain open. No extension of the existing finite certificate is made.

## Absolute Weil form (v0.4.0)

The support and relative-energy norms in [WEIL_SUPPORT_ENERGY.md](WEIL_SUPPORT_ENERGY.md) concern different topologies. The outstanding condition is the top spectral value of the energy-relative full operator at most 1 for every support length, including interaction with the finite low-energy subspace. The compensated norm estimate still grows and is not a proof of positivity. In [WEIL_TRANSITIONS.md](WEIL_TRANSITIONS.md), the exact graph identity assumes separated pulses and the uniform limiting positivity assumes a fixed period. Extending to unrestricted profiles, overlapping or fixed-width pulses and dense test spaces is not established in this snapshot. Higher correlations may distinguish homometric signals but are not automatically constraints on the quadratic Weil form. [Meromorphic scope](MEROMORPHIC_SCOPE.md) leaves existence of admissible nontrivial infinite-pole multipliers with finite budget open; the constant 7/11 is not proved optimal. Bibliographic comparison and human expert review remain necessary.

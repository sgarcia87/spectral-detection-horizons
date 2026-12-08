# Finite spectral observability and detection horizons

> **Project status: RH-directed research closed (4 December 2026); finite-observation supplement added 6 December.** This public repository retains the historical record: the manuscript, proofs, numerical results, reproducibility materials, audits and negative conclusions remain available. **The approach investigated here did not produce a proof of the Riemann hypothesis.** Conditional results, finite certificates and equivalence criteria do not establish unconditional positivity at unbounded scales. AI-assisted audits are not human peer review.

**Working manuscript v0.1 · repository snapshot v0.4.2 · 6 December 2026 · not peer reviewed**

[Read the paper (PDF)](paper/article.pdf) · [LaTeX source](paper/article.tex) · [Claims and audit status](docs/CLAIMS.md) · [Reproduction guide](docs/REPRODUCE.md)

How many consecutive Toeplitz moments are required to distinguish a positive spectral background from one with an artificially added symmetric off-critical zero quartet? This project studies the radial detection threshold, its dependence on the background spectrum, and asymptotic laws in a discrete model motivated by the Riemann xi-function.

## Finite observation error and adaptive detection (v0.4.1)

[New working supplement](docs/FINITE_OBSERVATION.md) records exact finite certificate results for a synthetic quartet against all positive moment measures with free mass and bounded adversarial observation error. At gamma=1, delta=.1, epsilon=.01, the consecutive horizon is 14; the unique fixed seven-query plan among orders 0..13 is {0,1,2,3,10,11,13}. The new common-transcript proof shows that six queries cannot suffice even adaptively in the worst case. Both minima and fixed-support uniqueness are certified throughout delta in [.099999,.100001], epsilon in [.0075,.0101]. With order 14 available at the central parameters two queries suffice. Run the new rational checker with candidate regeneration: `python reproduction/finite_observation/verify.py --generate` (NumPy/SciPy; assertions enabled). See the new conditional localization and transport review below. The original manuscript, RH-directed closure, and previous deposits are unchanged.

## Sparse pruning and local-compression transport (v0.4.2)

[Analytic audit supplement](docs/LOCAL_COMPRESSION.md): in the bounded-displacement smooth-quantile model, the least degree-m polynomial zero is bounded below by c m^(-6) after o(m log m) extra counted deletions. The inverse transport without extra pruning preserves the model constant e/4 under a uniform o(m) logarithmic-compression budget in O(log m) index windows, for strictly increasing ordinates. Square-index gap compressions distinguish this condition from the old deletion budget and explain why fixed-scale pair statistics alone are insufficient. The supplied pruning audit and 184,800 rational edge comparisons were replayed. The new note is an AI-assisted analytic review; the actual zeta-zero hypothesis, repeated-ordinate inverse transport, human/formal review and priority remain open. No RH proof or new Zenodo deposit is claimed.

## Main results

For fixed target height γ > 0 and radial deviation δ, let N*(γ,δ) be the smallest matrix dimension at which the positive-background moment matrix plus the quartet update ceases to be positive definite. The background is assumed positive; for the genuine xi-function, RH is an explicit hypothesis. The quartet is artificial, not a purported genuine off-line zero.

- Rank-four update: inertia (2,2,N−4) off the line; positive semidefinite rank two on the line (N ≥ 4).
- Radial threshold: δ² t* → K_N = 1/(2h³M_N), where h = (γ²+1/4)⁻¹ and M_N is a constrained derivative-evaluation maximum.
- Under zeta-type counting and separated-node hypotheses, log K_N = −2N log N + 2N log log N + O_γ(N). The finite-deviation horizon is N* = L/(log L − 2 log log L + O_γ(1)), with L = log(1/|δ|). The proof handles finite δ directly, not by exchanging the two limits.
- The normalized leading constant reduces to the monic norms of a single compact discrete measure. For smooth logarithmic-density models its value is e/4, after dividing the height-dependent constant by sqrt(γ²+1/4). The equispaced control has a different normalization and constant e/2.
- Under RH, the corresponding normalized limsup for the xi background is at most e/4 at a fixed non-atomic target. Equality is proved under the stated extra gap hypothesis, not under RH alone.
- Smooth models with doubled or extremely close simple nodes give e/8 even with the same leading counting law. Thus density and simplicity alone are insufficient in the general class.

## New audited supplement: continuous and fractal spectra

[Read the supplementary result and audit ledger](docs/FRACTAL_SUPPLEMENT.md), covering continuous/power-weight laws, gap and hard-edge regimes, balanced Julia, Cantor intrinsic scaling and moving-target crossover. The original paper v0.1 is unchanged. The weighted Julia endpoint law for strictly positive stationary Markov and Bernoulli measures has now received its independent AI-assisted audit. The orbit-following extension (Theorem P) to arbitrary periodic Julia targets with strictly positive stationary Markov weights is now independently AI-audited, including the Green–Christoffel comparison and the finite-offset horizon order. Theorem R supplies the continuous periodic radial profile at the balanced positive endpoint for all c≥3 (the subsequent audited estimates also cover c>45/16 as specified in the supplement), with exact minimum log-degree period log 2 certified for c=6 and c=20. The joint finite-offset asymptotic yields distinct normalized horizon subsequential limits. The classical middle-third Cantor comparison, sharp regularity, and weighted profiles remain open; see the supplement.

## Audited arithmetic supplement

[Prime-based Toeplitz observers and compensated Fejér windows](docs/ARITHMETIC_SUPPLEMENT.md). The two arithmetic pilots and their independent AI-assisted audit provide finite interval-certified examples without assuming RH, an explicit negative control for uncompensated truncation, and a Fejér positivity criterion equivalent to RH. Positivity at unbounded window scales is not established. The quartet detection bound is conditional on a positive background, and the fitted exponent is not a matching lower-bound theorem. No new proof of RH is claimed.

## Local dyadic prime criterion and finite certificates (v0.1.7)

[Read the new mathematical supplement](docs/FEJER_DYADIC.md) and [reproduce the integer certificates](reproduction/fejer_dyadic/README.md). Two independent AI-assisted audits support the equivalence between RH and eventual nonnegativity of the ordinary-prime deficit B(log X) on the moving band X/2<p<2X, including the equivalence for all X>=2. The independently AI-audited general sampling theorem now permits X=n^k for every fixed k>0, not just fourth powers; an eventual lower bound B(k log n)>=-C_epsilon n^(k epsilon) for every epsilon>0 is sufficient. This does not reduce the cost of the individual prime-band sum. An unconditional interval certificate covers [2,758641] and locates its unique minimum at X=3. An independently AI-audited extension using published partial zero verification and explicit bounds covers [2,3.3856×10^20], with integer-bounded constants and no global RH assumption. The square-prime bias is unconditional; its domination of spectral oscillations at unlimited scales is not. Signed-ramp identities and negative controls clarify why a one-sided error bound does not transfer directly to a compact window. No proof of RH is claimed.

The public update contains the original principal scripts and integer JSONs, two verbatim audit reports, summaries of the independent AI-assisted [finite-extension audit](archive/audit-notes/2026-12-03-fejer-extension-audit-summary.md) and [sampling audit](archive/audit-notes/2026-12-03-fejer-sampling-audit-summary.md), and a consolidated proof and provenance ledger. The earlier public archives and paper are unchanged.

## Arithmetic cancellation: Möbius, Selberg and Beurling controls

[Read the mathematical supplement](docs/MOBIUS_CANCELLATION.md). The new results separate exact arithmetic compensation from estimates that would be needed for unbounded scales. They include a smooth dyadic window preserving the right-half-plane zero poles, a centered Möbius identity, obstructions to absolute estimates and separate divisor blocks, cancellation of artificial Mellin poles, and a dilation-compensated kernel. A positive trigonometric test disproves an excessively restrictive proposed threshold for that kernel. Positive continuous and discrete Beurling systems show why formal multiplicative identities, Selberg's identity and unique multiplicative factorization alone are insufficient. Two exact squarefree-parity identities distinguish cancellation that removes zero poles from cancellation that preserves them. These are mathematical reductions and limitations, not a proof of RH. The working manuscript v0.1 and the certified finite triangular range are unchanged.

## Consolidated mathematical notes (v0.3.0)

Three research notes develop the results independently of the original spectral-horizon manuscript:

- [Unilateral rigidity and the relative Weil form](docs/UNILATERAL_RIGIDITY.md): a one-sided logarithmic-derivative budget, confinement of the relative divisor under an O(sqrt(X)) prime deficit, and sufficient rigidity for limsup D_1(X)/sqrt(X)<=7/11, including equality by three integer harmonics. The exact triangular defect detects the off-line transition of a quadratic multiplier with changed conductor. Neither arithmetic coefficient positivity nor relative Weil positivity establishes RH.
- [Positive Beurling models and exact-tail rigidity](docs/BEURLING_MODELS.md): a continuous model with positive prime density, exact eventual continuous integer count and prescribed simple zeros at 3/4±i pi; discretization retaining the right-half-plane divisor and unique factorization; and a rigidity theorem for exact eventual ordinary discrete counting.
- [Cancellation barriers and additive phases](docs/ADDITIVE_PHASES.md): exact rational-frequency decomposition, positive limiting normalized energy on the full common period, and the failure of general large-sieve separation on intervals of length comparable to X. The observed local RMS is not an analytic estimate for the untranslated prime residual.

The underlying results received independent AI-assisted mathematical review. These condensed English presentations are working notes, with bibliographic comparison and human expert review still required. Selected original verification scripts and results are included. No proof of RH or new finite RH certificate is claimed.

## Absolute Weil form and rigidity scope (v0.4.0)

- [Meromorphic scope of unilateral rigidity](docs/MEROMORPHIC_SCOPE.md): the finite-pole subclass is covered by classical degree-one classification and arithmetic positivity; explicit meromorphic controls isolate missing hypotheses. The infinite-pole existence problem and optimality of the critical budget remain open.
- [Support compression and logarithmic energy](docs/WEIL_SUPPORT_ENERGY.md): the compressed arithmetic norm is asymptotic to exp(R/2), one quarter of the scalar mass. The relative energy norm of the compensated operator is o(exp(R/2)), but this does not establish the positivity threshold of the absolute form.
- [Divisibility graphs, transitions and fixed-period profiles](docs/WEIL_TRANSITIONS.md): exact ground-state identity, positive sparse-grid inequalities, variance and coherent-profile limits, and the positive limiting minimum for every fixed period. These restricted test spaces are not dense in the full Weil domain as the widths shrink.

The underlying six studies received independent AI-assisted review. [Audit scope and provenance](docs/WEIL_AUDIT_STATUS.md) and selected verifiers distinguish analytic results from numerical controls. The original working manuscript and finite Fejer certificates are unchanged. None of these results establishes RH or a new general support certificate.

## Scope

This is not a proof of RH. It is not a method for certifying the location of unknown genuine zeros from finitely many moments. The results are conditional where indicated, do not claim uniformity in height, and do not establish an arithmetic, gravitational or physical interpretation. The analytical formulas, interval-certified finite checks and non-certified floating-point experiments are distinguished explicitly. The latest statistical-gap extension is preserved as pending review, not promoted to a theorem in the manuscript. Human expert review and a complete bibliographic-priority search remain necessary.

## Layout

- `paper/`: self-contained working manuscript in LaTeX and compiled PDF.
- `archive/pilots/`: twelve direct original, unchanged mathematical research ZIPs; the latest compensated-window ZIP retains the arithmetic-observer and threshold-removal Julia pilots byte for byte as nested ZIPs.
- `archive/audits/`: twelve original, unchanged independent AI-assisted audit ZIPs. Some archives contain earlier ones recursively for provenance; historical claims and precision errors remain in those originals.
- `archive/audit-notes/`: two verbatim December 3 audit reports and the finite-extension and sampling audit summaries .
- `reproduction/fejer_dyadic/`: original certificate scripts, exact output JSONs and source provenance.
- `reproduction/{rigidity,beurling,additive_phases}/`: original selected Python verifiers and their result JSONs; see the [reproduction guide](docs/REPRODUCE.md).
- `reproduction/{meromorphic_scope,periodic_profiles}/`: selected reproducible controls of the degree-one filters and periodic-profile formulas.
- `docs/`: mathematical notes, claim ledger, reproducibility instructions and open questions.
- `verify.py`: standard-library integrity checks for this snapshot and every original archive's direct manifest. Optional replay of the archived exact quartet test requires SymPy.
- `CITATION.cff`: provisional working-manuscript metadata.

```sh
python verify.py
# optional exact finite check (requires sympy)
python verify.py --replay-rank
cd paper && latexmk -pdf article.tex
```

Research direction: Sergi Garcia Mecinas. Mathematical derivations, computations, drafting and cross-checks assisted by ChatGPT and Claude. Independent AI-assisted audits do not constitute human peer review. No general open-source license is granted; no priority or publication claim is implied. The original spectral manuscript and the later number-theoretic notes have distinct hypotheses and scopes.

## Copyright and reuse

**All rights reserved.** See [LICENSE.md](LICENSE.md) for the rights notice, third-party and legal exceptions, and the absence of a general reuse license. Academic citation is welcome; this is a public research repository, not a grant of open-source rights.

## Separate arithmetic research checkpoint — 8 December 2026

[Zeta transport and prime-window research](https://github.com/sgarcia87/spectral-detection-horizons/tree/983ed170f8b9a5b7e70ccb6ad4e915202c7856d0/research/zeta-prime-windows-2026-12-08) is a limited reopening in an independent branch, not a reversal of the historical negative conclusion. The three conditional transport notes, reviewed Mellin reduction, 65 archived finite prime-coefficient intervals and independent 13-scale numerical window replay are available there. Missing proofs, the unavailable Odlyzko table and unrepeated Arb computation are explicitly distinguished. The unresolved goal is the uniform mean-square arithmetic cancellation estimate; no RH proof, new formal validation or Zenodo update is claimed. The historical manuscript and v0.4.2 stable snapshot are unchanged apart from this index and its checksum.

[Exact finite follow-up](https://github.com/sgarcia87/spectral-detection-horizons/tree/983ed170f8b9a5b7e70ccb6ad4e915202c7856d0/research/zeta-prime-windows-2026-12-08/window-certified): 13 octaves, 1,641,566 integration segments, all integer interval records recomputed, with maximum energy enclosure width below 3.2e-21. First four octaves independently checked using directed Decimal arithmetic. The independent random compensated-density model is an obstruction, not an arithmetic theorem about actual primes. The unbounded mean-square inequality is still open.

### Centered first-band research checkpoint — 8 December 2026

[Latest recovery point and standalone 13-window replay](https://github.com/sgarcia87/spectral-detection-horizons/tree/99912f3963d4037d6f7bb3fd07a4d90536e9f248/research/zeta-prime-windows-2026-12-08/centered-z). The experimental line now distinguishes compensated Mertens blocks, correlation countermodels, first-band small-factor estimates, signed rational-frequency regrouping and a centered Gallagher diagnostic. The finite replay reconstructs the last quantity, not all previous proofs or energies. The private A–D note has favorable AI-assisted review in its limited scope; human review and the analytic G-sector audit remain pending. The Z-sector signed short sums, first band as a whole, fixed blocks and edge are unresolved. No proof of RH, new certified asymptotic estimate, or Zenodo deposit. Private originals and auditor reports remain outside this public repository.

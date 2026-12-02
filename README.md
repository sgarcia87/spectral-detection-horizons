# Finite spectral observability and detection horizons

**Working manuscript v0.1 · repository snapshot v0.1.3 · 2 December 2026 · not peer reviewed**

[Read the paper (PDF)](paper/article.pdf) · [LaTeX source](paper/article.tex) · [Claims and audit status](docs/CLAIMS.md) · [Reproduction guide](docs/REPRODUCE.md)

How many consecutive Toeplitz moments are required to distinguish a positive spectral background from one with an artificially added symmetric off-critical zero quartet? This project studies the radial detection threshold, its dependence on the background spectrum, and asymptotic laws in a discrete model motivated by the Riemann xi-function.

## Main results

For fixed target height γ > 0 and radial deviation δ, let N*(γ,δ) be the smallest matrix dimension at which the positive-background moment matrix plus the quartet update ceases to be positive definite. The background is assumed positive; for the genuine xi-function, RH is an explicit hypothesis. The quartet is artificial, not a purported genuine off-line zero.

- Rank-four update: inertia (2,2,N−4) off the line; positive semidefinite rank two on the line (N ≥ 4).
- Radial threshold: δ² t* → K_N = 1/(2h³M_N), where h = (γ²+1/4)⁻¹ and M_N is a constrained derivative-evaluation maximum.
- Under zeta-type counting and separated-node hypotheses, log K_N = −2N log N + 2N log log N + O_γ(N). The finite-deviation horizon is N* = L/(log L − 2 log log L + O_γ(1)), with L = log(1/|δ|). The proof handles finite δ directly, not by exchanging the two limits.
- The normalized leading constant reduces to the monic norms of a single compact discrete measure. For smooth logarithmic-density models its value is e/4, after dividing the height-dependent constant by sqrt(γ²+1/4). The equispaced control has a different normalization and constant e/2.
- Under RH, the corresponding normalized limsup for the xi background is at most e/4 at a fixed non-atomic target. Equality is proved under the stated extra gap hypothesis, not under RH alone.
- Smooth models with doubled or extremely close simple nodes give e/8 even with the same leading counting law. Thus density and simplicity alone are insufficient in the general class.

## New audited supplement: continuous and fractal spectra

[Read the supplementary result and audit ledger](docs/FRACTAL_SUPPLEMENT.md), covering continuous/power-weight laws, gap and hard-edge regimes, balanced Julia, Cantor intrinsic scaling and moving-target crossover. The original paper v0.1 is unchanged. The weighted Julia endpoint law for strictly positive stationary Markov and Bernoulli measures has now received its independent AI-assisted audit. The orbit-following extension (Theorem P) to arbitrary periodic Julia targets with strictly positive stationary Markov weights is now independently AI-audited, including the Green–Christoffel comparison and the finite-offset horizon order. Theorem R supplies the continuous periodic radial profile at the balanced positive endpoint for c>3+sqrt(3), with exact minimum log-degree period log 2 certified for c=6 and c=20. The classical middle-third Cantor comparison, extension of the profile theorem below that threshold in the audited record, and weighted profiles remain open; see the supplement.

## Scope

This is not a proof of RH. It is not a method for certifying the location of unknown genuine zeros from finitely many moments. The results are conditional where indicated, do not claim uniformity in height, and do not establish an arithmetic, gravitational or physical interpretation. The analytical formulas are distinguished from the numerical experiments, which are not interval-certified. The latest statistical-gap extension is preserved as pending review, not promoted to a theorem in the manuscript. Human expert review and a complete bibliographic-priority search remain necessary.

## Layout

- `paper/`: self-contained working manuscript in LaTeX and compiled PDF.
- `archive/pilots/`: eleven original, unchanged mathematical research ZIPs; the original eight-pilot map is supplemented by Cantor/transition, weighted Julia and periodic/renormalization archives.
- `archive/audits/`: ten original, unchanged independent AI-assisted audit ZIPs. Some archives contain earlier ones recursively for provenance; historical claims and precision errors remain in those originals.
- `docs/`: claim ledger, reproducibility instructions and open questions.
- `verify.py`: standard-library integrity checks for this snapshot and every original archive's direct manifest. Optional replay of the archived exact quartet test requires SymPy.
- `CITATION.cff`: provisional working-manuscript metadata.

```sh
python verify.py
# optional exact finite check (requires sympy)
python verify.py --replay-rank
cd paper && latexmk -pdf article.tex
```

Research direction: Sergi Garcia Mecinas. Mathematical derivations, computations, drafting and cross-checks assisted by ChatGPT and Claude. Independent AI-assisted audits do not constitute human peer review. No license has been selected; no priority or publication claim is implied. The draft keeps earlier AIv1 work on graph zeta functions, homometry and prescribed cosmological models separate.

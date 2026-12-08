# Horizons — zeta and prime-window research checkpoint

8 December 2026 · Research direction: Sergi Garcia Mecinas · AI-assisted research and checks. Separate research branch. The historical RH-directed closure and v0.4.2 manuscript are preserved; this is a limited reopening to investigate a specific arithmetic inequality, **not a proof of RH**.

## Evidence and scope

- [Derivative pairs](1/LEEME.md), [inverse moments and clusters](2/LEEME.md), and [separated subnet with multiplicities](3/LEEME.md): conditional refinements of the hypotheses needed to transfer e/4 to the positive xi background. They do not prove RH or the required actual-zero density/separation condition.
- [Reviewed derivations and reproduction ledger](REVIEW.md): independent analytic review of the above and the compensated prime-coefficient formula, and independent numerical replay of 13 prime-window scales. For clarity distinguish the raw per-octave integral from its log-normalized mean.
- [Finite prime-coefficient evidence](4/README.md): 65 archived Arb intervals, original generation source, and independent numerical comparison for nine orders. The full fourth original ZIP includes a private work note and is retained separately, not deposited verbatim publicly. The first three original ZIPs are in `archives/`.
- [Window data](windows_results.json): 13 independently calculated finite numerical integrals, not interval certificates. The new analytic target is the unbounded mean-square estimate for E(2x)-E(x), where E(x)=theta(x)-x+sqrt(x). Its equivalence to RH is a reduction, not a proof of the estimate.

The 12 original manifest entries and four ZIPs were checked in the source review. This public snapshot has its own manifest. Odlyzko's external table and python-flint were unavailable in that review; do not claim a new certified zero-table or Arb replay. Further claims communicated without proofs (sparse prime indices, filters, imitations, giant-order bounds) are not included as established results. No priority claim, human peer review, or Zenodo change.

## Reproduction

Use a temporary working copy because scripts write results. Python 3, NumPy, mpmath; the original interval generator separately requires python-flint==0.9.0.

```sh
sha256sum -c SHA256SUMS
python replay_controls.py
python replay_coeffs.py
python replay_windows.py
```

All original scripts in `1/`–`3/` retain their original manifest and instructions. Do not silently substitute synthetic zeros for the external table. The original articles' data are not redistributed. The follow-up research objective is the arithmetic cancellation estimate, rather than adding more equivalences without proof.

## Follow-up — exact finite prime-window energy

[Integer interval certificate and density control](window-certified/README.md): all 13 earlier octaves, 1,641,566 segments, widest energy enclosure less than 3.2e-21; all records recomputed exactly. Independent directed-Decimal/trial-division control for the first four octaves and 8,000 rational enclosure checks passed. The log-normalized finite mean is about 0.1966749002613256. An elementary independent Bernoulli model with the compensated density has diverging log-average energy almost surely; this control is not a stochastic assertion about the actual primes. The unbounded arithmetic inequality remains open. This replaces no prior mathematical result or private note.

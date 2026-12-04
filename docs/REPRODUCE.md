# Reproduction guide

## Verify and build

At the repository root run `python verify.py`. It checks the SHA256SUMS of the consolidated tree and all direct original ZIP manifests. Original ZIPs remain byte-identical to the supplied attachments. It does not rerun mathematical proofs, recompute zeros, or certify numerical accuracy. The optional `python verify.py --replay-rank` executes the archived `exact.py` in a temporary directory after verifying integrity and requires SymPy. Read historical scripts before executing; they are research scripts and some write their result files or assume local data paths.

To rebuild the 10-page PDF: `cd paper && latexmk -pdf article.tex` (LaTeX distribution with amsmath, amsthm, geometry, microtype, booktabs, lmodern and hyperref). Alternatively run pdflatex twice. The included PDF was built and its page layout inspected during consolidation.

## Chronological source map

Extract each ZIP into its own temporary directory. Most pilot scripts expect the other members of their own ZIP in the current working directory. Many numerical replays use NumPy, SciPy, mpmath or SymPy; use the standard-library-only verifier first. Do not expect bytewise numerical agreement across different BLAS or floating-point environments. Use `OPENBLAS_NUM_THREADS=1` for the archived numerical protocols. The audit ZIPs with a top-level directory have their manifests and scripts inside that directory.

| Pilot ZIP under archive/pilots (prefix AIv1_Riemann_) | Main local script(s) | Audit ZIP under archive/audits |
|---|---|---|
| nucleo_Gram.zip | verify.py (Cauchy quadratures) | auditoria_riemann_nucleo_gram.zip (independent moments and horizons) |
| horizonte_radial.zip | exact.py, verify.py | auditoria_horizonte_radial.zip |
| horizonte_variacional.zip | verify.py | auditoria_horizonte_variacional.zip (independent LDL, dual certificates) |
| horizonte_segundo_orden.zip | verify.py | auditoria_segundo_orden.zip (port_gpt.py, christoffel.py) |
| constante_limite.zip | verify.py | auditoria_modelos_suaves.zip also audits this intermediate package |
| constante_modelos_suaves.zip | verify.py | auditoria_modelos_suaves.zip (monicas.py) |
| transferencia_constante.zip | verify.py | auditoria_transferencia.zip (raices.py, monicas.py) |
| localizacion_y_separacion.zip | verify.py | pending independent audit |

The original README or LEEME in every ZIP gives derivation, exact run parameters, data and limitations. The historical Stieltjes/Taylor calculations are much slower than finite algebraic smoke tests and should not be run in place over the original results. Some older ZIPs contain nested copies of predecessor ZIPs; the duplication is intentional and keeps their original bytes and SHA manifests. Some historical notes mention unavailable external local files; in particular `ceros3000.py` refers to an external historical control path, so the archived ordinate data are included and the original full recalculation is not guaranteed by this consolidation.

The archived programs that compute high-dimensional Christoffel estimates use a mixture of approximate zero data, quantile tails and quadrature; no rigorous interval certificates are asserted. The new manuscript uses these as numerical illustrations only. Results of the optional exact rank replay do not verify infinite-dimensional results.

## Repository snapshot v0.1.1

The three added original ZIPs are mapped in [FRACTAL_SUPPLEMENT.md](FRACTAL_SUPPLEMENT.md). The root verification procedure is unchanged. The PDF remains the original v0.1.

## Weighted Julia (snapshot v0.1.2)

`archive/pilots/AIv1_Julia_masas_ponderadas.zip` contains Theorem W, `verify.py`, `results.json`, `run.log` and the retained prior ZIPs. Its direct audit is `archive/audits/auditoria_masas_ponderadas.zip`. Extract separately; audit modules `pesos_indep.py`, `coincidencia.py`, `periodo_min.py` import other supplied modules. Read LEEME and scripts first, run in a disposable directory with NumPy/SciPy and single-threaded BLAS as needed. Large degree and discretization calculations may be expensive. The audit's archived pilot replay matches the original JSON and log byte for byte; the current documentation revision checks this fact and manifests rather than re-running every computation.

## Periodic Julia and renormalization (snapshot v0.1.3)

Extract `archive/pilots/AIv1_Julia_periodicos_renormalizacion_matematicas.zip` into a temporary directory. Verify `sha256sum -c SHA256SUMS`, then inspect and run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify_periodic.py` and `python phase_certificate.py`. The second script uses exact integer outward-rounded arithmetic and its original analytic tail bound. The independent ZIP `archive/audits/auditoria_periodicos_renormalizacion.zip` contains LEEME, replay records, `renorm_indep.py`, `perfil_decimal.py`, `esquinas.py`, `ciclo3.py` and helpers, and `rg_fase.py`. Use the archived high-precision methods for the large-c phase values; the ordinary floating-point version is unstable there. Read all notes before executing. The present consolidation verifies manifests, the two archived reproduction JSONs and reruns the original interval certificate; it does not replay every large audit calculation.

## Snapshot v0.1.4: threshold removal and arithmetic observers

Extract the new `archive/pilots/AIv1_Riemann_ventanas_compensadas.zip` to a temporary directory, verify its SHA256SUMS, and inspect its nested `previous/AIv1_Riemann_observador_aritmetico.zip` and that pilot's `previous/AIv1_Julia_renormalizacion_sin_umbral.zip`. These two nested ZIPs are byte-identical to their separate original versions; no extra duplicate direct archive is needed. Verify each nested manifest after extraction. Follow the individual README commands: `certify.py`, `controls_exact.py`, `experiment.py` for Fejér; `verify_primes.py`, `quartet_control.py`, `check_independent.py` for the arithmetic observer; `verify_improved.py`, `amplitude_bounds.py`, `joint_quartet_check.py` for Julia. The new audits are direct ZIPs in `archive/audits/`; read their LEEME for dependencies and independent methods. Some original high-precision scripts require mpmath and were replaced by independent computations in the audits. Do not equate reported reproductions with fresh replays in this consolidation. The seven archived JSON/log pairs checked here match their original files exactly. Verify `SHA256SUMS` with the root verifier as usual.

## Snapshot v0.1.6: dyadic prime criterion and finite extension

The public subset in [reproduction/fejer_dyadic](../reproduction/fejer_dyadic/README.md) contains original principal Python scripts and exact integer JSONs. Use standard Python 3 without -O, and run in a disposable copy. The constant enclosure, band certificate, conditional tail and new symmetric extension are distinct checks; all have now been independently AI-audited. The ramp check is floating-point. Two verbatim audit reports and the latest Fejér audit summary are in archive/audit-notes; source provenance is recorded in SOURCE_ARCHIVES.md. Historical ZIPs remain byte-identical. Do not confuse the root integrity check with a replay, or finite partial-RH verification with a proof of RH.

## Snapshot v0.1.7: general sampling audit

The addition in [Section 8 of the Fejér supplement](FEJER_DYADIC.md) is an analytic equivalence, not a new numerical interval certificate. The independent AI-assisted audit and the byte-identical replay of the associated finite controls are recorded in [the sampling audit summary](../archive/audit-notes/2026-12-03-fejer-sampling-audit-summary.md). The audit summary records the conclusions relevant to the mathematical result. No certificate scripts or historical ZIPs changed.

## Snapshot v0.2.0

The new [arithmetic-cancellation note](MOBIUS_CANCELLATION.md) consolidates the analytic results. It introduces no new numerical interval certificate; the existing Fejér certificate scripts and outputs are unchanged. The additional results are presented as mathematical arguments, not as fresh computational replays of the full underlying research archives.

## Snapshot v0.3.0: consolidated mathematical notes

Three selected original verifiers and their output JSONs are reproduced byte for byte in the directories below. Use Python 3.9+ without -O; work in isolated copies because each script writes results.json. The two standard-library controls and the NumPy control were replayed for this update, with original JSON and stdout matching. An additional independent NumPy/SciPy check of the moment argument was replayed against its original JSON; its numerical result is summarized in the rigidity note. The public selection does not include every original program or independent check.

    cd reproduction/rigidity
    python -I verify.py
    # Compare results.json with the original tracked JSON.

Repeat in reproduction/beurling. For reproduction/additive_phases install NumPy and run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -I verify.py. Floating-point results may vary with environment; finite numerical checks do not replace the analytic arguments. The repository root SHA256SUMS covers the new notes and selected original files. The existing verifier and historical archives are unchanged. The English notes condense the three mathematical topics; they are not a verbatim copy of all earlier working documents.

## Snapshot v0.4.0

The [meromorphic-scope verifier](../reproduction/meromorphic_scope/README.md) and [fixed-period verifier](../reproduction/periodic_profiles/README.md) were freshly replayed. The former reproduced the original output byte for byte; the latter reproduces the original parsed results with a descriptive output key renamed. The source and review archive manifests were checked; see [review scope](WEIL_AUDIT_STATUS.md). The two public scripts and explanatory notes are a selected scientific subset, not the entire computational and review record. Run in isolated copies, as they generate results.json. The root manifest includes the added files, and the original paper, earlier numerical certificates and historical archives remain unchanged.

# Fixed-period profiles: verification

See [the mathematical note](../../docs/WEIL_TRANSITIONS.md).

Use Python 3.10+, NumPy and SciPy; run in a disposable copy:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify.py

The script writes results.json. The exact checks count 2,056 local identities, 2,880 ternary profiles, 100 direct prime-power masks and 2,044 unit-projection checks, totaling 7,080. The numerical portion computes 48 spectra and 60 Rayleigh quotients with the full compressed Weil matrix and compares two quadratures. It is not an interval certificate. The predicted fixed-period limits come from the analytic proof.

Only a descriptive output key and related variable/comment names have been changed from the underlying selected verifier; the mathematical computation is unchanged. The replay produced the same parsed numerical and exact results after accounting for the renamed key. SHA-256 of the current reference JSON: `c8a9b8520387ee15f230778dc78d69be78234dc712505379b5b33cf0da88bde1`. Floating-point output may depend on the environment. The full underlying review suite and original archives are not included in this public selection.

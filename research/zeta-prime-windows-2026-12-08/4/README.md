# Compensated prime coefficients: finite archived certificate

The original `certificar.py` and `intervalos.txt` are retained byte-for-byte, separately from the private work note. Original ZIP SHA-256: `729712819a468212257b005fbe68367ec347e8aae004cdcac6e28a624fe2d8b1`. The original 65 intervals satisfy |Q_n|<1 for n=0..64. This is finite evidence only. Python-FLINT 0.9.0 was not available at the time of this review; the Arb run was not repeated. The original series and Cauchy-tail argument are summarized in REVIEW.md.

To regenerate in a copy: install python-flint==0.9.0, run `python certificar.py > recalculated.txt`, then compare with `intervalos.txt`. The independent numerical check in `../replay_coeffs.py` is not an interval replay.

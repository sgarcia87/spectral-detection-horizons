# Dyadic Fejér certificates — reproducible public subset

See [mathematical supplement](../../docs/FEJER_DYADIC.md) for definitions, proof, assumptions and status. Original Python scripts and certified JSONs below have their exact source hashes. The full source archives are retained separately; their hashes are listed in SOURCE_ARCHIVES.md.

Run in a disposable copy using Python 3 and the standard library only, without -O. Do not use bare python -I: it disables local module imports.

    python certificar_constante.py
    cmp certificado.json constante_original.json
    python certificar_banda.py
    python certificar_cola.py
    python certificar_extension.py
    python comprobar_rampas.py

The first command regenerates the unconditional constant enclosure at scale 10^100. The next three certificates use integer intervals at scale 10^24. The band script certifies [2,758641]; the tail script is conditional on RH; the extension script relies on published partial RH and explicit estimates, not global RH. The symmetric extension has received independent AI-assisted audit, including byte-for-byte replay of the certificate JSON and log. See the [audit summary](../../archive/audit-notes/2026-12-03-fejer-extension-audit-summary.md). The final script is a floating-point identity check only, not a positivity certificate. Compare the three regenerated JSONs with their committed copies. The original source SHA-256 values are in the repository manifest; run python verify.py at the root before replaying. The two original audit reports are in archive/audit-notes; the independent audit scripts, large data and full original ZIPs are not included in this public subset.

This is not a proof of RH. It is a reproducible finite certificate supplement to the unchanged working paper.

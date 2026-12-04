# Reviewed research scope — snapshot v0.4.0

The following source studies received independent AI-assisted mathematical review. These condensed English presentations preserve the central statements, arguments and limitations; they have not themselves undergone human peer review. This table records the provenance of the underlying pilot and review archives by SHA-256. It does not imply that these archives are distributed by this repository.

| Topic | Source SHA-256 | Review SHA-256 |
|---|---|---|
| Meromorphic scope | c755f8a5e1a7cc7a38a3bb2d5609fe98ba05e403c4f84286c310360ebe2d82c8 | bde8dd888dab31045d2431f8c3e33abc79aa12f39928b0ce1140035cca419883 |
| Support compression | c6fef39bac6cc85997e408eeea2b705c2d148aada057aef74f46e48860f41759 | 695b6e8d2949f24d101f2e5c9ea8a83609a171a47e9dd9af827e106865e095bc |
| Energy norm | c61d2ac37b7a816b4964d0a2328c5493740d202ff34f0b9861cd31eb11db2096 | 7a78eea76a247bd3479bbeae5aff2d7a882da187ebfbc4228d35b175bfd31442 |
| Two-note and transition identities | 339d41da87a62b5395587e97c7c8e876dab25e779e40e8b9a83c1fe16b81e7d7 | d7377bc6c7b7566e9b486c482bf3c660899a3ff3a410460b05c712901ea2710d |
| Divisibility graph | 9c4711057fc1f3330353d267ede9f3e7680f08d5c78ecaa470a77f73029e1d76 | d315724e9f65c5b47032145847c834e4fb83e4210f58685d43defc2ff92bf27f |
| Fixed-period profiles | 5f7b69bbd6a7bc33b1f96a9b3cdc804086abc70f63b2745ff70f8288979628bd | e93df01c3b52f11ede7ecc369a564b809fdf2dd2e7a6e441dbf3d5d66b1742c4 |

The source manifests and review archive manifests were checked during consolidation. The selected meromorphic and periodic verifiers were freshly replayed for this update, as documented alongside the scripts. The remaining programs and all independent mutation suites were not freshly replayed in this update. The original source reports distinguish exact rational checks from floating-point spectral and integration diagnostics. The two-note study's independent reviewer did not have mpmath available, and instead recomputed its diagnostics via SciPy and reproduced its rational core. An independent AI check does not establish bibliographic novelty.

Principal results and boundaries: [meromorphic scope](MEROMORPHIC_SCOPE.md), [support and energy](WEIL_SUPPORT_ENERGY.md), [transitions and fixed-period profiles](WEIL_TRANSITIONS.md). No unpublished extensions of these results, communications, or general claims about RH are included.

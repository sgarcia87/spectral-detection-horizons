# Finite spectral detection with bounded observation error: fixed and adaptive plans

**Working supplement, 6 December 2026; snapshot v0.4.1.** Research direction: Sergi Garcia Mecinas. Original finite certificates by Dot, independent AI-assisted audits by Claude, adaptive extension and consolidation by ChatGPT. This is a finite artificial-quartet result, not a result about the existence, location or gaps of genuine zeta zeros. Human peer review and bibliographic priority assessment remain pending.

## 1. Observation model

Add the artificial symmetric quartet at height gamma=1, radial deviation delta, intensity 1, to the uniform circle measure of mass 1. Write y(delta) for its real moments. The null consists of **all finite positive circle measures**, not the prescribed background alone; the mass is unknown. Each hypothesis permits adversarial absolute error at most epsilon in each observed moment. Repeated queries do not require independent errors. For an index set S let d_S be the sup-norm distance of y restricted to S from the projected positive moment cone.

Disjointness of the two error neighborhoods follows from d_S>2epsilon. Conversely a positive measure with error <=2epsilon produces a common report by taking a midpoint. The threshold for explaining a *fixed* observed report is epsilon, not 2epsilon. The projection with index 0 has a closest point because a bounded mass bounds all moments and the circle is compact. Without 0, any finite real moment vector is attainable: use density c+2 sum_{k in S} w_k cos(k theta) relative to uniform circle measure with c>=2 sum |w_k|. The free mass assumption is essential.

For consecutive moments, the supplied exact Toeplitz primal/dual certificates give:

| delta | epsilon=0 | 0.0005 | 0.005 | 0.01 |
|---:|---:|---:|---:|---:|
| .05 | 21 | 21 | 21 | 22 |
| .10 | 12 | 13 | 13 | 14 |
| .20 | 8 | 8 | 8 | 8 |

These are certified minimum dimensions in the artificial model, not asymptotic thresholds for the zeta function. The cone distance dual uses PSD matrices with weighted sum of absolute diagonal-sum coefficients <=1; rational primal and dual witnesses suffice to certify the table. These are classical moment/convex-duality methods.

## 2. Unique fixed plan

At delta=1/10, restrict available orders to 0,...,13. Define the following rational certificate bounds (decimal displays are approximate):

- A=.01451036127952766: error of one positive atomic measure z on the entire prefix 0,...,12.
- B=.00003321606938257123: worst upper error over witnesses for all 495 six-order sets containing 0 and 13.
- C=.013595370031272844: worst upper error over the 791 seven-order competitors containing 0 and 13.
- L=.020329238342463075: lower bound for W={0,1,2,3,10,11,13}; U=.021107502255479416: an upper bound for W.

All certificates use positive rational masses on rational stereographic circle nodes. The separator for W has coefficients (2521059,1125779,-1210211,-452232,1249625,1962520,-1478773) in the corresponding Chebyshev basis. Its nonnegativity on [-1,1] is established by exact Bernstein subdivision into 32 leaves. Therefore its evaluation against any positive measure is nonnegative, and the negative pairing with y divided by its l1 norm yields L.

At epsilon=.01, A,B,C<2epsilon<L. All <=6-order plans overlap: those lacking 0 have a positive extension, those lacking 13 are covered by z, and the remaining plans extend to one of the 495 checked sets. Of the 792 seven-order sets containing 0 and 13 only W separates, and the preceding missing-index argument covers every other seven-order set. Hence the fixed minimum is seven and W is its unique fixed support. This does not claim uniqueness of adaptive strategies or of coefficients of a separating polynomial.

## 3. Adaptive worst-case lower bound (new)

Use the same witnesses to construct a *single transcript* w on all available orders: w_k=(y_k+z_k)/2 for k<=12, w_13=y_13. Its distance to y is A/2. For every set S with at most six distinct indices:

- If 0 is absent, a positive density realizes w restricted to S exactly.
- If 13 is absent, z differs from that transcript by at most A/2.
- Otherwise extend S to one of the 495 six-order sets containing 0 and 13. Its positive witness differs from y by at most B and hence from w by at most A/2+B.

Thus for epsilon>=A/2+B, every sequence of at most six queries admits a common transcript. In the alternative world the adversary replies with w_k whenever order k is asked. For a deterministic adaptive policy, this determines the entire path; a single positive measure compatible with its final set of queries exists by the preceding argument. That measure and allowed errors reproduce the path and the decision in the null world. Repeated queries are covered by returning the same w_k. No policy with guaranteed worst-case at most six queries can distinguish the hypotheses. The result also applies to a guarantee required for every realization of a randomized policy, not to an average error or average query complexity criterion.

When 2epsilon<L, W gives a seven-query upper bound, proving an exact adaptive minimum of seven. At the center the sufficient interval is A/2+B <= epsilon < L/2, approximately [.0072883967,.0101646192), with the exact rational bounds governing endpoints. It is not necessarily maximal. Fixed uniqueness also holds throughout this interval because C<A.

## 4. Certified uniform region

For delta in [.09,.11], put rho=1/2+delta+i, q=rho/(rho-1), a=1/[2rho(1-rho)]. Then |q|,|q^-1|<=1.1, |q'|,|(q^-1)'|<=1, |a|<=1/2, |a'|<=1, by the explicit fractions (a is half the sum of the two reciprocals). Differentiating the real quartet moment increment 2 Re[a(q^k+q^-k)], for k<=14, gives a uniform absolute bound 4*1.1^14+28*1.1^13<128, also valid at k=0.

For |delta-.1|<=r let h=128r. Distance to the fixed cone is 1-Lipschitz in the sup norm, and every error to a fixed witness changes by at most h. Use the same prefix witness z and the new y(delta) in the common transcript. The three sufficient inequalities are

    epsilon >= A/2+B+3h/2     (adaptive lower bound)
    2epsilon >= max(A,C)+h    (fixed rival overlap)
    2epsilon < L-h           (winner separation)

For r=10^-6, the verifier checks these inequalities simultaneously for

    delta in [.099999,.100001], epsilon in [.0075,.0101].

This extends the earlier certified fixed-plan uniqueness box [.009,.0101] in epsilon and adds the adaptive lower bound throughout. No maximality of the box is asserted.

If order 14 is available at the center, two queries suffice: {0,14}. Its exact distance is (y_14-y_0)/2, approximately .0248661525263, by |z_14|<=z_0 and attainment with z_0=z_14=(y_0+y_14)/2. A single query cannot distinguish (positive y_0, free mass at positive orders). Thus the minimum is two at epsilon=.01.

## 5. Reproduction and audit status

Run with Python assertions enabled, NumPy and SciPy installed:

    OPENBLAS_NUM_THREADS=1 python reproduction/finite_observation/verify.py --generate

The generator proposes nonnegative atomic witnesses via linear programming on 481 rational stereographic nodes. The verifier reconstructs moments from the four partial fractions, computes Chebyshev moments by rational recurrence, checks every weight, and verifies positivity of the separator and every decision inequality with fractions. LP tolerances do not certify anything. The program was tested both on the archived 1,287 witnesses and fresh generated witnesses; the output matched byte for byte on the tested environment. Regeneration may differ across SciPy/HiGHS versions; the exact inequalities must still pass. The original witness JSON and the complete privately supplied research ZIPs remain archived by the researcher and are not redistributed here. Without --generate, the program expects certificates.json from the accompanying private reproducibility bundle. No SciPy dependency is needed for checking that file.

The six incoming ZIPs (five Horizons packages and an earlier theta deposit snapshot) passed 116 direct/inner manifest entries including duplicates. The original 52 rational error certificates and 12-entry table were reproduced exactly; the independent precision route and its six mutations were also rerun. The 495-plan and 792-plan exact verifiers, the original five mutations, and the archived localization pilot output were reproduced. The new checker rejected five further certificate mutations. The complete independent numerical replay of the second audit exceeded the session time limit; its supplied audit report is not represented as a newly completed reproduction.

The localization and sparse-pruning notes propose a bound O(m^3 log m) for displaced smooth quantile models before pruning and after the specified o(m) deletions. They are retained as conditional working arguments pending independent mathematical review, not promoted to core theorems here. The equispaced model's 4/pi^2 limit and its finite numerical pilot do not determine the constant for genuine zeta zeros. The exceptional-small-gap hypothesis for genuine zeros remains open in this research. The original paper v0.1, earlier arithmetic supplements, license and deposit history are unchanged. This finite observation supplement does not reopen the unsuccessful RH-directed proof route.

Source provenance: Horizontes_pruebas_reproducibles.zip, auditoria_horizontes_precision.zip, Horizontes_contra_auditoria.zip, auditoria_horizontes_contra.zip, Horizontes_unicidad_y_margen.zip (all dated 6 December 2026); the archived study associated with DOI 10.5281/zenodo.24896179 is the preceding model reference in the supplied notes. No new deposit or DOI is claimed. No bibliographic priority claim is made for the adaptive argument.

# Independent AI-assisted audit of general Fejér sampling

3 December 2026. English summary of the Fejér portion of Claude's audit h23, not a verbatim report or human peer review.

Private source: `AIv1_Fejer_muestreo_general_2026-12-03.zip`, SHA-256 `4abc33a5ed9e0cc7325ceeea4a1913f9dde027234a19fc5a32f7935e90ed8270`, four direct manifest entries. Private audit: `auditoria_muestreo_general.zip`, SHA-256 `48e61b2cbfda415a3a4c51c3192c5bb3426f70f9c5bdcfb1f4f57490e52ebfd7`, five direct manifest entries. Both manifests and CRC checks were verified. The original constants script and the independent audit script were rerun in disposable directories; their original logs, and the audit JSON, matched byte for byte. The constants and algebraic duality portions of the combined audit are outside this public supplement.

The auditor reviewed the unconditional explicit formula, convergence of the spectral series, Hölder estimate, sampling-gap bound, continuation of the Laplace transform, cancellation of its real pole at 1/2, absence of zeros of the window multiplier in Re z>0, and application of Landau's lemma. The general sampling theorem is accepted without a gap. The auditor further observed that the weaker bound B(k log n)>=-C_epsilon n^(k epsilon) for every epsilon>0 is sufficient. The expanded proof is included in Section 8.

The illustrative control Z(R)=exp(R/4) cos(gamma R), gamma=14.134725141734693, can be positive at every sample spaced by 2 pi/gamma while taking arbitrarily large negative values between them. The finite comparison is not a zeta counterexample. It clarifies why an arbitrary sparse sequence is not covered; it does not prove that exponential density is necessary in every conceivable sampling theorem. No improvement in the cost of summing an individual prime band follows.

The certified triangular range remains 2<=X<=338560000000000000000. The arithmetic bound at unbounded scales is still unresolved. The separate smooth-window Möbius proposal was not part of this audit and is not published here. The original manuscript v0.1 and earlier public certificates are unchanged.

# Auditoría de `AIv1_Fejer_certificado_2026-12-03.zip` (h17)

3 de diciembre de 2026. Auditoría independiente hecha por Claude para Sergi Garcia Mecinas. El código es propio y no reutiliza los scripts de GPT. El paquete se trató como no confiable: se copió a directorios aislados y se ejecutó con `python3 -I`. No es revisión por pares, no hay Lean y no se reivindica novedad.

## 1. Veredicto

**Integridad y reproducción** (`reproduccion.log`)

- Los 13 SHA256 están bien.
- `auditoria/` contiene mi ZIP de h16 (a61b3f32…) y `original/` contiene el paquete h16 (23ba13d8…).
- Los tres scripts regeneran los JSON y los logs **idénticos byte a byte**. La constante original (`certificar_constante.py` del piloto) también es idéntica.
- Aviso práctico: con `python3 -I` a secas fallan los imports locales (`certificar_banda` e `interval_base`), porque `-I` no añade el directorio del script al path. Se resolvió con `sys.path.insert(0,'.')`. El README debería indicarlo.

**Afirmaciones comprobadas por otra vía** (`indep/comprobaciones.py`, todas con asserts)

| Afirmación del README | Comprobación propia | Resultado |
|---|---|---|
| Mínimo en X=3, déficit en [0.1286501906617991983167**74**, …**801**] | Forma cerrada con `Decimal` a 60 dígitos: 0.128650190661799198317**303**… | ✓ dentro |
| 208513 piezas: 97980 crecientes, 110393 decrecientes, 140 por curvatura | Barrido propio en coma flotante con la misma clasificación | ✓ las mismas cifras exactas |
| Cota ≥ 0.16408775224904358 en el resto de piezas | El mínimo del resto está en X=2: B(log 2)=0.164087752249043580… | ✓ la cota es el valor exacto en X=2, no una holgura |
| Margen de la cola 3.7904e-6 en y=871 | c=0.06559536, m de la constante certificada | ✓ y=871 es el primer entero con cota positiva; el margen es muy ajustado, como dice el README |
| Q(log 2) certificado en [0.0635555562, 0.0635556159] | Fórmula explícita de Weil (camino distinto: término arquimediano en forma integral): Q=I/2=0.06355558604 | ✓ dentro; m=h²/2−2Q=0.1131153 |
| Identidad de transferencia, átomos √2, −2, 1/√2 y momentos ∫dμ=∫t dμ=0, ∫t log t dμ=A | Implementación propia con V exacta por sumas prefijas y Gauss-Legendre por tramos | ✓ error relativo ~1e-13 con a_n=log p, con Λ y con una sucesión aleatoria; también B=−X^(−1/2)∫E dμ |
| Observación X=n^k: error subexponencial solo para k≤4 | n^(k/2−2) log n = R·e^(R(1/2−2/k)) | ✓ trivial |

**Matiz sobre la descomposición.** Sea Z = Σ_ρ X^(ρ−1/2) T̂(ρ−1/2), con T̂(z)=(2cosh(zh)−2)/z². La fórmula explícita directa da

    B(log X) = Z + Triv + S₂ + S≥3,   Triv = Σ_k X^(−2k−1/2) T̂(2k+1/2) > 0.

- Lo he comprobado con 2469 ceros propios hasta T=3000; N(T)=2468.6 por Riemann–von Mangoldt, así que no falta ninguno.
- El residuo máximo es 1.5e-4, compatible con el truncamiento (cota 6e-3).
- La identidad de GPT, con −A e^(−R/2) − Δ²K, reparte los mismos términos de otro modo. No es un error.
- Con esta forma el término −A/y no aparece. Bajo RH, la cola con Schoenfeld valdría ya desde y=852 en lugar de 871. La mejora es menor.

Las demás afirmaciones (equivalencia RH ⇔ (B) para X≥2; liminf=m bajo RH+LI; obstrucción del signo de μ) son correctas. La frase sobre h>log 2 y la función entera no se ha comprobado, y no afecta al certificado.

## 2. Generalización de la obstrucción: lema del signo mixto

Sea W cualquier ventana, de cualquier signo, con soporte compacto en (0,∞). Sea F=tW y μ=F''. Entonces

    ∫dμ = F'(∞) − F'(0⁺) = 0,      ∫t dμ = [tF' − F] = 0.

Por tanto μ tiene ambos signos salvo que W≡0.

Consecuencia: ninguna cota unilateral de E se transfiere a una cota unilateral de Σ a_n W(n/X), sea cual sea la ventana compacta. No es un defecto de la ventana de Fejér. Para concluir B≥0 siempre hace falta controlar E por arriba en el soporte de μ⁺ y por abajo en el de μ⁻.

Encaja con cómo funciona la reducción externa: el camino válido es «cota unilateral de rampas ⇒ RH ⇒ (B)», no una transferencia directa. Las ilustraciones numéricas están en `comprobaciones.json`, en `lema_signo_mixto`.

## 3. Avance por otro camino: (B) incondicional hasta X ≈ 1.86·10¹⁹

GPT certifica [2, 758641] tamizando todos los primos de la banda [X/2, 2X] y usa RH más allá. Aquí la idea es la contraria: la fórmula explícita sustituye los primos de la banda por los ceros. Así solo quedan los primos cerca de √X, a través de S₂.

1. **S₂.** S₂ = h²/2 − ∫(θ(u)−u) dg(u). Por tanto S₂ ≥ h²/2 − 2h·M(y)/y, con y=√X y M(y)=max|θ(u)−u| en [y/√2, √2y].
   - θ se calcula con una criba propia hasta 6.1·10⁹: 283 984 956 primos, controlados contra π(10⁶), π(10⁷), π(10⁸), π(10⁹) y π(2³²), todos exactos.
   - Los máximos se toman por bloques de razón 2^(1/1024), con una holgura absoluta de 0.2 por redondeo.
2. **Ceros bajos.** Platt–Trudgian (Bull. LMS 53, 2021) prueban que todo cero con 0<γ≤3·10¹² está en la recta. Cada uno contribuye 2cos(γR)h(γ) ≥ −2h(γ), con h(γ)=(2−2cos γh)/γ² ≥ 0.
3. **Constante.** Por la fórmula de Weil, Σ_ρ T̂(ρ−1/2) = I = h²/2 − m, una identidad incondicional. El valor de m sale del certificado de intervalos de GPT, reproducido y contrastado en el punto 1.
4. **Ceros altos.** Para |γ|>H se usa |X^(ρ−1/2) T̂| ≤ √X·(2cosh(h/2)+2)/γ². Además Σ_{γ>H} γ⁻² ≤ (log H+1)/(πH), por la cota explícita de N(T) de Hasanalizade–Shen–Wong (2022).

Resultado (`indep/extension_incondicional.py`):

    B(log X) ≥ m − 2h·M(y)/y − (y+1)·E_H,   E_H = 2.60·10⁻¹¹,

positivo en cada bloque para y ∈ [870.6, 4.313·10⁹], es decir **758 000 ≲ X ≤ 1.86·10¹⁹**.

- El margen mínimo es 9.3·10⁻⁴, al final del rango, y lo limita el término de ceros altos.
- En la zona baja, el mínimo es 0.0050 en y≈996, por el pico de u−θ(u) en u=1423. En y=871 es 0.027, frente a 3.8·10⁻⁶ con Schoenfeld.
- Unido al certificado finito de GPT: **B(log X)>0 para todo 2 ≤ X ≤ 1.86·10¹⁹ sin suponer RH**. RH solo hace falta más allá.
- Subproducto: θ(u)<u en todo [600, 6.1·10⁹], y sup (u−θ(u))/√u = 2.0528, alcanzado en u→1423⁻.

Estado y límites:

- El método es estándar. Verificaciones parciales de RH dan rangos finitos explícitos; por ejemplo, Johnston (Ramanujan J., arXiv 2109.02249) lo hace para cotas tipo Schoenfeld. No hay novedad en el método.
- No dice nada sobre RH: el alcance crece como H², donde H es la altura verificada.
- No está en aritmética de intervalos. La criba usa logaritmos y sumas en coma flotante, con holgura 0.2 frente a un error estimado ≪ 0.1. Las constantes también están en coma flotante, con márgenes ≥ 9·10⁻⁴.
- Depende de dos teoremas publicados (Platt–Trudgian y la cota de N(T)) y de la fórmula explícita clásica, que aquí se comprueba numéricamente. Para un certificado de primer nivel convendría rehacer la criba en enteros con log encerrados, como hace `certificar_banda.py`.

## 4. Archivos y reproducción

- `reproduccion.log`: hashes y comparación byte a byte con el paquete.
- `constante_original.json`: copia del archivo de GPT (hash en su SHA256SUMS). Lo leen los scripts de abajo.
- `indep/comprobaciones.py` → `.json` y `.log`: tabla del punto 1, fórmula explícita con ceros, transferencia y lema. Tarda unos 8 s. Necesita numpy y scipy, y usa `zeta_em.py` (ceros por la Z de Hardy, de mis auditorías anteriores).
- `indep/theta_criba.py 6.1e9` → `theta_bloques.npz`, `theta_criba.json` y `.log`. Tarda unos 80 s.
- `indep/extension_incondicional.py` → `.json` y `.log`: el punto 3.

Ejecutar dentro de `indep/` con `python3 -I <script>`. `SHA256SUMS` cubre todos los archivos.

## Fuentes

- Platt, Trudgian, *The Riemann hypothesis is true up to 3·10¹²*, Bull. London Math. Soc. 53 (2021) 792–797, arXiv 2004.09765.
- Hasanalizade, Shen, Wong, *Counting zeros of the Riemann zeta function*, J. Number Theory (2022), arXiv 2107.06506: |N(T) − (T/2π)log(T/2πe)| ≤ 0.1038 log T + 0.2573 log log T + 9.3675 para T≥e.
- Johnston, *Improving bounds on prime counting functions by partial verification of the Riemann hypothesis*, arXiv 2109.02249.
- Schoenfeld, Math. Comp. 30 (1976), citado por GPT; no hace falta en el rango incondicional.

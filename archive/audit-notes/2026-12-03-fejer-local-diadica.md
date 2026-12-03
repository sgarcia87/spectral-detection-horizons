# Auditoría: AIv1_Fejer_local_diadica (3 de diciembre de 2026)

La nota de GPT reduce el criterio de Fejér a t = 0, lo que da Q(R) = R·D_R(0), la función Ψ de Suzuki. Con la reducción de Landau obtiene un criterio local de razón 2:

> RH ⇔ para todo X grande, Σ_{X/2<p<2X} log p/√p · (log 2 − |log(p/X)|) ≤ (6√2 − 8)·√X.

Como pieza nueva, el margen h²/2 que aportan los cuadrados de primos, y además una discretización en X = n⁴.

## 0. Integridad y reproducción

- `SHA256SUMS`: los 9 ficheros dan OK. `interval_base.py` es idéntico byte a byte al del piloto de ventanas compensadas.
- `certificar_constante.py` y `comprobar_identidades.py`, ejecutados aislados, dan `certificado.json`, `contrastes.json` y sus dos logs **idénticos byte a byte**.

## 1. Comprobaciones independientes (`fejer_local.py`)

Todo con implementación propia: criba propia, ζ por Euler–Maclaurin, 2469 ceros propios hasta T = 3000 por la Z de Hardy, y la D_R de mi auditoría anterior.

| Comprobación | Resultado |
|---|---|
| Q(R) = 8(cosh(R/2)−1) + CR + K(R) − S(R) frente a R·D_R(0), con R entre 0,5 y 12 | Coinciden hasta 10⁻¹² |
| Q(R) frente a la serie espectral Σ_γ (1 − cos Rγ)/γ² | Coinciden hasta ~10⁻⁶ (5·10⁻⁵ en R = h, por la cola) |
| Coincidencia con la Ψ de Suzuki (arXiv 2206.03682, JLMS 2023) | Confirmada: es la misma función. La nota lo reconoce bien |
| Σ 1/a_k² = (π² + 8G)/4 | Correcta |
| Laplace: ∫Q e^(−zR) dR = F(½+z)/z² | z = 3: 0,0151877737 frente a 0,0151877698. z = 2: 0,0229585737 frente a 0,0229585679 |
| Q(log 2) | 0,0635555860, dentro del intervalo certificado [0,06355556; 0,06355562] |
| Margen h²/2 − 2Q(h) | 0,1131153 |
| Déficit B(R) para X entre 16 y 10⁸ (criba propia hasta 2·10⁸, 6000 puntos) | Mínimo 0,1874 (X ≈ 3,2·10⁵), máximo 0,471 |
| B frente a su reconstrucción espectral, Δ²Q por ceros más S₂, S≥3, Δ²K y A e^(−R/2) aritméticos | Coinciden hasta 1,2·10⁻⁴ |
| S₂ en X = 10⁸ | 0,2391, frente al límite h²/2 = 0,2402 |
| Control ficticio de §4 | La fórmula y la cuadratura coinciden hasta 10⁻⁹–10⁻⁷ |

**Revisión de las pruebas.** No encuentro errores en:

- la transformada de B y la cancelación del polo en z = ½ (A = M_h(½));
- que M_h no se anule en Re z > 0;
- el lema de Landau con cotas subexponenciales;
- el límite de los cuadrados por el TNP, sin RH;
- la cota de S≥3;
- la cota espectral condicional;
- la interpolación en n⁴: la bisagra central da el error ℓ/4, y la cuerda de A e^(R/2) da A e^(v/2)ℓ²/32.

Una precisión: con la hipótesis de independencia lineal de los ceros (LI), el liminf de B es **exactamente** h²/2 − 2Q(h), y no solo una cota.

## 2. Avance propio 1: versión explícita, RH ⇒ (B) para todo X ≥ 2 (`explicito.py`)

Bajo RH se usa la cota de Schoenfeld (1976): |θ(x) − x| < √x log²x/(8π) para x ≥ 599. Con y = √X:

    B(R) ≥ [h²/2 − 2Q(h)] − 0,0656 · log²(√2·y)/√y − A/y.

Esta cota es válida para todo y ≥ 848 por cuatro razones:

- S≥3 ≥ 0;
- Δ²K ≤ 0, porque K es cóncava;
- |Δ²Q| ≤ 2Q(h) bajo RH, para todo R ≥ h, no solo asintóticamente;
- |S₂ − h²/2| ≤ (2h/y)·máx|θ − x|, porque la variación total del peso de los cuadrados es 2h.

Resultados:

- La cota explícita es positiva a partir de **X₀ = 871² = 758 641**.
- Mínimo exacto de B en [2, X₀], por tramos (208 513 tramos: entre rupturas P es afín y B convexa, con mínimo cerrado): **0,1287, en X = 3**.

Por tanto, **bajo RH, la desigualdad (B) vale para todo X ≥ 2**. La parte [2, X₀] es un cálculo en coma flotante, con un margen de 0,13 frente a errores de 10⁻¹². Hacerlo riguroso con aritmética de intervalos es sencillo.

## 3. Avance propio 2: la familia de criterios en h

La reducción vale para cualquier anchura de banda h. El margen m(h) = h²/2 − 2Q(h) es incondicional y calculable sin ceros:

- m(h) > 0 a partir de **h₀ ≈ 0,4044**;
- en h = log 2 el margen relativo es m/A = 0,233;
- el margen relativo es máximo hacia **h ≈ 1,75**, con m/A = 0,449: casi el doble, con una banda X/5,75 < p < 5,75X.

## 4. Contexto bibliográfico decisivo

- **Prueba Lean de RH y GRH.** La página de M. Rubinstein (Waterloo) sobre la prueba Alpöge–Claude, anunciada el 20/11/2026, informa de lo siguiente:
  - el código Lean de RH y GRH para L de Dirichlet pasó todas las comprobaciones de máquina, con varios núcleos independientes y comprobaciones de Sutherland y otros;
  - las exposiciones humanas siguen incompletas;
  - la propia página no declara la prueba correcta.

  Su método reduce RH a una cota **unilateral de una suma sobre primos** (inertes en un cuerpo cuadrático imaginario), muy cerca en espíritu del objetivo (B) de esta nota. Si se acepta esa prueba, (B) es un teorema para todo X ≥ 2 (§2), y la línea AIv1 de RH cambia de naturaleza: de «intentar RH» a explicar, hacer explícito y entender con aritmética elemental.
- **Suzuki, Ψ.** Confirmado.
- **Danesh, arXiv 2611.10726.** No lo localicé en mi búsqueda; sin verificar.

## 5. Veredicto

No encuentro errores. El teorema local diádico, (A) ⇔ (B) ⇔ (C) ⇔ (D) ⇔ (E), está bien demostrado. Es una reformulación local, con margen explícito, de criterios conocidos (Landau, Suzuki); la nota no reivindica prioridad.

Objetivos que propongo:

1. Certificar con intervalos el mínimo de B en [2, X₀]. Así «RH ⇒ (B) para todo X ≥ 2» queda totalmente riguroso, y, con la prueba Lean, incondicional.
2. Comparar el objetivo (B) con la reducción unilateral de Alpöge–Claude.
3. No invertir más en «demostrar (B) desde cero» sin leer antes esa reducción.

## Fuentes

- [Rubinstein, página sobre la prueba Alpöge–Claude](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
- [Suzuki, Aspects of the screw function (arXiv 2206.03682)](https://arxiv.org/abs/2206.03682)
- L. Schoenfeld, Sharper bounds for the Chebyshev functions θ(x) and ψ(x) II, Math. Comp. 30 (1976).

## Ficheros

- **Scripts propios:** `fejer_local.py`, `explicito.py`, más los auxiliares `zeta_em.py` y `vc_indep.py`.
- **Resultados:** `*.json` y `*.log`.
- **Reproducción:** `reproduccion/`.

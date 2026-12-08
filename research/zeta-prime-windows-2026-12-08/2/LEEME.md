# Horizontes × ζ — detección de grupos de ceros mediante momentos inversos

**Reducción analítica, no estimación nueva demostrada para ζ a todas las alturas.** El resultado dice qué desigualdad de análisis complejo bastaría para extender el modelo. No se presupone que los ceros sean simples en el lema. No es una demostración de RH ni se ha establecido prioridad bibliográfica.

## Lema de detección de un grupo

Sea T≥4, τ∈[T,2T], 0<η≤1/16 y sean r ceros en la línea crítica con ordenadas en [τ,τ+η], contados con su multiplicidad. Define el momento no normalizado

`I_p(T,η)=∫_(T/2)^(3T) |ζ(1/2+η+iv)|^(−p) dv`, p>0.

En el disco de radio 1/4 alrededor de s₀=1/2+iτ, divide ζ por el producto de los r factores s−ρ. La función resultante es holomorfa, también para ceros múltiples. En la frontera las distancias son al menos 1/4−η≥3/16. La identidad elemental ζ(s)=s/(s−1)−s∫₁^∞{x}x^(−s−1)dx da |ζ(s)|≤8τ≤16T allí. El máximo módulo transfiere la cota del cociente al interior. Cada factor tiene módulo ≤3η en s=1/2+η+iv, v∈[τ−η,τ+η]. Por tanto

`|ζ|≤16T(16η)^r` en ese intervalo, y
`I_p(T,η)≥2·16^(−p(r+1))·T^(−p)·η^(1−rp)`.

El caso r=2 cubre tanto dos ceros distintos muy cercanos como un cero múltiple en la línea. No convierte un cero no crítico en un cero crítico.

## Qué cota permitiría cerrar la separación

Supón una cota `I_p(T,η)≪T^A η^(−β)` en η=T^(−B), uniforme para T grande. Si β<rp−1 y B(rp−1−β)>A+p, la cota inferior del lema da una contradicción. El caso r=2 impone simplicidad eventual en la línea y separación >T^(−B) para los ceros consecutivos allí. Bajo RH global y las demás premisas del trabajo, esa separación polinómica basta para la [condición local de Horizontes](https://github.com/sgarcia87/spectral-detection-horizons/blob/main/docs/LOCAL_COMPRESSION.md): cada pérdida logarítmica es O(log T) y cada ventana suma O(log²m).

**Mejora condicional usando Lindelöf:** sobre el círculo de radio 1/log T, |ζ|≪_ε T^ε por Lindelöf a la derecha de la línea (con extensión uniforme por Phragmén–Lindelöf) y a la izquierda por la ecuación funcional y Stirling (el factor t^(1/2−σ) es O(1) en esta franja). RH implica Lindelöf. Para η≤1/(4 log T) el mismo cociente da
`I_p≳_(ε,p,r) T^(−pε) η^(1−rp) (log T)^(−rp)`.
Así basta B(rp−1−β)>A, con margen estricto para absorber ε y los logaritmos. Ejemplo estrictamente hipotético: con p=2, β=1 y una cota O_ε(T^(1+ε)/η) en η=T^(−B), basta B>1/2 bajo Lindelöf. No se afirma que dicha cota esté probada.

Esto da una forma de detectar posibles grupos sin pedir de entrada que todos los ceros sean simples. No demuestra el límite e/4 sin las premisas adicionales, ni una prueba de RH.

## Por qué las estimaciones publicadas no cierran esta vía

[Bui y Florea](https://arxiv.org/abs/2302.07226) y [Bui, Florea y Heycock](https://arxiv.org/html/2610.27591v1) estudian momentos de ζ desplazados; el segundo usa la convención p=2k y normaliza dividiendo por T. Las cotas del Teorema 1.3, p>1, aún se aplican para desplazamientos de tipo logarítmico, no para η=T^(−B). El rango importa: incluso bajo Lindelöf, la aportación mínima garantizada de un solo par a escala logarítmica no fuerza que falle una cota global del orden T por factores logarítmicos. El lema identifica la escala que falta, no una falla en esas estimaciones. Véase [Gonek, On Negative Moments of the Riemann Zeta-Function](https://www.cambridge.org/core/journals/mathematika/article/abs/on-negative-moments-of-the-riemann-zetafunction/A50B73CFFFFE52D5BFC98F467117282E) como antecedente de la conexión entre multiplicidad y momentos inversos.

## Comprobaciones

- Para p=2 y f(z)=z^r, la integral sobre v∈[−η,η] en Re(z)=η es exactamente η^(1−2r)·∫_(−1)^1(1+u²)^(−r)du. Mitad de desplazamiento: factor dos para un cero simple y ocho para uno doble. Se reproduce numéricamente con dos fórmulas cerradas.
- Se localizan los cinco huecos más pequeños de los primeros 100.000 ceros del archivo de [Odlyzko](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/). A nueve puntos por intervalo, la cota elemental queda holgadamente por encima de las evaluaciones de |ζ|. Son evaluaciones de control, no integrales certificadas ni muestras que prueben el comportamiento asintótico.
- El archivo de origen es zeros6.gz; no se redistribuye. Python 3 con mpmath:

      sha256sum -c SHA256SUMS
      curl -fL 'https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz' -o zeros6.gz
      python3 -B control.py zeros6.gz > repeticion.json

No se modificaron GitHub ni Zenodo.

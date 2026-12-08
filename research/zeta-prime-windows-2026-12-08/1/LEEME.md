# Horizontes × ζ: puente por la derivada y las parejas excepcionales

**Resultado analítico condicionado:** una cota local sobre los recíprocos de las derivadas en parejas consecutivas implica la hipótesis de transporte del trabajo de Horizontes. No se demuestra la cota para todas las alturas; no se demuestra RH ni se cambia el repositorio. La prueba es una reducción por Taylor y comparación de huecos; no se reclama prioridad bibliográfica.

## Lema de los dos extremos

Sean ρ_j=1/2+it_j y ρ_(j+1)=1/2+it_(j+1) dos ceros distintos, con t_j≥1. Escribe Δ=t_(j+1)−t_j. Taylor con resto integral desde **cada** extremo da

`max(|ζ'(ρ_j)|,|ζ'(ρ_(j+1))|) ≤ Δ·sup_{t_j≤v≤t_(j+1)}|ζ''(1/2+iv)|/2`.

En efecto, para h=iΔ, 0=ζ(ρ_j+h)−ζ(ρ_j)=h ζ'(ρ_j)+h²∫₀¹(1−u)ζ''(ρ_j+uh)du; al invertir los extremos se obtiene la otra cota. Para dar una constante explícita, la sumación parcial elemental da ζ(s)=s/(s−1)−sI(s), I(s)=∫₁^∞{x}x^(−s−1)dx. Diferenciar es legítimo en Re(s)>0 por dominación local. En Re(s)=1/2, |I'|≤4, |I''|≤16 y |2/(s−1)³|≤2 para Im(s)≥1. Así |ζ''(1/2+iv)|≤16v+18. Véanse las [representaciones de Euler–Maclaurin del NIST](https://dlmf.nist.gov/25.2#iii).

## Criterio suficiente para transferir e/4

Adóptense las hipótesis de base de [Horizontes: compresión local](https://github.com/sgarcia87/spectral-detection-horizons/blob/main/docs/LOCAL_COMPRESSION.md): fondo de ζ sobre la recta, desplazamiento acotado respecto de los cuantiles suaves, ordenadas finalmente distintas, objetivo fijo no atómico, y la escala de índices J(m)=O(m³ log m) con la constante que exige dicho transporte. No se presupone que todo esto se haya probado para ζ.

Sea a_j=log⁺(1/|ζ'(ρ_j)|), con +∞ para derivada cero. En los huecos Δ≤1, el cambio de variable x(t)=(t²+1/4)⁻¹ tiene |x'| comparable a t⁻³ en el intervalo del cero y en la vecindad de su cuantil. El hueco suave en t es O(1), de modo que la pérdida logarítmica compacta L_j=log⁺(X_j/Y_j) satisface `L_j ≤ O(log t_j)+min(a_j,a_(j+1))`. Para Δ>1 se usa solo la primera unidad de longitud del hueco para obtener L_j=O(1) sin necesitar la derivada. En las ventanas del teorema hay O(log m) huecos y t_j es polinómico en m, por lo que la parte O(log t_j) cuesta O(log²m)=o(m).

Basta, por tanto, con una cota uniforme `sup_I ∑_(j∈I) min(a_j,a_(j+1)) = o(m)`, en las mismas ventanas del teorema. **Un extremo con derivada controlada basta para proteger un hueco.** El conjunto crítico lo forman las parejas de excepciones consecutivas, no todos los puntos excepcionales. Una excepción aislada no añade pérdida por encima del umbral de su vecino.

Dos consecuencias:
1. Una cota polinómica para algún momento inverso de orden p>0, `∑_(T< t_j≤2T) |ζ'(ρ_j)|^(−p) ≪ T^A`, tomada sobre un subconjunto que contiene al menos un extremo de cada pareja consecutiva a partir de cierta altura, basta: en cada hueco pequeño ese extremo da a_j=O(log T) y el coste local es O(log²m). No hace falta sumar sobre todos los ceros si se demuestra la cobertura por parejas. Un momento de este tipo sobre **todos** los ceros simples también basta, pero es una premisa más fuerte.
2. Para umbral h≥0, en una ventana de w huecos, si E huecos tienen **ambos** extremos con a>h, y a_j≤B en la ventana (o min(a_j,a_(j+1))≤B), la suma de mínimos es ≤wh+E·max(0,B−h). Se permiten parejas excepcionales si se controla su coste total. La mera densidad global del conjunto bueno no controla ni E en cada ventana ni la magnitud de las excepciones. En particular, los momentos sobre subconjuntos de [Bui, Florea y Milinovich](https://doi.org/10.1112/blms.13092) no aportan por sí solos la cobertura requerida. No se debe confundir estimar el momento truncado con haber resuelto esta condición.

Si aparecen ordenadas repetidas en la cola, el transporte estricto no se aplica tal como está; no se elimina esa dificultad mediante la convención a_j=+∞. Para ceros fuera de la línea la deducción como cota de huecos verticales del fondo ξ tampoco está demostrada. Un límite e/4 bajo estas premisas seguiría siendo un resultado sobre detección, no una prueba de RH.

## Control reproducible

Los primeros 160 ceros de la [tabla de Odlyzko](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/) se usan solo como comprobación numérica. Para 159 pares se evalúan ζ' a dos precisiones sobre las ordenadas publicadas (no se recalculan ni certifican los ceros). Los cocientes de Taylor verificados quedan por debajo de 0,00225 respecto de la cota elemental; es una cota deliberadamente holgada. Entre las 16 derivadas de menor módulo de esa muestra hay 5 parejas que son consecutivas en la lista, y como máximo 4 en una ventana de 17 huecos. Es una ilustración del objeto a acotar, no evidencia asintótica ni contraste de momentos negativos. Además se comprueba la desigualdad de umbral en 500 controles enteros y que 16 excepciones aisladas dan presión cero frente a 150.000 si las mismas excepciones son contiguas (escala artificial).

    sha256sum -c SHA256SUMS
    curl -fL 'https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz' -o zeros6.gz
    python3 -B comprobar.py zeros6.gz

Requiere mpmath; el programa comprueba la huella de la tabla (no redistribuida). Las notas son de trabajo y no han pasado arbitraje humano.

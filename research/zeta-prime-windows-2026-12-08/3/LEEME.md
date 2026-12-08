# Horizontes × ζ — subred separada y tolerancia a huecos microscópicos

**Resultado condicional de estabilidad.** La nueva condición permite incluso infinitos ceros múltiples si la pérdida local es suficientemente pequeña. No está demostrada para ζ y no prueba RH.

## Teorema de capacidad

Sean q_j los cuantiles suaves del artículo de [Horizontes](https://github.com/sgarcia87/spectral-detection-horizons/blob/main/paper/article.tex). Para una secuencia no decreciente t_j=q_j+O(1), contamos multiplicidades. Supóngase su estimación de conteo N(t)=t/(2π)(log(t/(2π))−1)+7/8+O(log t). Para A>0 fijo, se marca el extremo derecho t_j de cada hueco diminuto: t_j−t_(j−1)<(1+t_j)^(−A). Sean b_h los puntos marcados (contados con multiplicidad) en [h,h+1) y β=limsup b_h/log h para h entero. Bajo las premisas de transferencia del artículo, para c_m=(2m/log m) H_m^(1/(4m)) se tiene

`(e/4)·max(0,1−2πβ) ≤ liminf c_m ≤ limsup c_m ≤ e/4`.

En particular, si b_h=o(log h) uniformemente en la cola de las celdas, el límite vale e/4 aunque se permitan infinitos huecos cero en la lista original. El paso a la constante de detección de ξ, a objetivo fijo no atómico, usa la relación en el artículo y su premisa de fondo positivo (RH global para el ξ genuino).

### Demostración

1. **Separar sin estimar cada hueco.** Elimina todos los marcados. Para dos puntos retenidos consecutivos s<s', el hueco original inmediatamente anterior a s' era ≥(1+s')^(−A). Así el hueco entre retenidos también lo es, incluso si se cruzan bordes de celdas. La regla es global y las multiplicidades repetidas no pasan.
2. **Recuperar densidad mediante capacidad local.** Fija 0<d<1−2πβ y celdas [a,a+H) con H entero fijo. El conteo original por celda es (H/(2π))log a + O(log a), con coeficiente del error principal independiente de H al fijar H y dejar a→∞. Se excluyen a lo sumo H(β+ε)log a+o_H(log a). Por otra parte la demanda de puntos q_k/d en la celda es (dH/(2π))log a+O_H(1). Elige primero ε pequeño y luego H suficientemente grande para que el margen de densidad supere la constante del error de conteo. Todas las celdas suficientemente altas tienen capacidad. Seleccionar en orden la cantidad de demanda de cada celda produce una subsecuencia s_k=q_k/d+O(1); reindexar tras el inicio truncado cambia q_k solo en O(1). Su separación es al menos una potencia inversa del índice, pues s_k tiene crecimiento polinómico.
3. **Comparar normas, sin pagar una penalización por cada exclusión.** Para s_k ya altos define ŝ_k por ŝ_k²+1/4=d²(s_k²+1/4). Entonces ŝ_k=q_k+O(1), conserva separación polinómica porque el cambio tiene derivada comparable a d, y el teorema bilateral de transferencia del artículo da e/4 a su medida compacta. El reescalado x_s=d² x_ŝ, con masa igual a x, multiplica H_m por d^(4m+2), por lo que la constante de s es d·e/4. Como la medida de s es una submedida de la original, su norma mónica mínima es menor o igual en todo grado. Dejar d↑1−2πβ da la cota inferior. La [transferencia unilateral](https://github.com/sgarcia87/spectral-detection-horizons/blob/main/paper/article.tex) da la superior aun con multiplicidades.

No se necesita un cupo global o(n/log n) de eliminaciones ni controlar por separado el tamaño de los huecos excluidos. Lo que ahora sí se exige es una capacidad uniforme por tramos de altura; una media de densidad no da esa capacidad. La fórmula Riemann–von Mangoldt con error O(log t) basta para el conteo del paso 2, no para el recuento de huecos diminutos. Véase [Trudgian](https://arxiv.org/abs/1208.5846).

### Controles analíticos

- Duplicar el siguiente punto de cada índice cuadrado de la red suave deja t_j=q_j+O(1). La distancia en altura entre cuadrados sucesivos crece, de modo que como máximo hay un duplicado por celda unitaria suficientemente alta. β=0. El criterio aplica aunque el transporte directo con todos los huecos no se pueda usar.
- Tomar cada cuantil par dos veces da β=1/(4π) y constante e/8, como en el modelo doblado del artículo. La cota inferior de este criterio alcanza e/8 en el control. Por tanto no se puede ignorar que los puntos perdidos representen una fracción positiva en todas las celdas.

## Control reproducible finito

Sobre los [2.001.052 ceros de Odlyzko](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/) se ejecuta la construcción en 4.419 celdas completas de anchura 256, con densidad objetivo 0,95. Todos los bloques pasan, incluso elevando el filtro de sensibilidad a 0,5/log(t/(2π)), que descarta 926 aristas en la lista total. El control de duplicados en cuadrados descarta 1.413 aristas y conserva capacidad en todos los bloques. Los duplicados densos fallan en los 4.419 bloques a densidad 0,95 y los pasan a densidad 0,49. Esto comprueba el procedimiento, no una cota sobre ζ a toda altura. La densidad objetivo del catálogo es un coeficiente de la ley suave, no la fracción exacta conservada en cada celda finita. No se subió nada a GitHub ni Zenodo.

    sha256sum -c SHA256SUMS
    curl -fL 'https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz' -o zeros6.gz
    python3 -B comprobar.py zeros6.gz > repeticion.json

Python 3 con SciPy y NumPy. El archivo público de entrada no se redistribuye; se comprueba su SHA-256. Este trabajo no ha pasado arbitraje humano ni pretende prioridad bibliográfica.

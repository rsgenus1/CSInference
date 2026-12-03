# C03 · Dos pivotes para muestras normales pequeñas

## Resumen

La pregunta decide qué se estandariza. En una muestra independiente de una misma población normal, la suma de cuadrados residuales informa sobre la dispersión. Al dividir el error de la media por una escala estimada aparece una t de Student. Mantenga visibles las unidades de $S$ y $S^2$.

$$
U=\frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1},\qquad T=\frac{\bar X-\mu}{S/\sqrt n}\sim t_{n-1}.
$$

## Preguntas para conducir la clase

**¿Dónde se pierde un grado de libertad?** Al sustraer la media muestral los residuos suman cero. Elegidos $n-1$ residuos, el último queda determinado.

**¿Por qué aparece t si los datos son normales?** El denominador $S$ también varía. Bajo normalidad, la media y la varianza muestral son independientes. La normal estandarizada dividida por la raíz de una ji-cuadrado independiente por grado de libertad da la t.

**¿Qué significa el percentil 95 de una ji-cuadrado?** Bajo el modelo, el 95 % del área queda a la izquierda. Marque primero la cola pedida. Los cuantiles de estas notas se indexan por área izquierda; Walpole también usa notación de cola derecha.

## Tres ejercicios resueltos

### 1. Residuos y unidades

Cuatro errores de reloj valen 2, 4, 4 y 6 microsegundos. Calcule la media, los residuos y la varianza muestral.

**Solución.** La media es 4; los residuos son $-2,0,0,2$. La suma de cuadrados es 8, luego $s^2=8/3$ microsegundos cuadrados. Dividir por cuatro correspondería a otro estadístico.

*Referencia del método:* §§ 8.2 y 8.5, pp. 227–229 y 243–244.

### 2. ¿Es inusual la dispersión?

En seis reinicios normales independientes se obtiene $s^2=6$ ms². Si la varianza del modelo es 2 ms², compare el pivote con el percentil 95 de $\chi^2_5$, igual a 11,070.

**Solución.** $u=5(6)/2=15$. Supera 11,070: una dispersión al menos tan grande cae en una cola superior de probabilidad menor al 5 % bajo ese modelo.

*Referencia del método:* § 8.5, pp. 243–245.

### 3. Una calibración propuesta

En seis lecturas normales independientes, $\bar x=52$, $s=\sqrt6$ y se propone $\mu=50$ en las mismas unidades. ¿Queda el estadístico dentro del 95 % central? Use $t_{0,975;5}=2{,}571$.

**Solución.** El error estándar estimado es $\sqrt6/\sqrt6=1$, por lo que $t=2$. Como $-2{,}571<2<2{,}571$, la calibración es compatible con este criterio. La comparación se hace en la escala del estadístico.

*Referencia del método:* § 8.6, pp. 246–250.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

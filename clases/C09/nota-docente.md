# C09 · De una pregunta a una regla de rechazo

## Resumen

Una alerta necesita una dirección y un riesgo de falsa alarma acordados antes de medir. Para detectar un aumento de fallos, use $H_0:p\le p_0$ frente a $H_1:p>p_0$. Con ensayos Bernoulli independientes, la cola superior es creciente en $p$; la frontera $p_0$ es el caso más desfavorable de la hipótesis nula.

$$
K\sim\mathrm{Bin}(n,p),\qquad \text{valor }p=\Pr_{p_0}(K\ge k_{\rm obs}).
$$

## Preguntas para conducir la clase

**¿Por qué entra el resultado observado en la suma?** La evidencia se calibra con resultados al menos tan extremos como el observado. En un modelo discreto, excluir el término observado puede alterar la decisión.

**¿Qué diferencia hay entre nivel y valor p?** El nivel es el máximo riesgo de falsa alarma que se admite al diseñar la regla. El valor p se calcula después de observar los datos. Cambiar el nivel no modifica el valor p del registro.

**¿Un valor p de 0,03 significa que hay 3 % de probabilidad de que la nula sea cierta?** El cálculo supone la nula y evalúa qué tan extremo sería el dato bajo ese modelo. Una probabilidad posterior para la hipótesis requeriría especificar información adicional sobre el parámetro.

## Tres ejercicios resueltos

### 1. Calibrar una regla entera

Un sistema admite una tasa de fallos de hasta $0{,}10$. Se hacen 12 ensayos independientes. En la frontera, las colas desde 3 y 4 fallos valen 0,1109 y 0,0256. Halle el menor corte superior válido al nivel de 5 %.

**Solución.** Se rechaza desde cuatro fallos. Con tres se supera el nivel admitido. El tamaño efectivo es aproximadamente 0,0256 en la frontera y menor para $p<0{,}10$. El salto se debe a que $K$ es entero.

*Referencia del método:* § 10.2, pp. 321–327.

### 2. Una observación más extrema

En ese ensayo aparecen cinco fallos. Calcule el valor p unilateral y decida al 1 %. ¿Cómo se redacta el resultado si la regla había fijado ese nivel?

**Solución.** Sumar $\sum_{j=5}^{12}\binom{12}{j}0{,}1^j0{,}9^{12-j}=0{,}00433$. Se activa la alerta al 1 %. Bajo la tasa límite, observar al menos cinco fallos sucede en alrededor del 0,43 % de las tandas.

*Referencia del método:* § 10.3, pp. 331–334.

### 3. Cuatro oportunidades de alertar

En cuatro tandas independientes se usa el corte de cuatro fallos por tanda. Si $p=0{,}10$, ¿cuál es la probabilidad de al menos una falsa alerta en el conjunto?

**Solución.** La probabilidad de ninguna es $(1-0{,}0256375)^4$. Por complemento, la de alguna es $0{,}0987$. Si se prometió un riesgo del 5 % para la campaña entera, habría que recalibrar la regla conjunta.

*Referencia del método:* § 10.2, pp. 323–327.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

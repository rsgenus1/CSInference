# C02 · La distribución de una media

## Resumen

Repita mentalmente el benchmark de C02. Una ejecución produce un tiempo; un lote de $n$ ejecuciones produce una media. La distribución muestral describe los valores posibles de esa media antes de medir. Bajo independencia, promediar conserva el centro y reduce la dispersión.

$$
E(\bar X)=\mu,\qquad \operatorname{EE}(\bar X)=\sigma/\sqrt n.
$$

## Preguntas para conducir la clase

**¿Puede una media tomar un valor imposible para una ejecución?** Sí. Si los únicos tiempos posibles son 2 y 6 s, el par $(2,6)$ produce una media de 4 s. Pida especificar la variable antes de calcular cualquier probabilidad.

**¿Cómo entra la independencia en la fórmula?** Permite sumar las varianzas al calcular la varianza de la suma. Copiar un mismo tiempo en diez filas deja la media idéntica al dato original.

**¿Cuándo podemos usar la normal?** Con observaciones normales independientes, la media es normal para todo $n$. Con datos independientes e idénticamente distribuidos de varianza finita y positiva, el TLC da una aproximación asintótica. Eventos muy raros pueden exigir lotes grandes.

## Tres ejercicios resueltos

### 1. Enumerar las medias

Cada consulta independiente dura 1 o 5 ms con probabilidades iguales. Construya la distribución de la media de dos consultas y calcule $P(\bar X>3)$.

**Solución.** Los cuatro pares ordenados son equiprobables. Sus medias son $1,3,3,5$ ms; las probabilidades respectivas de los tres valores distintos son $1/4,1/2,1/4$. Solo el par $(5,5)$ supera 3 ms, de modo que la probabilidad pedida es $1/4$.

*Referencia del método:* § 8.3, pp. 232–233.

### 2. Un umbral para dos variables

Los tiempos independientes son normales con media 40 ms y desviación 6 ms. Compare la probabilidad de superar 43 ms en una ejecución y en la media de nueve.

**Solución.** Para una ejecución, $z=(43-40)/6=0{,}5$ y la cola vale $0{,}3085$. Para la media, el error estándar es $6/3=2$ ms, $z=1{,}5$ y la cola vale $0{,}0668$.

*Referencia del método:* § 8.4, ejemplo 8.4, p. 234.

### 3. Una demora rara

El 2 % de las peticiones tarda 101 ms y las demás tardan 1 ms. En diez peticiones independientes, ¿cuál es la probabilidad exacta de que la media valga 1 ms? ¿Qué sugiere para una aproximación continua?

**Solución.** Solo ocurre si todas son rápidas: $0{,}98^{10}=0{,}8171$. Más del 81 % de la masa se concentra en un solo valor. Para este evento puntual conviene calcular la probabilidad con el modelo discreto.

*Referencia del método:* § 8.4, pp. 233–235 y 241.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

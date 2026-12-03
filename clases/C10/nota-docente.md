# C10 · Diseñar una prueba capaz de detectar un cambio

## Resumen

Primero fije cuánto deterioro importa y cuánto cuesta una falsa alarma. Para tiempos normales independientes con $\sigma$ conocida, se elige una regla de cola superior en la frontera $\mu_0$. La potencia se calcula con el mismo umbral, pero bajo una media alternativa concreta $\mu_0+\delta$.

$$
c=\mu_0+z_{1-\alpha}\frac{\sigma}{\sqrt n},\qquad \pi(\mu_0+\delta)=\Phi\!\left(\frac{\delta\sqrt n}{\sigma}-z_{1-\alpha}\right).
$$

## Preguntas para conducir la clase

**¿De qué depende el error de tipo II?** Depende de la media alternativa. Es más probable pasar por alto un deterioro pequeño que uno grande. Pida siempre que se nombre la magnitud del cambio junto a la potencia.

**¿Por qué se mantiene el corte al calcular potencia?** La decisión se toma con una sola regla. La falsa alarma y la potencia son áreas a la derecha de ese mismo corte en dos distribuciones distintas de la media.

**¿Qué hacer cuando la desviación proviene del propio ensayo?** Para datos normales independientes, sustituirla por $S$ conduce a una t con $n-1$ grados de libertad en la frontera nula. Una desviación anticipada de un piloto sirve para planificar; la potencia exacta de la prueba t usa una t no central.

## Tres ejercicios resueltos

### 1. Un registro frente al límite

Se contrasta $H_0:\mu\le50$ ms frente a $\mu>50$. Para 25 mediciones normales independientes, $\sigma=10$ ms y $\bar x=53{,}6$ ms. Decida al 5 %.

**Solución.** El error estándar es 2 ms, $z=(53{,}6-50)/2=1{,}8$ y la cola superior es $0{,}0359$. Se rechaza la nula. El aumento observado es de 3,6 ms sobre el límite.

*Referencia del método:* §§ 10.3–10.4, pp. 331–339.

### 2. ¿Cuándo se escapará una degradación?

En ese diseño, si la media real es 54 ms, ¿con qué probabilidad se activará la alarma? Use $z_{0,95}=1{,}645$.

**Solución.** El corte es $50+1{,}645(2)=53{,}29$ ms. En la alternativa, la potencia es $1-\Phi((53{,}29-54)/2)=0{,}639$. La probabilidad de pasar por alto el deterioro de 4 ms es aproximadamente 0,361.

*Referencia del método:* §§ 10.2 y 10.6, pp. 323–327 y 349–351.

### 3. Dar presupuesto al ensayo

Mantenga $\sigma=10$ ms y nivel unilateral de 5 %. Calcule el menor $n$ que da 90 % de potencia ante un aumento de 4 ms. Use $z_{0,90}=1{,}282$.

**Solución.** Se requiere $n\ge[(1{,}645+1{,}282)10/4]^2=53{,}55$ aproximadamente. Redondear hacia arriba da 54 ejecuciones independientes. Redondear hacia abajo incumpliría el objetivo.

*Referencia del método:* § 10.6, ejemplo 10.7, p. 351.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

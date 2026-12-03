# C12 · Comparar tasas y comunicar el efecto

## Resumen

Una tasa frente a un límite se puede contrastar con la binomial exacta. Al comparar dos grupos independientes bajo $H_0:p_A=p_B$, el modelo postula una tasa común y permite estimarla combinando conteos. Antes de declarar que conviene un despliegue, informe también la magnitud compatible con los datos.

$$
\widetilde p=\frac{k_A+k_B}{n_A+n_B},\qquad Z=\frac{\widehat p_A-\widehat p_B}{\sqrt{\widetilde p(1-\widetilde p)(1/n_A+1/n_B)}}.
$$

## Preguntas para conducir la clase

**¿Por qué elegir la binomial exacta al estudiar fallos raros?** En la frontera nula puede haber muy pocos fallos esperados. Una aproximación continua puede distorsionar la cola discreta precisamente donde se decide si activar la alerta.

**¿Por qué combinar tasas para la prueba y separarlas para el intervalo de C08?** La hipótesis nula de igualdad impone un mismo $p$. Para estimar libremente $p_A-p_B$ se permite una tasa por grupo y se calcula el error estándar con ambas estimaciones.

**¿Una caída de 12 % a 8 % es una reducción de 4 %?** La caída absoluta es de cuatro puntos porcentuales. En relación con la tasa inicial, la reducción es $4/12$, es decir, 33,3 %. Conviene preguntar primero qué denominador quiere el lector.

## Tres ejercicios resueltos

### 1. Vigilar un límite contractual

En 60 solicitudes independientes hay cuatro fallos. Para $H_0:p\le0{,}02$ frente a $p>0{,}02$, calcule el valor p exacto y decida al 5 %.

**Solución.** En la frontera, $K\sim\mathrm{Bin}(60,0{,}02)$. Por complemento, $P(K\ge4)=1-\sum_{j=0}^{3}\binom{60}{j}0{,}02^j0{,}98^{60-j}=0{,}0322$. Se rechaza la nula. Solo se esperan 1,2 fallos en la frontera, lo que favorece la cuenta exacta.

*Referencia del método:* § 10.8, pp. 361–362.

### 2. Dos configuraciones

En grupos independientes de 400 consultas, A registra 48 fallos y B, 32. Contraste bilateralmente $p_A=p_B$ al 5 %.

**Solución.** $\widetilde p=80/800=0{,}10$. El error estándar bajo igualdad es $\sqrt{0{,}1(0{,}9)(2/400)}=0{,}02121$. Con la orientación A menos B, $z=0{,}04/0{,}02121=1{,}886$ y el valor p es 0,0593. Falta evidencia al nivel fijado para declarar una diferencia.

*Referencia del método:* § 10.9, ejemplo 10.11, pp. 364–365.

### 3. El informe para operaciones

Con los mismos datos, estime la reducción absoluta al cambiar de A a B. Construya un intervalo normal del 95 % y decida si respalda un ahorro mínimo de dos puntos porcentuales.

**Solución.** La estimación es 4 puntos. Usando tasas separadas, el margen es $1{,}96\sqrt{[0{,}12(0{,}88)+0{,}08(0{,}92)]/400}=0{,}0415$. El intervalo va de −0,15 a 8,15 puntos. Admite una pequeña desventaja y reducciones menores que dos puntos; la magnitud mínima exigida queda sin establecer.

*Referencia del método:* §§ 9.11 y 10.9, pp. 300–302 y 363–365.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

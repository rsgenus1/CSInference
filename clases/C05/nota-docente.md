# C05 · Elegir entre dos estimadores

## Resumen

Para estimar la tasa de aciertos de una caché hay dos preguntas: ¿dónde se centra la regla al repetir el muestreo y cuánto varía? El error cuadrático medio (ECM) combina ambas. La comparación depende del valor real del parámetro y del costo que asignamos a equivocarnos.

$$
\operatorname{ECM}_p(T)=E_p[(T-p)^2]=\operatorname{Var}_p(T)+[E_p(T)-p]^2.
$$

## Preguntas para conducir la clase

**¿Por qué calcular una esperanza si ya tenemos una cifra?** Una estimación describe el registro disponible. La esperanza resume lo que produciría la misma regla en muchos registros nuevos bajo un mismo valor de $p$.

**¿Conviene siempre la regla menos variable?** Una regla que devuelve siempre $1/2$ tiene varianza cero. Cuando $p=0{,}1$, se equivoca en $0{,}4$ en todas las repeticiones. Esto motiva incorporar el sesgo al cuadrado.

**¿Qué distingue insesgadez de consistencia?** La insesgadez se refiere a la esperanza a tamaño fijo. La consistencia pregunta si, al crecer la muestra, la probabilidad de cometer un error mayor que cualquier tolerancia dada tiende a cero.

## Tres ejercicios resueltos

### 1. Un dato frente a todo el registro

Para $n$ aciertos o fallos independientes Bernoulli de parámetro $p$, compare $T=X_1$ con $A=\bar X$. ¿Son insesgados? ¿Cuál es más preciso para $n>1$ y $0<p<1$?

**Solución.** Ambos tienen esperanza $p$. Sus varianzas son $p(1-p)$ y $p(1-p)/n$, respectivamente. Al usar las $n$ consultas, $A$ reduce la varianza por un factor $n$ y conserva el centro.

*Referencia del método:* § 9.3, pp. 266–268.

### 2. El precio de suavizar

En dos consultas sea $K$ el número de aciertos. Compare $A=K/2$ y $B=(K+1)/4$ bajo pérdida cuadrática para $p=1/2$ y para $p=0$.

**Solución.** Para $p=1/2$ ambas reglas son insesgadas. Como $\operatorname{Var}(K)=1/2$, sus ECM son $(1/2)/4=1/8$ y $(1/2)/16=1/32$. Para $p=0$ siempre se tiene $K=0$; los ECM pasan a ser 0 y $(1/4)^2=1/16$. Cambia la regla preferible.

*Referencia del método:* § 9.3, pp. 266–268.

### 3. Una regla que aprende con el tamaño

Sea $B_n=(K+1)/(n+2)$, con $K\sim\mathrm{Bin}(n,p)$. Demuestre consistencia usando la ley de los grandes números.

**Solución.** Escriba $B_n=[n/(n+2)](K/n)+1/(n+2)$. El primer peso tiende a uno, $K/n$ converge en probabilidad a $p$ y el término final tiende a cero. Luego $B_n$ converge en probabilidad a $p$, aunque para $p\ne1/2$ tenga sesgo a tamaño finito.

*Referencia del método:* §§ 8.4 y 9.3, pp. 233–235 y 266–268.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

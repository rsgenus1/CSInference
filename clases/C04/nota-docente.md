# C04 · La orientación de un cociente de varianzas

## Resumen

Para comparar la estabilidad de dos implementaciones hay que fijar primero qué grupo va en el numerador. Con dos muestras normales independientes, el cociente de varianzas muestrales, dividido por el cociente poblacional, tiene distribución F. Cada grupo aporta su propio número de grados de libertad.

$$
\frac{S_A^2/S_B^2}{\sigma_A^2/\sigma_B^2}\sim F_{n_A-1,n_B-1}.
$$

## Preguntas para conducir la clase

**¿Qué significa que la desviación de A duplique la de B?** En esa muestra, la varianza de A cuadruplica la de B. Haga escribir primero las unidades; al dividir dos varianzas medidas en la misma escala, las unidades se cancelan.

**¿Qué cambia al poner B arriba?** Se invierte la razón, se intercambian los grados de libertad y la cola superior pasa a inferior. El mismo suceso físico debe producir la misma decisión.

**¿Cuándo sería improcedente usar esta F exacta?** Si ambos programas corren sobre los mismos archivos, los dos conjuntos pueden estar correlacionados. Valores atípicos o fuerte asimetría también comprometen la referencia normal que da origen a F.

## Tres ejercicios resueltos

### 1. Formar el pivote

Dos grupos normales independientes dan $n_A=8$, $n_B=12$, $s_A=4$ y $s_B=2$ ms. Calcule el pivote si el cociente poblacional propuesto es 2.

**Solución.** El cociente muestral es $16/4=4$. El pivote vale $4/2=2$ y se compara con $F_{7,11}$. Si se propusiera igualdad, el pivote observado sería 4.

*Referencia del método:* § 8.7, pp. 251–253.

### 2. Leer el mismo corte al revés

Bajo igualdad, se activa una alerta si $S_A^2/S_B^2>3{,}0123$, percentil 95 de $F_{7,11}$. Escriba la regla equivalente usando B/A y aplíquela al cociente A/B de 4.

**Solución.** La regla equivalente es $S_B^2/S_A^2<1/3{,}0123=0{,}3320$, cola inferior de $F_{11,7}$. El valor observado es $1/4=0{,}25$. Ambas reglas activan la alerta.

*Referencia del método:* § 8.7, p. 252.

### 3. ¿Qué razones siguen siendo compatibles?

Con los mismos datos, los cuantiles izquierdos 0,025 y 0,975 de $F_{7,11}$ son 0,21234 y 3,75864. Obtenga un intervalo bilateral del 95 % para $\sigma_A^2/\sigma_B^2$.

**Solución.** Al despejar la razón poblacional se invierten los cuantiles: $[4/3{,}75864,\;4/0{,}21234]=[1{,}06;\,18{,}84]$. El intervalo admite aumentos muy distintos de variabilidad, aunque su límite inferior excede uno.

*Referencia del método:* § 9.13, ejemplo 9.19, p. 306.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

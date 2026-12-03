# C11 · Contrastar rapidez y estabilidad

## Resumen

La elección de prueba empieza preguntando qué cambió y cómo se midió. Welch compara medias de grupos independientes con varianzas posiblemente distintas. Una t sobre diferencias compara dos versiones probadas en las mismas entradas. Una F contrasta varianzas de grupos normales independientes. Declare la alternativa antes de elegir una cola.

$$
t_{\rm Welch}=\frac{\bar x_A-\bar x_B}{\sqrt{s_A^2/n_A+s_B^2/n_B}},\qquad t_{\rm par}=\frac{\bar d}{s_D/\sqrt n}\quad (H_0:\Delta=0).
$$

## Preguntas para conducir la clase

**¿Debemos probar igualdad de varianzas antes de usar Welch?** Welch permite que las varianzas difieran. Una prueba F tiene un propósito propio cuando la estabilidad es la pregunta de ingeniería; su valor p no necesita decidir el procedimiento de medias.

**¿Qué distribución requiere normalidad en una t pareada pequeña?** La distribución de las diferencias entre las dos mediciones de cada par. Los pares deben ser independientes entre sí. Grafique y revise las diferencias por archivo.

**¿Un contraste sin rechazo establece equivalencia?** Puede haber efectos de importancia práctica aún compatibles con los datos. Para hablar de equivalencia se fija un margen técnico y se verifica si la incertidumbre cabe dentro de él mediante un procedimiento adecuado.

## Tres ejercicios resueltos

### 1. Dos servidores independientes

A tiene $n_A=9$, media 21 y $s_A=3$ ms. B tiene $n_B=16$, media 18 y $s_B=4$ ms. Grupos normales independientes. Contraste igualdad de medias bilateralmente al 5 % con Welch, $\nu\approx20{,}87$.

**Solución.** El error estándar es $\sqrt{9/9+16/16}=\sqrt2$. Así $t=3/\sqrt2=2{,}121$ y el valor p bilateral es 0,0460. Se rechaza igualdad; A tarda en promedio 3 ms más en la muestra.

*Referencia del método:* § 10.5, pp. 342–347.

### 2. Los mismos archivos

Para cinco archivos, las diferencias A menos B son 1, 2, 3, 4 y 5 ms. Suponga diferencias normales independientes. Contraste media de diferencias cero al 5 % bilateral.

**Solución.** $\bar d=3$, $s_D^2=2{,}5$ y $t=3/\sqrt{2{,}5/5}=4{,}243$, con 4 grados de libertad. El valor p es 0,0132. Hay evidencia de un mayor tiempo medio con A. La unidad independiente es el archivo.

*Referencia del método:* § 10.5, pp. 346–349.

### 3. Una pregunta sobre estabilidad

En dos muestras normales independientes, $n_A=8$, $n_B=12$, $s_A=4$ y $s_B=2$ ms. Antes de medir se decidió detectar mayor varianza en A. Calcule la regla y decida al 5 %.

**Solución.** Para $H_0:\sigma_A^2\le\sigma_B^2$, el corte superior en la frontera es $F_{0,95;7,11}=3{,}012$. El estadístico $16/4=4$ lo supera, con cola 0,0203. El parámetro contrastado es la razón de varianzas; la rapidez media queda como pregunta aparte.

*Referencia del método:* § 10.10, ejemplo 10.13, p. 368.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

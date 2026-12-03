# C08 · El diseño determina el intervalo de una diferencia

## Resumen

Antes de hacer cuentas, fije la dirección del efecto y pregunte cuál es la unidad independiente. Dos tiempos en el mismo archivo forman un par. Con archivos distintos en cada grupo, la incertidumbre combina las dos varianzas. Informe el intervalo en ms o en puntos porcentuales, según el parámetro.

$$
\operatorname{EE}_{\rm par}=\frac{s_D}{\sqrt n},\qquad \operatorname{EE}_{\rm ind}=\sqrt{\frac{s_A^2}{n_A}+\frac{s_B^2}{n_B}}.
$$

## Preguntas para conducir la clase

**¿Por qué la pareja tiene que ser real?** Un archivo difícil puede enlentecer las dos versiones. Restar sus tiempos conserva la comparación dentro de ese archivo. Emparejar filas por su posición en dos listas sin vínculo físico inventa una dependencia.

**¿Se puede recuperar el intervalo pareado a partir de dos desviaciones?** Falta la covarianza entre los tiempos pareados, pues $s_D^2=s_A^2+s_B^2-2s_{AB}$. Guarde identificadores y mediciones individuales.

**¿Cómo se invierte el sentido de una diferencia?** Si el intervalo para A menos B es $[L,U]$, el de B menos A es $[-U,-L]$. Traduzca el signo al contexto: menos tiempo o menos fallos puede ser una mejoría.

## Tres ejercicios resueltos

### 1. Un archivo, una diferencia

En cinco archivos independientes, las diferencias A menos B son 1, 2, 3, 4 y 5 ms. Bajo normalidad de las diferencias, calcule el intervalo del 95 % con $t_{0,975;4}=2{,}776$.

**Solución.** $\bar d=3$ ms y $s_D^2=(4+1+0+1+4)/4=2{,}5$ ms². El margen es $2{,}776\sqrt{2{,}5/5}=1{,}963$ ms. La ventaja media estimada de B queda entre 1,04 y 4,96 ms.

*Referencia del método:* § 9.9, ejemplo 9.13, p. 293.

### 2. Compilaciones independientes

Para A, $n=16$, media 44 y $s=8$ ms. Para B, $n=25$, media 40 y $s=5$ ms. Con grupos independientes aproximadamente normales, use Welch y $t^*\approx2{,}071$ para estimar A menos B al 95 %.

**Solución.** La diferencia es 4 ms, el error estándar es $\sqrt{64/16+25/25}=\sqrt5$ ms y Welch da unos 22,56 grados de libertad. El intervalo $4\pm2{,}071\sqrt5=[-0{,}63;\,8{,}63]$ ms admite efectos en ambas direcciones.

*Referencia del método:* § 9.8, pp. 288–291.

### 3. Dos tasas de rechazo

A rechaza 30 de 200 solicitudes y B, 30 de 300. Los ensayos y los grupos son independientes. Estime $p_A-p_B$ con un intervalo normal aproximado del 95 %.

**Solución.** Las tasas son 0,15 y 0,10. El error estándar separado es $\sqrt{0{,}15(0{,}85)/200+0{,}10(0{,}90)/300}=0{,}0306$. El intervalo $0{,}05\pm1{,}96(0{,}0306)$ va de −1,0 a 11,0 puntos porcentuales. Ambos grupos tienen al menos 30 rechazos y 170 éxitos.

*Referencia del método:* § 9.11, ejemplo 9.17, p. 301.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

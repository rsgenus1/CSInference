# C12 · Comparar tres tiempos medios

## Apuntes en pocas palabras

El ANOVA de un factor compara las medias de varios grupos independientes. Dibuje primero los tiempos por planificador. La separación de sus centros cobra sentido al compararla con la dispersión de máquinas que recibieron el mismo tratamiento. Bajo igualdad de medias y errores normales independientes con varianza común, ambos cuadrados medios estiman esa varianza.

$$
H_0:\mu_1=\cdots=\mu_k,\qquad F=\frac{SC_{\rm entre}/(k-1)}{SC_{\rm dentro}/(N-k)}\ \overset{H_0}{\sim}\ F_{k-1,N-k}.
$$

## Preguntas para conducir la clase

**¿Por qué usar varianzas para preguntar por las medias?** La variación interna mide ruido entre unidades tratadas igual. Cuando las medias poblacionales se separan, la variación entre grupos también recoge esa separación. Un cociente grande aporta evidencia contra la igualdad.

**¿Qué cuenta como réplica?** La unidad a la que se asignó el planificador. Si un único servidor por planificador procesa cien tareas, el efecto del servidor queda confundido con el del planificador.

**¿Un rechazo identifica al mejor planificador?** La conclusión global es que al menos dos medias difieren. Para saber qué pares se distinguen se necesitan comparaciones específicas y control del error múltiple.

## Tres ejercicios resueltos

### 1. Una media global ponderada

Los grupos tienen 2, 3 y 5 máquinas, con medias de 8, 10 y 12 s. Calcule la media global y la suma de cuadrados entre grupos.

**Solución.** $\bar y=(2\cdot8+3\cdot10+5\cdot12)/10=10{,}6$ s. Al ponderar las tres distancias cuadradas se obtiene $2(8-10{,}6)^2+3(10-10{,}6)^2+5(12-10{,}6)^2=24{,}4$ s$^2$.

*Referencia del método:* § 13.3, pp. 509–516.

### 2. Reconstruir una tabla

Para tres grupos y doce unidades, $SC_{\rm total}=52$ y $SC_{\rm dentro}=16$. Decida al 5 % con valor crítico 4,256.

**Solución.** $SC_{\rm entre}=36$. Con 2 y 9 grados de libertad, $F=(36/2)/(16/9)=10{,}125$. Supera 4,256 y respalda diferencias entre las medias.

*Referencia del método:* § 13.3, pp. 509–516.

### 3. Cambiar el ruido

En el ejercicio anterior, duplique cada residuo alrededor de su media de grupo. ¿Cambiaría la decisión?

**Solución.** Las medias se conservan. La suma interna se cuadruplica a 64 y $F=(36/2)/(64/9)=2{,}531$. Queda por debajo de 4,256. Las mismas medias observadas aportan menos evidencia con mayor ruido interno.

*Referencia del método:* §§ 13.1–13.3, pp. 507–516.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

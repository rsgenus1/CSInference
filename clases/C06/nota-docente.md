# C06 · Estimar una tasa con tiempos de exposición distintos

## Resumen

El número de trabajos adquiere sentido junto al tiempo observado. En ventanas disjuntas de duraciones conocidas $t_i>0$ y tasa de Poisson constante $\lambda$, igualar llegadas totales observadas y esperadas conduce a la misma tasa que maximizar la verosimilitud. Pida expresar el resultado en trabajos por unidad de tiempo.

$$
X_i\sim\mathrm{Pois}(\lambda t_i),\qquad \widehat\lambda=\frac{\sum_i x_i}{\sum_i t_i}.
$$

## Preguntas para conducir la clase

**¿Por qué una ventana larga pesa más?** Bajo tasa constante se esperan $\lambda t_i$ llegadas en la ventana $i$. Al sumar conteos y tiempos, cada minuto efectivo aporta la misma exposición.

**¿Una ventana desconectada cuenta como cero llegadas?** Un cero observado exige que el monitor estuviera activo. Incluir desconexión en el denominador como tiempo vigilado reduce artificialmente la estimación. Si se desconecta por sobrecarga, la selección de periodos también importa.

**¿Basta con igualar una derivada a cero?** Hay que comprobar el dominio, el soporte de los datos y las fronteras. Con tiempo positivo y cero llegadas, la verosimilitud decrece desde $\lambda=0$.

## Tres ejercicios resueltos

### 1. Igualar momentos

En cuatro ventanas de 30 segundos se observaron 0, 2, 1 y 3 llegadas. Estime por momentos la tasa por minuto.

**Solución.** La media observada es $6/4=1{,}5$ por ventana. Como $E(X)=\lambda/2$, igualar $\lambda/2=1{,}5$ da 3 trabajos/min. Conservar la unidad evita reportar 1,5 por minuto.

*Referencia del método:* Método de momentos, pp. 314–315.

### 2. Maximizar con exposición desigual

En dos ventanas independientes de 2 y 8 min se cuentan 6 y 8 trabajos. Derive la estimación de máxima verosimilitud y compárela con el promedio simple de tasas.

**Solución.** La log-verosimilitud es $14\log\lambda-10\lambda+C$. La derivada se anula en $14/10=1{,}4$ y la segunda derivada es negativa. El promedio simple $(3+1)/2=2$ da a la ventana de dos minutos tanto peso como a la de ocho.

*Referencia del método:* § 9.14, pp. 307–310.

### 3. Cuando los métodos discrepan

Los retardos independientes de un simulador son uniformes en $[0,\theta]$, con $\theta>0$. Para 2, 4 y 6 ms, estime $\theta$ por momentos y por verosimilitud.

**Solución.** Como $E(X)=\theta/2$ y $\bar x=4$, momentos da 8 ms. La densidad conjunta es cero para $\theta<6$ y proporcional a $\theta^{-3}$ para $\theta\ge6$. Decrece en el tramo admisible, así que máxima verosimilitud da 6 ms.

*Referencia del método:* § 9.14 y repaso, pp. 307–312 y 314–315.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

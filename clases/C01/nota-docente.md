# C01 · De la muestra a la población

## Resumen

El hilo de la clase es la auditoría del lunes. Tres restauraciones íntegras entre cuatro pruebas son un hecho observado. Para usar esa fracción como estimación de los doce respaldos, importa cómo llegaron esos cuatro a la muestra. Pida que cada estudiante termine el informe nombrando ambos conjuntos.

$$
P=\frac{\text{íntegros entre los doce}}{12},\qquad \widehat P=\frac{\text{íntegros en la muestra}}{4}.
$$

## Preguntas para conducir la clase

**¿Por qué sortear si ya hay cuatro archivos a mano?** El sorteo sobre un inventario completo da a cada respaldo la misma oportunidad de selección. Los archivos más fáciles de recuperar podrían pertenecer al mismo servidor o tener la misma antigüedad.

**¿Basta con aumentar la muestra cuando faltan identificadores?** Quien falta del inventario tiene probabilidad cero de salir. Auditar más entradas del mismo inventario mejora el conocimiento de los inscritos y deja abierta la pregunta sobre los omitidos.

**¿Qué significa multiplicar $3/4$ por doce?** Da una estimación de nueve respaldos íntegros. Pida dos configuraciones de los ocho desconocidos compatibles con las pruebas. Así se ve por qué el total exacto sigue abierto.

## Tres ejercicios resueltos

### 1. El marco incompleto

Se guardaron 18 versiones de una base de datos. La lista de un servidor secundario omite las seis más recientes. Si se sortean cuatro de la lista, ¿quién puede salir y cómo se corrige el diseño?

**Solución.** Cada una de las 12 inscritas tiene probabilidad $4/12$ bajo sorteo simple; las demás, cero. Reconciliar el inventario con los 18 identificadores, eliminar duplicados y sortear cuatro distintos da a cada versión probabilidad $4/18$.

*Referencia del método:* § 1.2, pp. 7–8.

### 2. Lo que certifican cinco pruebas

De 20 imágenes de disco se sortean cinco y pasan cuatro. Estime la proporción y dé los extremos posibles del total de imágenes íntegras.

**Solución.** $\widehat P=4/5=0{,}80$. Si fallan las 15 restantes, hay cuatro íntegras; si pasan todas, hay 19. El total estimado es 16. Los límites 4 y 19 se deducen de lo observado, sin asignarles una probabilidad de cobertura.

*Referencia del método:* §§ 1.1 y 8.1, pp. 1–7 y 225–227.

### 3. Dos auditorías válidas

En seis respaldos, una auditoría sorteó los ID 1, 2 y 3 y obtuvo tres éxitos. Otra sorteó 3, 4 y 5 y obtuvo uno. Construya un registro fijo compatible con ambas.

**Solución.** Una posibilidad es que pasen 1, 2 y 3 y fallen 4, 5 y 6. Las estimaciones son $1$ y $1/3$ con la misma proporción poblacional $3/6$. El ID 3 debe pasar en ambas auditorías. La variación procede de qué unidades se sortearon.

*Referencia del método:* §§ 1.2 y 8.1, pp. 7–8 y 225–227.

Walpole, Myers, Myers y Ye, *Probabilidad y estadística para ingeniería y ciencias*, 9.ª ed., Pearson, 2012. Páginas impresas. Los enunciados y datos son originales del curso.

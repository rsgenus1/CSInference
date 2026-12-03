# T02 · ¿Cuánto varía el promedio de dos ejecuciones?

Semana propuesta de apertura: **3**. Usa [C02, distribuciones muestrales](../../clases/C02/README.md), vista en la semana 2.

Un simulador elige una fila del catálogo en cada ejecución, con igual probabilidad y con reposición. Antes de fijar una alarma para el promedio de dos ejecuciones independientes, construye su distribución exacta.

## Datos

`perfil` identifica una configuración y `ms` su duración entera. Dos perfiles distintos pueden tardar lo mismo. El catálogo completo es la población del simulador. [Ver datos.csv](datos.csv).

## Trabajo y puntaje

Completa las tres funciones de [entrega.py](entrega.py) con Polars. Conserva la precisión completa en los cálculos.

1. **distribucion (40 puntos).** Forma todos los pares **ordenados** de filas, incluidos los que repiten fila. Un cruce de tablas en Polars permite enumerarlos. Agrupa sus medias y devuelve `media_ms, prob`, de menor a mayor media, con una fila por valor distinto.
2. **error_estandar (30 puntos).** Para cualquier entero `n >= 1`, calcula la desviación estándar de la media en ms. Usa la varianza poblacional del catálogo y la independencia de las ejecuciones.
3. **graficar (30 puntos).** Recibe la distribución calculada. Devuelve una figura de Matplotlib con un eje y una barra vertical centrada en cada media numérica. La altura es la probabilidad. Respeta las distancias entre valores y rotula ambos ejes.

## Comprobación a mano

Si los tiempos posibles son 2 y 6 ms, los cuatro pares producen medias 2, 4, 4 y 6. La masa en 4 ms es 1/2. La desviación de una ejecución es 2 ms y la de la media de dos es aproximadamente 1,414 ms.

## Ejecución y entrega

Desde la raíz del repositorio, con el [entorno del curso](../README.md), ejecuta

```sh
uv run --locked python tareas/T02/entrega.py
uv run --locked python tareas/T02/test_t02.py
uv run --locked python tareas/T02/calificar.py
```

Entrega tu archivo `entrega.py`. Las [pruebas](./test_t02.py) usan ejemplos adicionales al CSV.

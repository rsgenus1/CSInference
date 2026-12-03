# T01 · ¿Qué rutas concentran las esperas largas?

Semana propuesta de apertura: **1**. Requiere mediana, conteos y frecuencia relativa del curso previo de Probabilidad y Estadística.

La biblioteca digital puede revisar una sola ruta. La frecuencia de esperas largas y el volumen de tráfico son dos criterios diferentes. Describe el turno observado y construye un gráfico que permita elegir la ruta con mayor frecuencia relativa.

## Datos

Cada fila representa una solicitud. `ruta` identifica el servicio y `ms` indica el tiempo de respuesta en milisegundos. Las filas repetidas cuentan como observaciones distintas. [Ver datos.csv](datos.csv).

## Trabajo y puntaje

Completa las tres funciones de [entrega.py](entrega.py) con Polars. Conserva la precisión completa en los cálculos.

1. **resumir (30 puntos).** Devuelve las columnas `ruta, n, mediana_ms`, con una fila por ruta en orden alfabético. Para una cantidad par de observaciones, promedia los dos valores centrales.
2. **frecuencias (40 puntos).** Una solicitud es lenta si `ms >= umbral`. Devuelve `ruta, lentas, fraccion` en orden alfabético. Incluye las rutas con cero lentas y usa como denominador el número de solicitudes de esa ruta.
3. **graficar (30 puntos).** Recibe la tabla de frecuencias y devuelve una figura de Matplotlib de un solo eje. Dibuja barras verticales en el orden de la tabla, identifica cada ruta bajo su barra, rotula ambos ejes y fija el eje vertical de 0 a 1.

## Comprobación a mano

Una ruta con tiempos 80, 200 y 230 ms tiene mediana 200 ms. Con umbral 200 ms, dos de sus tres solicitudes fueron lentas.

## Ejecución y entrega

Desde la raíz del repositorio, con el [entorno del curso](../README.md), ejecuta

```sh
uv run --locked python tareas/T01/entrega.py
uv run --locked python tareas/T01/test_t01.py
uv run --locked python tareas/T01/calificar.py
```

Entrega tu archivo `entrega.py`. Las [pruebas](./test_t01.py) usan ejemplos adicionales al CSV.

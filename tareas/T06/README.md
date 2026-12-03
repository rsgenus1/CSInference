# T06 · ¿Qué degradación detectará la alarma?

Semana propuesta de apertura: **15**. Usa [C10, potencia y tamaño muestral](../../clases/C10/README.md), vista en la semana 14.

Antes de desplegar una alarma de latencia, el equipo quiere controlar las falsas alarmas y detectar un aumento relevante. Se suponen mediciones normales independientes con desviación estándar poblacional conocida. La alarma se activa si la media de las próximas n mediciones supera un umbral.

## Datos

Cada fila es un escenario. `servicio` lo identifica, `mu0` es la media de referencia, `sigma` la desviación conocida y `delta` el aumento de interés (los tres en ms). `alpha` es la probabilidad de falsa alarma en la frontera, `objetivo` la potencia deseada y `n_actual` el tamaño del lote disponible. En el CSV, sigma y delta son positivos, `n_actual >= 1`, `0 < alpha < 0.5` y `0.5 < objetivo < 1`. [Ver datos.csv](datos.csv).

## Trabajo y puntaje

Completa las tres funciones de [entrega.py](entrega.py) con Polars. Conserva la precisión completa en los cálculos.

1. **umbral (30 puntos).** Devuelve el umbral en ms para el que, bajo `mu = mu0`, la probabilidad de activar la alarma es `alpha`. Puedes usar `statistics.NormalDist` para cuantiles y probabilidades.
2. **potencia (30 puntos).** Devuelve la probabilidad de superar el umbral del diseño cuando la media verdadera es `mu0 + delta`. Para comprobar la calibración, la función también debe admitir `delta = 0`.
3. **planificar (40 puntos).** Para cada servicio calcula la potencia con `n_actual` y el **menor entero positivo** que alcanza `objetivo`. Devuelve `servicio, potencia_actual, n_min` en orden alfabético. Puedes despejar el tamaño a partir de la potencia o buscar el primer entero que cumpla la meta.

## Comprobación a mano

Con media de referencia 100 ms, sigma de 10 ms y 25 mediciones, el error estándar es 2 ms. Para alfa = 0,05 el umbral es aproximadamente 103,290 ms. Si ese umbral coincide con la nueva media verdadera, la alarma detecta la degradación en la mitad de los lotes.

## Ejecución y entrega

Desde la raíz del repositorio, con el [entorno del curso](../README.md), ejecuta

```sh
uv run --locked python tareas/T06/entrega.py
uv run --locked python tareas/T06/test_t06.py
uv run --locked python tareas/T06/calificar.py
```

Entrega tu archivo `entrega.py`. Las [pruebas](./test_t06.py) usan ejemplos adicionales al CSV.

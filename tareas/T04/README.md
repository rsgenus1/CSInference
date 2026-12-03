# T04 · ¿A qué tasa llegan trabajos a una cola?

Semana propuesta de apertura: **9**. Usa [C06, estimación de tasas](../../clases/C06/README.md), vista en la semana 8.

El monitor de una cola se conecta durante ventanas de distinta duración. Modela los conteos de ventanas disjuntas como Poisson independientes con tasa constante. Estima la tasa por minuto observado y compara dos tasas candidatas para los mismos datos.

## Datos

`turno` identifica el turno, `minutos` es la exposición efectiva (positiva) y `trabajos` el conteo (entero no negativo). Una ventana con cero trabajos aporta exposición. [Ver datos.csv](datos.csv).

## Trabajo y puntaje

Completa las tres funciones de [entrega.py](entrega.py) con Polars. Conserva la precisión completa en los cálculos.

1. **por_turno (30 puntos).** Devuelve `turno, trabajos, minutos`, en orden alfabético por turno, sumando ambas cantidades dentro de cada turno.
2. **tasa (40 puntos).** Con las ventanas individuales, calcula el estimador de máxima verosimilitud de la tasa común. Considera el caso en que todos los conteos son cero. La exposición total es positiva.
3. **log_razon (30 puntos).** Devuelve `log L(candidata) - log L(referencia)` con logaritmos naturales para dos tasas estrictamente positivas. Al restar se cancelan los términos que solo dependen de los datos. Un valor positivo favorece a la candidata entre estas dos opciones.

## Comprobación a mano

Si llegan tres trabajos en un minuto y otros tres en cinco minutos, la estimación conjunta es 6/6 = 1 trabajo por minuto. El promedio simple de las tasas daría 1,8 y asignaría al primer minuto tanto peso como a los otros cinco.

## Ejecución y entrega

Desde la raíz del repositorio, con el [entorno del curso](../README.md), ejecuta

```sh
uv run --locked python tareas/T04/entrega.py
uv run --locked python tareas/T04/test_t04.py
uv run --locked python tareas/T04/calificar.py
```

Entrega tu archivo `entrega.py`. Las [pruebas](./test_t04.py) usan ejemplos adicionales al CSV.

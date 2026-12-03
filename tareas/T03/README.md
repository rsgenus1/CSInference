# T03 · ¿Qué motor entrega tiempos más estables?

Semana propuesta de apertura: **6**. Usa [C04, cocientes de varianzas](../../clases/C04/README.md), vista en la semana 5.

Dos motores procesan consultas en máquinas independientes. Interesa su variabilidad entre corridas. Supón muestras normales independientes y toma la igualdad de varianzas poblacionales como referencia. Ubica el cociente observado en la distribución F correspondiente.

## Datos

Cada fila registra `motor` y tiempo de ejecución en `ms`. Cada motor tiene al menos dos corridas y varianza positiva. [Ver datos.csv](datos.csv).

## Trabajo y puntaje

Completa las tres funciones de [entrega.py](entrega.py) con Polars. Conserva la precisión completa en los cálculos.

1. **dispersion (30 puntos).** Devuelve `motor, n, var_ms2`, en orden alfabético por motor. Calcula la varianza muestral con denominador `n-1`. Se expresa en ms².
2. **cociente (40 puntos).** Usa la tabla de dispersiones y devuelve `(F, gl_num, gl_den)`. Divide la varianza del primer motor indicado por la del segundo, aunque el resultado sea menor que uno. Asigna los grados de libertad en ese mismo orden.
3. **en_cola_superior (30 puntos).** Devuelve `True` cuando `f > cuantil` y `False` en los demás casos. Para el CSV se proporciona el percentil 95 de F(5,7), aproximadamente 3,9715, en el sentido atlas/bruma. Cambiar el orden cambia la distribución de referencia.

## Comprobación a mano

Si A tiene cinco corridas y varianza 3 ms², y B tiene ocho y varianza 12 ms², en el sentido A/B se obtiene `(0.25, 4, 7)`. En el otro sentido se obtiene `(4.0, 7, 4)`.

## Ejecución y entrega

Desde la raíz del repositorio, con el [entorno del curso](../README.md), ejecuta

```sh
uv run --locked python tareas/T03/entrega.py
uv run --locked python tareas/T03/test_t03.py
uv run --locked python tareas/T03/calificar.py
```

Entrega tu archivo `entrega.py`. Las [pruebas](./test_t03.py) usan ejemplos adicionales al CSV.

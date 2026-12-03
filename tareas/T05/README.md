# T05 · ¿Cuánto tiempo ahorra la nueva versión?

Semana propuesta de apertura: **12**. Usa [C08, intervalos pareados](../../clases/C08/README.md), vista en la semana 11.

Dos versiones de un compilador se ejecutan sobre los mismos proyectos. El equipo adoptaría la nueva si el ahorro medio supera 2 ms. Construye un intervalo que permita distinguir una mejora suficiente de un resultado incierto. Supón pares independientes y diferencias aproximadamente normales.

## Datos

`proyecto` identifica el par, `version` toma los valores `base` o `nueva` y `ms` mide duración. Hay exactamente una fila por combinación de proyecto y versión, sin datos faltantes y con al menos dos proyectos. Las versiones pueden aparecer en cualquier orden. [Ver datos.csv](datos.csv).

## Trabajo y puntaje

Completa las tres funciones de [entrega.py](entrega.py) con Polars. Conserva la precisión completa en los cálculos.

1. **emparejar (30 puntos).** Empareja por proyecto. Calcula `ahorro_ms = base - nueva` y conserva las pérdidas como valores negativos. Devuelve `proyecto, ahorro_ms` en orden alfabético.
2. **intervalo (40 puntos).** Recibe la tabla de pares y el cuantil positivo de t para `n-1` grados de libertad. Devuelve `(inferior, superior)` usando la media de las diferencias y su error estándar muestral. Para los siete pares del CSV usa 2,446912 para un nivel de confianza del 95 %.
3. **evaluar (30 puntos).** Devuelve `"supera"` si todo el intervalo está estrictamente por encima de la meta, `"no_supera"` si incluso el extremo superior es menor o igual a ella, y `"inconcluso"` en los demás casos.

## Comprobación a mano

Con ahorros de 1, 3 y 5 ms, la media es 3 y la desviación muestral es 2. Si el ejercicio suministra un cuantil de 2, el intervalo es aproximadamente (0,691; 5,309) ms. Respecto de una meta de 2 ms, el resultado es inconcluso.

## Ejecución y entrega

Desde la raíz del repositorio, con el [entorno del curso](../README.md), ejecuta

```sh
uv run --locked python tareas/T05/entrega.py
uv run --locked python tareas/T05/test_t05.py
uv run --locked python tareas/T05/calificar.py
```

Entrega tu archivo `entrega.py`. Las [pruebas](./test_t05.py) usan ejemplos adicionales al CSV.

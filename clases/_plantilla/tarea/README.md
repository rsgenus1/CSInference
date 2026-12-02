# Tarea de muestra · Solicitudes que superan un umbral

Un equipo quiere saber con qué frecuencia sus solicitudes tardan más de 100 ms. El [archivo CSV](datos/solicitudes.csv) contiene ocho solicitudes ficticias. Cada fila identifica una solicitud, la ruta consultada y el tiempo de respuesta en milisegundos.

## Ejecutar el punto de partida

Desde la raíz del proyecto, con Python 3.11 o posterior, ejecutar lo siguiente. En Windows, activar el entorno con `.venv\Scripts\activate`. Si se copió la plantilla, reemplazar `_plantilla` por el código de la clase.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python clases/_plantilla/tarea/analisis.py
```

El [programa](analisis.py) cuenta las solicitudes de cada ruta con Polars y guarda un gráfico en `resultados/latencias.png` dentro de la tarea.

## Consigna

1. Añade con Polars una columna lógica que indique si la latencia supera los 100 ms. Explica cómo clasificaste una solicitud que tardó exactamente 100 ms.
2. Calcula el total de solicitudes, el número que supera el umbral y la proporción correspondiente para cada ruta. Contrasta el recuento con los puntos del gráfico.
3. Adapta el gráfico de Matplotlib para distinguir las rutas mediante marcadores diferentes. Conserva la unidad de medida y la línea del umbral.
4. Explica en tres o cuatro oraciones qué ruta tuvo una mayor proporción en este registro y qué información falta para extender la comparación a una jornada completa.

**Entrega.** Presenta el programa, la tabla, el gráfico y la interpretación. Se revisará que los denominadores correspondan a cada ruta y que el alcance de la conclusión coincida con los datos.

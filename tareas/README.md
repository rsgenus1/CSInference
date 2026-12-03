# Tareas de Python · Inferencia estadística

Las tareas se desarrollan fuera de clase. La semana indica cuándo se puede **abrir** cada tarea según el [calendario provisional](../curso/calendario.md). Si una clase se aplaza, la tarea que depende de ella se abre a partir de la semana siguiente a la clase efectivamente realizada. El docente confirmará los plazos de entrega.

| Tarea | Apertura propuesta | Último contenido necesario | Producto |
| --- | ---: | --- | --- |
| [T01 · Esperas por ruta](T01/README.md) | 1 | Probabilidad y Estadística, curso previo | Tabla de medianas y frecuencias, gráfico por ruta |
| [T02 · Promedio de dos ejecuciones](T02/README.md) | 3 | C02, semana 2 | Distribución exacta, error estándar y gráfico |
| [T03 · Estabilidad de dos motores](T03/README.md) | 6 | C04, semana 5 | Varianzas, cociente F y posición respecto de un cuantil |
| [T04 · Llegadas a una cola](T04/README.md) | 9 | C06, semana 8 | Estimación de tasa con exposición desigual y comparación de verosimilitudes |
| [T05 · Ahorro de una nueva versión](T05/README.md) | 12 | C08, semana 11 | Intervalo pareado y decisión frente a una meta |
| [T06 · Potencia de una alarma](T06/README.md) | 15 | C10, semana 14 | Potencia del lote actual y tamaño mínimo por servicio |

## Entorno local con uv

Desde la raíz del repositorio, ejecuta `uv sync --locked`. Se requiere Python 3.11 o posterior. Las seis tareas usan Polars para las tablas y las dos primeras usan Matplotlib para los gráficos. Cada carpeta incluye su propio CSV sintético y sus pruebas. Después de instalar el entorno se puede trabajar sin conexión.

## Para estudiantes

Abre el enunciado, completa las funciones en `entrega.py` y ejecuta el programa con su CSV. Las plantillas lanzan `NotImplementedError` hasta que completes las funciones. Usa los casos de comprobación a mano para interpretar lo que devuelve tu programa. Desde la raíz, por ejemplo:

```sh
uv run --locked python tareas/T01/entrega.py
uv run --locked python tareas/T01/test_t01.py
uv run --locked python tareas/T01/calificar.py
```

Las primeras dos tareas guardan sus figuras en una carpeta `resultados/` junto al CSV. La [actividad de muestra](../clases/_plantilla/tarea/README.md) permite practicar la lectura de datos y el uso de Matplotlib antes de T01.

## Para el docente y la plataforma

Conserva el calificador, el archivo de pruebas y el módulo compartido `tareas/correccion.py` del repositorio. Pasa al calificador la ruta al archivo Python entregado por el estudiante. La entrega puede estar fuera de la carpeta de la tarea. Por ejemplo:

```sh
uv run --locked python tareas/T05/calificar.py /ruta/a/entrega.py
uv run --locked python tareas/T05/calificar.py /ruta/a/entrega.py --json
```

Cada tarea suma 100 puntos. Cada función tiene un criterio público y obtiene su puntaje cuando supera todos sus casos. Se informa el puntaje parcial aunque fallen otras funciones. El modo JSON devuelve `puntos`, `maximo` y el detalle por criterio. La salida del proceso es 0 con puntaje completo y 1 con puntaje inferior. Para corregir entregas de estudiantes en la plataforma, ejecuta cada archivo en un entorno aislado con límite de tiempo.

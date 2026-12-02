# Clase de muestra · Medir la latencia de un servicio

**Uso docente.** Esta ficha muestra cómo preparar una clase de 120 minutos. El tema es ilustrativo. Al copiarla, incorporar el código de clase, la lectura asignada y el objetivo correspondiente al programa.

**Pregunta de trabajo.** ¿Qué podemos afirmar sobre un servicio a partir de ocho solicitudes observadas?

**Objetivo de la muestra.** Distinguir una afirmación sobre las solicitudes registradas de una afirmación sobre las solicitudes futuras e identificar qué información se necesita para justificar esta última.

## Secuencia de la clase teórica

Los tiempos son orientativos. Cada ciclo del desarrollo incluye teoría, un ejemplo resuelto y un ejercicio que se discute antes de avanzar.

| Minutos | Etapa | Trabajo en clase |
| --- | --- | --- |
| 0–10 | Repaso breve | Leer el registro. Recordar qué representa una fila, qué mide la latencia y en qué unidad se expresa. |
| 10–40 | Ciclo 1 · Proporción observada | Definir la proporción. Calcularla para las solicitudes de más de 100 ms. Resolver el ejercicio 1 cambiando el criterio a «al menos 100 ms». |
| 40–75 | Ciclo 2 · Grupo de referencia | Explicar cómo se elige el denominador. Calcular la proporción dentro de la ruta `/perfil`. Resolver el ejercicio 2 comparando dos preguntas sobre `/buscar`. |
| 75–110 | Ciclo 3 · Alcance de la conclusión | Distinguir la muestra de la población de interés. Analizar qué queda fuera de un registro de una sola ruta. En el ejercicio 3, proponer cómo observar solicitudes durante todo un lunes. |
| 110–120 | Cierre y resumen | Volver a la pregunta inicial. Sintetizar qué se contó, sobre qué grupo se calculó la proporción y hasta dónde se puede extender la conclusión. |

**Para la clase:** [presentación](presentacion.pdf), [registro de ocho solicitudes](tarea/datos/solicitudes.csv) y [ejercicios 1 a 3](ejercicios.md).

**Después de clase:** [apunte complementario](apunte.md) y [actividad de muestra en Python](tarea/README.md).

**Lectura de referencia.** Pendiente de la bibliografía del curso. [Registro de lecturas](../../curso/fuentes.md)

# C01 · De cuatro respaldos a una estimación

**Pregunta de la clase.** Solo hay tiempo para restaurar cuatro de los doce respaldos del lunes. ¿Cómo elegirlos y qué podemos concluir sobre los doce?

**Objetivo.** Al cierre, cada estudiante podrá diseñar una muestra aleatoria simple y redactar una conclusión que distinga la proporción observada en los cuatro respaldos de la proporción estimada para los doce.

[Presentación PDF](../../material-docente/presentaciones/C01-diseno-de-muestreo.pdf) · [Fuente Beamer](presentacion.tex) · [Nota docente y ejercicios resueltos](nota-docente.md) · [Lectura](../../curso/fuentes.md)

| Minutos | Diapositivas | Trabajo en clase |
| ---: | --- | --- |
| 0–15 | 1–2 | Presentar el encargo. Cada estudiante escribe una interpretación inicial de «tres de cuatro» y la guarda para el cierre. |
| 15–30 | 3–4 | Acordar el criterio de integridad. En parejas, detectar los dos ID omitidos y explicar para qué población serviría la lista incompleta. |
| 30–50 | 5 | Reparar la lista, ejecutar el sorteo y contrastarlo con tomar los primeros cuatro. Solicitar una explicación de la diferencia de selección. |
| 50–70 | 6–7 | Calcular la proporción y evaluar la afirmación «hay exactamente nueve». Construir dos poblaciones compatibles con las mismas cuatro observaciones. |
| 70–100 | 8 | En parejas, hacer un nuevo sorteo sobre el mismo cierre, solicitar los resultados, redactar el informe e intercambiarlo para revisión. |
| 100–110 | 9 | Comparar dos informes con selecciones distintas y discutir qué permanece fijo al repetir la auditoría. |
| 110–120 | 10 | Volver a la respuesta inicial. Corregir individualmente el informe basado en los primeros cuatro de la carpeta y recoger las respuestas. |

### Preparación del taller

Usar doce tarjetas numeradas del 1 al 12 o el sorteo en Python de la presentación. Para repetir la selección en parejas, mezclar las doce tarjetas antes de cada sorteo o usar un generador inicializado de manera independiente. La semilla 27 se reserva para reconstruir el primer ejemplo. Dentro de una muestra, cada identificador aparece una sola vez.

**Registro del docente.** En el cierre ficticio fallan los ID 3, 6, 7 y 10. Todos los demás pasan. Informar a cada pareja solo los cuatro resultados que solicitó. El registro se mantiene fijo durante todo el taller. Como comprobación docente, en la población pasan ocho de doce. Si se revela ese total después de recoger las respuestas, las parejas pueden comparar su estimación con el valor real. Los ID 4 y 12 faltaban en el inventario inicial y se reincorporaron antes del sorteo.

**Criterio para la salida individual.** La respuesta identifica los tres éxitos entre los cuatro probados, explica por qué la carpeta podría excluir respaldos y propone sortear cuatro ID de una lista verificada de los doce. Con ese diseño se puede estimar la proporción del cierre. Su valor exacto sigue siendo desconocido para el equipo que solo hizo cuatro pruebas.

Las diapositivas 11 y 12 son una ampliación sobre muestreo estratificado para consulta posterior. La diapositiva 13 contiene la lectura.

Para compilar desde la raíz del proyecto, ejecutar **make presentacion CLASE=C01**.

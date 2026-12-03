# Plan de trabajo · Inferencia estadística

Preparar 12 clases de 120 minutos para ciencias de la computación. La secuencia adapta las tres unidades del syllabus ICVI 501 de Ingeniería Civil Industrial al [calendario del proyecto](curso/calendario.md). Cada clase comienza con un repaso y dedica tiempo a resolver y discutir ejercicios antes del cierre.

## Primera prioridad · Presentaciones Beamer

| Unidad | Clase | Pregunta y contenido | Estado |
| --- | --- | --- | --- |
| Muestreo | C01 | ¿Qué proporción de los respaldos puede restaurarse? Población, marco, sorteo reproducible sin reemplazo y ponderación por estratos. | [PDF](clases/C01/presentacion.pdf) · [TeX](clases/C01/presentacion.tex) revisados |
| Muestreo | C02 | ¿Cuánto cambia el promedio al repetir un benchmark? Distribución muestral, normal, error estándar y teorema del límite central. | [PDF](clases/C02/presentacion.pdf) · [TeX](clases/C02/presentacion.tex) revisados |
| Muestreo | C03 | ¿Cómo cambia la estimación de la variabilidad con pocos ensayos? Distribuciones de la varianza y de la media estandarizada bajo normalidad; ji-cuadrado, t y su relación con la normal. | Siguiente |
| Muestreo | C04 | ¿Es una implementación más variable que otra? Cociente de varianzas, distribución F y lectura de cuantiles. | Pendiente |
| Estimación | C05 | ¿Qué estimador elegir al repetir una medición? Sesgo, varianza, error cuadrático medio y consistencia. | Pendiente |
| Estimación | C06 | ¿Cómo estimar la tasa de llegada de trabajos? Métodos de momentos y de máxima verosimilitud. | Pendiente |
| Estimación | C07 | ¿Con qué precisión conocemos un parámetro del sistema? Cobertura, amplitud e intervalos para una media, una proporción y una varianza. | Pendiente |
| Estimación | C08 | ¿Cuánto cambió el servicio entre versiones? Intervalos para diferencias de medias y proporciones, diseños independientes y pareados. | Pendiente |
| Contrastes | C09 | ¿Qué evidencia justificaría una alerta? Hipótesis, nivel, región de rechazo y valor p. | Pendiente |
| Contrastes | C10 | ¿Detectaremos una degradación relevante? Contraste de una media, errores de tipo I y II, potencia y tamaño muestral. | Pendiente |
| Contrastes | C11 | ¿Difieren dos implementaciones en tiempo o estabilidad? Contrastes para dos medias o dos varianzas y sus supuestos. | Pendiente |
| Contrastes | C12 | ¿Cambió la frecuencia de fallos? Contrastes de una y dos proporciones e informe breve de evidencia. | Pendiente |

- [x] Identificar las tres unidades del syllabus y la edición disponible de Walpole.
- [x] Compilar C01 y C02 con XeLaTeX, revisar las páginas y comprobar los cálculos.
- [ ] Preparar C03. Derivar los pivotes bajo muestreo normal independiente, resolver un ejemplo con pocos ensayos y practicar la lectura de cuantiles.
- [ ] Completar C04–C12 en el orden de la tabla. Para cerrar cada presentación, verificar los supuestos y las soluciones, compilar con el Makefile, revisar visualmente el PDF y enlazar la ficha en el calendario.

## Después de las presentaciones

- [ ] Preparar por clase un apunte centrado en una dificultad conceptual y una guía de ejercicios con soluciones. Comenzar por distinguir cobertura del marco y variación por muestreo en C01.
- [ ] Diseñar T01–T06, con datos reproducibles, consigna y código inicial. Usar Polars y Matplotlib en las primeras tareas.
- [ ] Alinear Q01–Q03 y P01–P03 con las clases anteriores a cada evaluación. Confirmar fechas, duración y ponderaciones con el docente.
- [ ] Confirmar el alcance de regresión y correlación. El syllabus las menciona en un resultado de aprendizaje, pero la planificación semanal se concentra en muestreo, estimación y contrastes.

## Uso de las fuentes

Citar la edición y las secciones efectivamente consultadas. Elaborar explicaciones, demostraciones didácticas, ejemplos, datos, gráficos y ejercicios originales. Conservar las hipótesis, conclusiones y notación de las definiciones y teoremas. Registrar fuente y página de cualquier cita textual. Véase el [registro de lecturas](curso/fuentes.md).

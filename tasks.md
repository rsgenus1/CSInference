# Plan de trabajo · Inferencia estadística

Preparar 12 clases de 120 minutos para ciencias de la computación. La secuencia adapta las tres unidades del syllabus ICVI 501 de Ingeniería Civil Industrial al [calendario del proyecto](curso/calendario.md). Cada clase comienza con un repaso y dedica tiempo a resolver y discutir ejercicios antes del cierre.

## Primera prioridad · Presentaciones Beamer

| Unidad | Clase | Pregunta y contenido | Estado |
| --- | --- | --- | --- |
| Muestreo | C01 | ¿Qué permiten afirmar cuatro pruebas sobre doce respaldos? Muestreo aleatorio simple e interpretación de una proporción. Ampliación optativa sobre estratos. | [PDF](clases/C01/presentacion.pdf) · [TeX](clases/C01/presentacion.tex) revisados |
| Muestreo | C02 | ¿Cuánto cambia el promedio al repetir un benchmark? Distribución muestral, normal, error estándar y teorema del límite central. | [PDF](clases/C02/presentacion.pdf) · [TeX](clases/C02/presentacion.tex) revisados |
| Muestreo | C03 | ¿Cómo cambia la estimación de la variabilidad con pocos ensayos? Distribuciones de la varianza y de la media estandarizada bajo normalidad; ji-cuadrado, t y su relación con la normal. | [PDF](clases/C03/presentacion.pdf) · [TeX](clases/C03/presentacion.tex) revisados |
| Muestreo | C04 | ¿Es una implementación más variable que otra? Cociente de varianzas, distribución F y lectura de cuantiles. | [PDF](clases/C04/presentacion.pdf) · [TeX](clases/C04/presentacion.tex) revisados |
| Estimación | C05 | ¿Qué estimador elegir al repetir una medición? Sesgo, varianza, error cuadrático medio y consistencia. | [PDF](clases/C05/presentacion.pdf) · [TeX](clases/C05/presentacion.tex) revisados |
| Estimación | C06 | ¿Cómo estimar la tasa de llegada de trabajos? Métodos de momentos y de máxima verosimilitud. | [PDF](clases/C06/presentacion.pdf) · [TeX](clases/C06/presentacion.tex) revisados |
| Estimación | C07 | ¿Con qué precisión conocemos un parámetro del sistema? Cobertura, amplitud e intervalos para una media, una proporción y una varianza. | [PDF](clases/C07/presentacion.pdf) · [TeX](clases/C07/presentacion.tex) revisados |
| Estimación | C08 | ¿Cuánto cambió el servicio entre versiones? Intervalos para diferencias de medias y proporciones, diseños independientes y pareados. | [PDF](clases/C08/presentacion.pdf) · [TeX](clases/C08/presentacion.tex) revisados |
| Contrastes | C09 | ¿Qué evidencia justificaría una alerta? Hipótesis, nivel, región de rechazo y valor p. | [PDF](clases/C09/presentacion.pdf) · [TeX](clases/C09/presentacion.tex) revisados |
| Contrastes | C10 | ¿Detectaremos una degradación relevante? Contraste de una media, errores de tipo I y II, potencia y tamaño muestral. | [PDF](clases/C10/presentacion.pdf) · [TeX](clases/C10/presentacion.tex) revisados |
| Contrastes | C11 | ¿Difieren dos implementaciones en tiempo o estabilidad? Contrastes para dos medias o dos varianzas y sus supuestos. | [PDF](clases/C11/presentacion.pdf) · [TeX](clases/C11/presentacion.tex) revisados |
| Contrastes | C12 | ¿Cambió la frecuencia de fallos? Contrastes de una y dos proporciones e informe breve de evidencia. | [PDF](clases/C12/presentacion.pdf) · [TeX](clases/C12/presentacion.tex) revisados |

- [x] Identificar las tres unidades del syllabus y la edición disponible de Walpole.
- [x] Compilar C01 y C02 con XeLaTeX, revisar las páginas y comprobar los cálculos.
- [x] Preparar C03–C12, verificar los ejemplos, compilar los PDF y enlazar las fichas desde el calendario.
- [x] Incorporar 16 láminas con figuras originales en C01–C12, comprobar sus datos y revisar su lectura en proyección.

## Después de las presentaciones

- [x] Preparar las [12 notas docentes](curso/notas-docentes/Notas-docentes.pdf), cada una con una síntesis, tres preguntas respondidas y tres ejercicios originales resueltos con referencia a Walpole.
- [ ] Preparar las guías de práctica para estudiantes como material de distribución separado.
- [x] Publicar [T01–T06](tareas/README.md) con prerrequisitos semanales, CSV locales, plantillas Polars, pruebas y calificadores por tarea. Las dos primeras incluyen visualización con Matplotlib.
- [ ] Alinear Q01–Q03 y P01–P03 con las clases anteriores a cada evaluación. Confirmar fechas, duración y ponderaciones con el docente.
- [ ] Confirmar el alcance de regresión y correlación. El syllabus las menciona en un resultado de aprendizaje, pero la planificación semanal se concentra en muestreo, estimación y contrastes.

## Uso de las fuentes

Citar la edición y las secciones efectivamente consultadas. Elaborar explicaciones, demostraciones didácticas, ejemplos, datos, gráficos y ejercicios originales. Conservar las hipótesis, conclusiones y notación de las definiciones y teoremas. Registrar fuente y página de cualquier cita textual. Véase el [registro de lecturas](curso/fuentes.md).

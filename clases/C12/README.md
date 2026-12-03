# C12 · ANOVA de un factor

**Pregunta de la clase.** Un equipo prueba tres planificadores en máquinas distintas. ¿Cuánta separación entre sus tiempos medios se puede explicar por la variación entre máquinas?

**Objetivo.** Al terminar, cada estudiante podrá construir la tabla ANOVA de un diseño completamente aleatorizado, tomar una decisión sobre la igualdad de medias y explicar qué comparaciones deja abiertas el contraste global.

[Presentación PDF](../../material-docente/presentaciones/C12-anova-de-un-factor.pdf) · [Fuente Beamer](presentacion.tex) · [Apuntes en pocas palabras](nota-docente.md) · [Guía G03](../../material-docente/guias/G03-contrastes.pdf)

| Minutos | Diapositivas | Trabajo en clase |
| --- | --- | --- |
| 0–15 | 1–3 | Recuperar los contrastes de una y dos proporciones. Comparar una tasa con un límite y calcular la tasa combinada bajo igualdad. Pasar de una respuesta binaria a una duración en segundos. |
| 15–35 | 4–5 | Identificar factor, niveles y unidad experimental. Dibujar los nueve tiempos, calcular las medias y formular las hipótesis. |
| 35–55 | 6–7 | Descomponer una observación respecto de la media global. Calcular el aporte de C y reconstruir las dos sumas de cuadrados. |
| 55–75 | 8–9 | Completar los grados de libertad y los cuadrados medios. Interpretar el valor F y discutir el alcance del rechazo. |
| 75–100 | 10–11 | En parejas, predecir qué pasará si se duplica la dispersión de los tiempos alrededor de cada media. Calcular F y comparar los dos informes. |
| 100–110 | 12 | Detectar la confusión entre máquina y planificador. Proponer replicación independiente o un diseño por bloques. |
| 110–120 | 13–14 | Ubicar la lectura y recoger el informe individual de tres frases. |

**Preparación del taller.** Distribuya la tabla de la diapositiva 10 antes de mostrar la 11. El primer ensayo da F = 12 y el segundo F = 3 con los mismos grados de libertad (2 y 6). Si ambos grupos concluyen lo mismo, pídales revisar qué suma cambia cuando las medias permanecen fijas.

**Práctica del día.** G03, ejercicios 26–30. El 28 parte de datos individuales, el 29 examina la asignación y el 30 modifica la dispersión para estudiar su efecto en la decisión. Los ejercicios 21–25 permiten retomar las proporciones.

**Lectura.** Walpole, Myers, Myers y Ye, 9.ª ed., §§ 13.1–13.3, pp. 507–516. Syllabus ICVI 501, semana 17, p. 20.

Para compilar desde la raíz del proyecto, ejecute `make presentacion CLASE=C12`.

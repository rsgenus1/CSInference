# Edición de CSInference

Este proyecto forma parte del curso Inferencia estadística. Escribir en español latinoamericano neutro para estudiantes de ciencias de la computación. En los materiales institucionales usar «Universidad Autónoma de Chile» y «Dr. José Alejandro Aburto».

## Estructura de una clase teórica

1. **Repaso breve.** Recuperar los conceptos previos que se usarán ese día. En la primera clase, retomar los prerrequisitos del curso.
2. **Desarrollo por ciclos.** Para cada idea nueva, presentar el material teórico, trabajar un ejemplo y proponer un ejercicio de aplicación. Discutir su solución antes de pasar a la siguiente idea. Repetir el ciclo según el tema y el tiempo disponible.
3. **Cierre y resumen.** Retomar la pregunta de la clase y sintetizar las ideas trabajadas.

La ficha y las diapositivas deben seguir este orden. Las tareas de Python se asignan por separado.

## Crear una clase

1. Consultar el calendario, los lineamientos y la bibliografía en `curso/`. Usar el código de clase aunque cambie su fecha. Por ejemplo, desde la raíz, ejecutar `cp -r clases/_plantilla clases/C01`.
2. Actualizar la ficha de la clase y sustituir el ejemplo de latencias en la presentación, el apunte, los ejercicios y la tarea que se asigne. Enlazar la ficha desde el calendario.
3. En Beamer, usar la secuencia de la ficha y elegir ejemplos pertinentes para ciencias de la computación. El proyecto incluye la [herramienta Beamer de Noi1r](.agents/skills/beamer/SKILL.md), tomada de la [revisión f3d62c0](https://github.com/Noi1r/beamer-skill/tree/f3d62c07f775530eddb13d435b91a9a86e7c9049). Su licencia MIT se conserva en esa carpeta.
4. En el apunte, elegir una sola dificultad conceptual y remitir a la lectura con edición y sección. En los ejercicios, pedir cálculos, decisiones o interpretaciones que se puedan revisar. En las primeras tareas, usar Polars para las tablas y Matplotlib para los gráficos. Mantener pandas fuera de esas tareas.
5. Con una distribución TeX que incluya XeLaTeX, Beamer, Polyglossia y Latin Modern, ejecutar desde la raíz `make presentacion CLASE=C01`. Revisar el PDF y verificar el PDF publicado en `material-docente/presentaciones/`. Para incorporar una nueva clase al listado de descargas, registrar su nombre en la variable `TEMA_Cxx` del Makefile y enlazarla desde la portada. Probar la tarea con los comandos de su ficha.

La plantilla se compila con `make presentacion`. Los archivos auxiliares quedan en `build/`. El logotipo original está en `recursos/logo-UA.webp`; la versión PNG se usa en LaTeX.

Al preparar una de las seis tareas del semestre, crear su carpeta en `tareas/` con el identificador T01 a T06 y enlazar el enunciado desde el índice. Compartir allí los datos y el código inicial para estudiantes. La plataforma externa se encarga de la entrega y la corrección automatizada.

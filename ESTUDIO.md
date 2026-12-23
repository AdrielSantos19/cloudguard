# CloudGuard | Taller de práctica

## ¿Publicarías las fotos de la liga?

Abre reglas.py. Lee evaluar antes de revisar. Recorre a mano el caso del segundo factor. Si el valor llega como None, no tienes evidencia para afirmar que está desactivado. Cambia «Sin dato» a «No». El resultado debe pasar a «Revisar».

Después abre main.py. El bucle externo visita recursos. El interno cuenta los resultados de cada regla. Un bucket aporta dos resultados aunque sea un solo recurso.

**Pregunta de entrevista.** ¿Por qué omitir la regla de consola cuando console es falso? Porque esa regla solo evalúa a quienes entran por consola. La ausencia de información sobre la consola se maneja por separado.

**Tu cambio.** Agrega una regla para indicar si el equipo tiene una copia de respaldo. Empieza por el campo opcional en Resource. Añade la regla en revisar y luego el selector en index.html. Prueba que la ausencia de datos no aparezca como incumplimiento.

## Cómo defender tu solución

Explica el ejemplo sin leer el código. Cambia un dato y predice el resultado antes de pulsar Ejecutar. Abre test_app.py y escribe una prueba para tu cambio antes de implementarlo. Conserva el resultado de la prueba cuando falle y cuando pase.

En la entrevista distingue la base generada con IA de tu propia contribución. Puedes usar este esquema una vez que hayas hecho el cambio.

«Partí de una base generada con IA. Al probar ___ observé ___. Cambié ___ porque ___. Comprobé el resultado con ___. Todavía quedaría por resolver ___.»

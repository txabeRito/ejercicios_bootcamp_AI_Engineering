# Recomendación — mini-benchmark (ejecución 2026-11-30)

## Caso de uso elegido

Soporte y tutoría del bootcamp AI Engineering: respuestas cortas con tono empático, clasificación de consultas de alumnos, resúmenes de contenido y salidas JSON para perfiles de aprendizaje.

## Modelo recomendado para producción

`gemini-3.5-flash-lite` como modelo por defecto en los flujos interactivos del bootcamp (chat de soporte, resúmenes y generación de JSON).

## Trade-off principal

En la ejecución del benchmark, `gemini-3.5-flash-lite` tuvo una latencia media de **638 ms** frente a **7 318 ms** de `gemini-3.1-flash-lite` (~11× más rápido), con ventajas muy marcadas en todas las tareas (entre ~6× y ~24×). Los tokens de salida fueron casi iguales (36,6 vs 37,0). La calidad percibida fue equivalente; la diferencia está en el tiempo de respuesta, y en que `gemini-3.1-flash-lite` tuvo un pico de 21 s en la primera llamada.

## Riesgo o condición

La latencia de un mismo modelo cambia según la hora y la carga: el 30/11 `gemini-3.1-flash-lite` pasó de 0,5 s a más de 20 s y devolvió `503 UNAVAILABLE` en otra ejecución. Conviene repetir el benchmark en otro momento y prever reintentos y un modelo de reserva. En salidas JSON, validar siempre con un parser en Python: en esta ejecución ambos modelos cumplieron el formato, pero no conviene confiar solo en el prompt.

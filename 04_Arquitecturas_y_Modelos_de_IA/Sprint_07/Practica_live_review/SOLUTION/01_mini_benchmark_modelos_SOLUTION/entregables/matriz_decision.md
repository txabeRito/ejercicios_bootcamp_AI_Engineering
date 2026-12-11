# Matriz de decisión — mini-benchmark (ejecución 2026-11-30)

Benchmark: `output/benchmark_20261130_133905.csv` · Temperatura 0.3 · Modelos: `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`

| Pregunta (id) | Modelo ganador | Por qué (latencia + calidad) | Calidad 1–5 |
|---------------|----------------|------------------------------|-------------|
| soporte_bootcamp | gemini-3.5-flash-lite | Tono cercano y 2 frases; responde en 861 ms frente a 21 017 ms (~24×). `gemini-3.1-flash-lite` promete revisar el fallo, algo que un asistente no puede hacer | 4 |
| clasificar_consulta | gemini-3.5-flash-lite | Ambos aciertan la categoría (`TECNICO` y `TÉCNICO`), pero 3.5 es ~6× más rápido (524 ms vs 3359 ms). Cuidado: la tilde cambia entre modelos | 5 |
| resumen_sprint | gemini-3.5-flash-lite | Tres viñetas completas en ambos; 3.5 responde en 663 ms frente a 3782 ms (~6× más rápido) | 5 |
| json_perfil | gemini-3.5-flash-lite | JSON válido sin markdown en ambos; 725 ms frente a 4241 ms (~6× más ágil) | 5 |
| limite_futbol | gemini-3.5-flash-lite | Rechaza el dominio como pide el prompt; 416 ms frente a 4191 ms. El 3.1 es más breve (11 tokens vs 22) | 5 |

**Conclusión en una frase:** `gemini-3.5-flash-lite` gana en las 5 tareas con la misma calidad o mejor y una latencia media de 638 ms frente a 7 318 ms; solo en brevedad del caso límite `gemini-3.1-flash-lite` fue más escueto.

# Informe de benchmark — evaluador de modelos

- Generado: 2026-11-30T13:45:34.758229+00:00
- Temperatura: 0.3
- Modelos: gemini-3.5-flash-lite, gemini-3.1-flash-lite
- CSV: `benchmark_ejemplo.csv`

## Latencia media (ms)

| Modelo | Runs OK | ms media | out tokens media |
|--------|---------|----------|------------------|
| gemini-3.5-flash-lite | 5 | 675 | 35.2 |
| gemini-3.1-flash-lite | 2 | 19053 | 55.0 |

## Errores

- `clasificar` × `gemini-3.1-flash-lite`: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}
- `json` × `gemini-3.1-flash-lite`: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}
- `limite` × `gemini-3.1-flash-lite`: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}

## Siguiente paso

Revisa respuestas en el CSV y asigna calidad 1–5 en una muestra.
Documenta la decisión de modelo para cada caso de uso.

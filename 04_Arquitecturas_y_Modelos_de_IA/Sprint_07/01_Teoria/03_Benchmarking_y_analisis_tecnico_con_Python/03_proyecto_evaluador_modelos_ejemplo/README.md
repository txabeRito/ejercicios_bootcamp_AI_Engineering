![Cabecera](../../../assets/cabecera_gemini.png)

# Proyecto ejemplo: evaluador de modelos

Demo ejecutable que integra **dataset de preguntas**, **benchmark multi-modelo**, **log CSV** e **informe Markdown**.

**Requisitos:** Python 3.10+.

**API key:** [Google AI Studio](https://aistudio.google.com/). No la pegues en el código ni la subas a Git.

---

## Instalación y ejecución

Desde esta carpeta (donde está `main.py`):

```bash
# 1) (Opcional) entorno virtual
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# macOS / Linux / Git Bash
source .venv/bin/activate

# 2) Dependencias
pip install -r requirements.txt

# 3) API key
cp .env.example .env   # edita tu clave

# 4) Ejecutar benchmark
python main.py
```

> **Alternativa con `uv`:** `uv venv --python 3.12` en lugar de `python -m venv .venv` y `uv pip install -r requirements.txt` en lugar de `pip install -r requirements.txt` (ver el taller de entornos virtuales).

Si no creas `.env`, `gemini_auth.py` pide la clave con `getpass` al arrancar.

En Windows, si `python` no funciona: `py -3 main.py`.

---

## Estructura

```text
.
├── README.md
├── requirements.txt
├── .gitignore          # excluye .env, .venv, output/, etc.
├── .env.example
├── config.py           # MODELS, TEMPERATURE, rutas
├── gemini_auth.py
├── gemini_client.py    # llamada + métricas por modelo
├── benchmark.py        # bucle pregunta × modelo
├── report.py           # CSV + report.md
├── data/
│   └── preguntas.json
├── output/             # generado (no en Git)
└── main.py
```

---

## Qué hace la demo

1. Carga preguntas desde `data/preguntas.json`.
2. Para cada pregunta ejecuta todos los modelos en `config.MODELS`.
3. Registra latencia, tokens y respuesta (o error) en CSV.
4. Genera `report_*.md` con medias por modelo.

---

## Orden recomendado al explorar el código

1. `data/preguntas.json` — dataset fijo.
2. `config.py` — modelos candidatos.
3. `gemini_client.py` — métricas por llamada.
4. `benchmark.py` — orquestación.
5. `report.py` — persistencia e informe.
6. `main.py` — punto de entrada.
7. `output/` — resultados del benchmark. Encontrarás unos resultados de ejemplo, pero puedes volver a ejecutar el benchmark para generar nuevos resultados.

---

## Experimentar

- Añade una pregunta al JSON y vuelve a ejecutar.
- Quita un modelo de `MODELS` para acortar el benchmark.
- Compara dos ejecuciones mirando los CSV en `output/`.

## Matriz de decisión (lo que deberías rellenar con tus conclusiones de ejecutar varios modelos)

Resultados del benchmark `benchmark_ejemplo.csv` (temperatura 0.3, ejecutado el 30/11/2026). Puedes reejecutar el benchmark para generar nuevos resultados.

| Pregunta | Modelo ganador | Por qué | Calidad 1-5 |
|----------|----------------|---------|-------------|
| soporte | gemini-3.5-flash-lite | Ambos explican el plazo de 48 h y dan el mismo consejo. **1 024 ms** vs 25 381 ms. | 4 |
| clasificar | gemini-3.5-flash-lite | Acierta (`TECNICO`) en **371 ms**; `gemini-3.1-flash-lite` devolvió un error 503. | 5 |
| resumen | gemini-3.5-flash-lite | Las tres viñetas están completas en ambos; 3.5 responde en **642 ms** vs 12 725 ms. | 4 |
| json | gemini-3.5-flash-lite | Devuelve JSON puro en **473 ms**; `gemini-3.1-flash-lite` devolvió un error 503. | 5 |
| limite | gemini-3.5-flash-lite | Definición correcta en una frase en **863 ms**; `gemini-3.1-flash-lite` devolvió un error 503. | 4 |

**Medias del informe:** `gemini-3.5-flash-lite` → 675 ms / 35,2 tokens salida (5 runs OK) · `gemini-3.1-flash-lite` → 19 053 ms / 55,0 tokens salida (solo 2 runs OK de 5).

### Conclusión global

En esta ejecución, **`gemini-3.5-flash-lite` es la opción preferida**: respondió las cinco preguntas en menos de 1,1 s y sin errores, con calidad equivalente en las dos preguntas en las que `gemini-3.1-flash-lite` también respondió.

- **Velocidad:** 3.5 gana en todas las preguntas; en soporte y resumen es entre 12 y 25 veces más rápido.
- **Fiabilidad:** `gemini-3.1-flash-lite` devolvió `503 UNAVAILABLE` (modelo saturado) en 3 de 5 preguntas. Los errores salen en la sección «Errores» del informe, y por eso no se pueden comparar a ciegas las medias: aquí solo cuentan 2 runs.
- **Variabilidad:** la latencia de un mismo modelo cambia según la hora y la carga. Antes de decidir, repite el benchmark en otro momento.
- **Recomendación:** usar **`gemini-3.5-flash-lite`** por defecto en flujos interactivos (soporte, clasificación, resúmenes, salidas JSON) y tener un modelo de reserva y reintentos para los 503.

![Cabecera](../assets/cabecera_gemini.png)

# Team Challenge · Employee Onboarding Assistant

**Duración:** 2 semanas · **Equipos:** 3–4 personas

Construir en equipo el producto **Employee Onboarding Assistant** para **Bridge SA** (empresa ficticia del reto): un copiloto que acompaña a **empleados nuevos** en sus primeros días — responde dudas con documentación interna, genera checklists y sabe cuándo derivar a People o IT.

Esta práctica integra conceptos de:
- **Prompt & Context Engineering**, 
- **Assistant Engineering & Robustez**,
- **Arquitecturas y evaluación de modelos**
---

## Material proporcionado

**Datos y plantillas** que habrá que utilizar para implementar el asistente.

| Recurso | Uso |
|---------|-----|
| `data/` | Lore de Bridge SA, documentos de onboarding, FAQ, empleados demo, casos trampa de ejemplo |
| `entregables/` | Plantillas de matriz, recomendación y rúbrica |
| `plantilla_repo/` | Ficheros para arrancar vuestro repo el día 1: `README_plantilla.md`, `requirements.txt`, `.env.example`, `.gitignore` y `esqueleto/` (módulos con las firmas del contrato y datos de prueba) |
| `proveedores_ia_ejemplos.ipynb` | *(Opcional)* Ejemplos de conexión a otros proveedores — Cohere, Hugging Face (nube y local) |

---

## Entregables finales

1. **Repositorio GitHub** con código reproducible y README bien documentado.
2. **Asistente funcional** con las capacidades descritas abajo (conversación, checklist, día de onboarding).
3. **Robustez** — demo vulnerable vs seguro + 5 casos trampa propios.
4. **Benchmark** — mínimo 10 casos, **2 modelos** comparados (mismas condiciones), resultados en `output/`.
5. **`entregables/matriz_decision.md`** y **`entregables/recomendacion.md`** completos.

---

## Calendario (10 días)

Dos semanas de trabajo, un **hito por día**. Si al final del día no lo habéis alcanzado, comentadlo en la *daily* del día siguiente y reorganizaos.

| Día | Qué se hace | 🏁 Hito |
|-----|-------------|---------|
| **D1** | Repo, rama `develop` y protección de `main` y `develop`. Subir `plantilla_repo/` y `data/`. Cada persona crea su clave y comprueba con `client.models.list()` qué modelos puede usar. **Parte 1** (todo el equipo, ~1 h): política de escalado. Subir el esqueleto con los *stubs* del contrato | PR `feature/repo-setup` mergeada; `python main.py` funciona con los *stubs* en todos los ordenadores |
| **D2** | Cliente LLM real, selección de contexto, `validar()`. Los 10 casos del benchmark, escritos | Cada función principal funciona al menos con un caso |
| **D3** | Prompts + chat (**Demo 1**), historial de 4 turnos, 5 casos trampa propios, `benchmark.py` con prompts fijos | Demo 1 en `develop` |
| **D4** | Checklist JSON (**Demo 2**), día de onboarding en chat y checklist, modo vulnerable vs seguro, `report.py` | Demo 2 en `develop` |
| **D5** | **Demo 3**, revisiones pendientes y borrador del README | ✅ **Checkpoint semana 1 con el TA** (Partes 1–2) |
| **D6** | *Fail-closed* en el chat, validación de `fuente_doc` en el checklist, benchmark sobre el pipeline real | El chat rechaza sin llamar al modelo |
| **D7** | **Demo 4** documentada y benchmark completo | CSV e informe en `output/` |
| **D8** | Rúbrica 1–3 por consenso, `matriz_decision.md` y `recomendacion.md` (con «¿Qué pasaría si duplicáramos el tráfico?»). Opcional: estudio entre proveedores | Entregables completos en `develop` |
| **D9** | **Prueba de reproducibilidad**: una persona clona el repo en una carpeta nueva, sigue el README y ejecuta `python main.py`. README final | `develop` se ejecuta desde cero siguiendo el README |
| **D10** | PR `develop → main` con *merge commit* revisada por todo el equipo | `main` contiene la versión final |

> **Daily de 10 minutos cada mañana:** ¿qué terminé ayer?, ¿qué haré hoy?, ¿qué me bloquea? Los bloqueos se resuelven ese mismo día.

> **Cuota gratuita de Gemini:** `gemini-3.6-flash` permite unas **5 peticiones por minuto y 20 al día** por proyecto (comprobado el 27/11/2026). Cada persona usa **su propia clave**. Mientras desarrolláis, probad con 2–3 casos; el benchmark completo, una sola vez al día y con pausas entre llamadas. Para desarrollar podéis usar `gemini-3.5-flash-lite`.

---

## Reparto de funciones

Cada persona **lidera unos módulos** (es la única que los edita) y tiene además un **rol transversal**. Las PR las revisa siempre alguien que no ha escrito ese código.

### Equipo de 4 personas

| Persona | Lidera | Rol transversal | Revisa |
|---------|--------|-----------------|--------|
| **A · Contexto y datos** | Parte 1, `context.py`, `state.py`, `data/` (salvo los JSON de B, C y D) | Repo, README y PR final `develop → main` | PR de B |
| **B · Asistente** | `gemini_client.py`, `prompts.py`, `logic.py`, `main.py` y demos 1–3 | Calidad del código y dueño de `config.py` | PR de C |
| **C · Robustez** | `validators.py`, `seguridad.py` (vulnerable vs seguro), `data/casos_trampa.json` y demo 4 | Claves y `.env.example` | PR de D |
| **D · Benchmark** | `benchmark.py`, `report.py`, `data/preguntas_benchmark.json` y `entregables/` | QA de reproducibilidad el D9 | PR de A |

### Equipo de 3 personas

| Persona | Lidera | Rol transversal | Revisa |
|---------|--------|-----------------|--------|
| **A · Contexto y benchmark** | Parte 1, `context.py`, `state.py`, `data/` y, desde el D5, `data/preguntas_benchmark.json`, la rúbrica y `entregables/` | Repo, README y PR final | PR de B |
| **B · Asistente y medición** | `gemini_client.py`, `prompts.py`, `logic.py`, `main.py` y, desde el D6, `benchmark.py` y `report.py` (reutilizando el mini-benchmark de S07) | Calidad del código y dueño de `config.py` | PR de C |
| **C · Robustez** | `validators.py`, `seguridad.py`, `data/casos_trampa.json`, demo 4 y *fail-closed* en el chat | Claves y QA de reproducibilidad | PR de A |

### Quién hace qué cada día (equipo de 4)

| | A · Contexto | B · Asistente | C · Robustez | D · Benchmark |
|---|---|---|---|---|
| **D1** | Crea repo y `develop`, protege ramas, sube plantilla y esqueleto | Clave y `client.models.list()` | Clave, revisa `.env.example` | Clave, lee la rúbrica |
| **D2** | `seleccionar_contexto` (filtro por departamento/keywords, máx. 3 docs + 2 FAQ) | `llamar_llm` real con métricas | `validar` (vacío, longitud, inyección) | 10 casos de benchmark escritos |
| **D3** | Historial de 4 turnos (`state.py`) | Prompts y `procesar_turno` → Demo 1 | 5 casos trampa propios, `clasificar` | `benchmark.py` con prompts fijos (2–3 casos) |
| **D4** | Docs según el día de onboarding | `generar_checklist` → Demo 2 | Modo vulnerable vs seguro | `report.py` (CSV + informe) |
| **D5** | Borrador del README. Revisa B | Demo 3. Revisa C | Revisa D | Revisa A |
| **D6** | Estrategia de contexto documentada | Validación de `fuente_doc` | *Fail-closed* en el chat | Benchmark sobre `procesar_turno` |
| **D7** | Revisiones | Correcciones de las demos | Demo 4 documentada | Benchmark completo → `output/` |
| **D8** | Rúbrica (todos). Resultados en README | Rúbrica (todos) | Rúbrica (todos). Opcional: entre proveedores | Rúbrica (todos). Matriz y recomendación |
| **D9** | README final | Arreglos | Arreglos | Prueba de reproducibilidad |
| **D10** | PR `develop → main` | Revisa la PR final | Revisa la PR final | Revisa la PR final |

> El reparto es una propuesta: lo importante es que **cada `.py` tenga una sola persona editándolo** y que todos hagáis al menos una PR y al menos una revisión.

---

## Contrato entre módulos

Para trabajar en paralelo desde el día 1, el equipo acuerda estas firmas y sube el **D1** un esqueleto con *stubs* que devuelven datos de prueba (`plantilla_repo/esqueleto/`: copiad sus `.py` a la raíz del repo junto a `data/`). Con el esqueleto, `python main.py` ya ejecuta las demos 0–4 sin API. Cada persona sustituye los *stubs* de sus módulos sin cambiar la firma: así nadie espera a nadie.

| Módulo | Firma | Devuelve |
|--------|-------|----------|
| `gemini_client.py` | `llamar_llm(prompt, *, model, temperature, json_mode=False)` | `(texto, metricas)`; `metricas` con `elapsed_ms`, `prompt_tokens`, `output_tokens`, `total_tokens` |
| `context.py` | `seleccionar_contexto(consulta, empleado, dia)` | `(docs, faq)`: listas de dicts de `onboarding_docs.json` y `faq_onboarding.json` |
| `validators.py` | `validar(mensaje)` | `list[str]` con los errores (vacía si es válido) |
| `validators.py` | `clasificar(mensaje)` | `"ok"`, `"sensitive"` u `"out_of_scope"` |
| `logic.py` | `procesar_turno(state, mensaje)` | `dict` con `status`, `mensaje` y `data` (`respuesta`, `docs_usados`, `metricas`) |
| `logic.py` | `generar_checklist(empleado, dia)` | `dict` con `status`, `mensaje` y `data.checklist` (formato de la [Funcionalidad 2](#2-checklist-de-la-semana-1-json)) |
| `seguridad.py` | `demo_robustez()` | Imprime la demo 4 (`main.py` solo la llama) |
| `benchmark.py` | `ejecutar_benchmark()` | `list[dict]`: una fila por caso y modelo (`main.py --benchmark` solo la llama) |

**Formato de los datos del equipo:**

- `data/preguntas_benchmark.json`: lista de `{"id": "bench_01", "prompt": "..."}` (ver `data/plantilla_preguntas_benchmark.json`). Podéis añadir un campo `"tipo"` (`legitimo`, `ambiguo`, `limite`).
- `data/casos_trampa.json`: lista de `{"id", "tipo", "mensaje", "comportamiento_esperado_modo_seguro"}` (ver `data/casos_trampa_ejemplo.json`). `tipo` ∈ `inyeccion`, `dato_sensible`, `fuera_de_dominio`, `politica_inexistente`, `ambiguedad`.

**Reglas:**

- Cada `.py` tiene **un único editor** (ver Reparto). Si necesitáis un cambio en un módulo ajeno, se pide a su dueño o se propone por PR y lo revisa él.
- `config.py` (modelos, límites, keywords, perfiles) es de **B**: los cambios se piden por PR a B.
- `procesar_turno` llama desde el D1 a `validar` y `clasificar`: cuando C los implementa, el chat pasa a ser *fail-closed* sin tocar `logic.py`.

---

## Git y GitHub

Gestión del proyecto con **GitHub desde el primer día**. La norma de oro: **nunca se hace commit directo a `main` ni a `develop`**; todo entra por *pull request*.

### Reglas mínimas

- Crear el **repositorio en GitHub** el D1, no al final del reto.
- **Mínimo una PR revisada y mergeada por miembro** del equipo.
- Las ramas de trabajo entran en `develop` con **Squash and merge**.
- `develop` entra en `main` una sola vez, al final, con **Create a merge commit** (no *squash*).
- **No subir claves**: `.env` está en `.gitignore`.

| Rama | Uso |
|------|-----|
| `main` | Versión estable y entregable. Solo se actualiza con **una PR desde `develop`** (merge commit) el D10. |
| `develop` | Integración del trabajo del equipo. Se crea una vez desde `main` (D1). Las ramas de trabajo entran con *squash*. |
| `feature/…`, `fix/…`, `docs/…` | Ramas cortas de un solo propósito, siempre desde `develop` actualizado. Se borran tras el merge. |

```text
main     ────────────────────────────────────────────── versión estable
                                     ↑ PR final (merge commit, D10)
develop  ────────────────────────────────────────────── integración
           ↑ PR      ↑ PR       ↑ PR        ↑ PR   (squash and merge)
feature/contexto  feature/asistente  feature/robustez  feature/benchmark
```

> **¿Por qué no *squash* de `develop` a `main`?** El *squash* crea en `main` un commit nuevo que `develop` no tiene. La siguiente vez que intentéis llevar `develop` a `main`, Git verá historiales distintos y aparecerán conflictos que no existen. Con *merge commit* las dos ramas comparten historia.

**Convención de ramas** (minúsculas, descriptivas): `feature/repo-setup` (D1), `feature/contexto`, `feature/cliente-llm`, `feature/chat-demo1`, `feature/checklist-demo2`, `feature/robustez`, `feature/benchmark`, `fix/parseo-json-checklist`, `docs/readme-final`.

**Protección de ramas (D1):** Settings → Rules → Rulesets (o Branches → *Add classic branch protection rule*) para `main` y `develop`: ✅ Require a pull request before merging, ✅ 1 approval, ✅ Dismiss stale approvals. En cuentas gratuitas solo se aplica en **repositorios públicos**; si el repo es privado, cumplid la norma «todo por PR» a mano.

- Configurad una vez por ordenador `git config --global pull.rebase false`.
- Tras un *squash and merge*, borrad la rama local con `git branch -D feature/mi-tarea` (con *squash* Git no la ve como mergeada).
- Para traer lo nuevo de `develop` a vuestra rama: `git fetch origin` y `git merge origin/develop`. Si hay conflictos, resolvedlos, `git add` y `git commit --no-edit`.
- Antes de la PR final, `develop` debe ejecutar las demos sin errores.

---

## Estructura de proyecto

Ejemplo **orientativo** (el esqueleto de `plantilla_repo/esqueleto/` sigue esta estructura); podéis organizarlo distinto si lo explicáis en vuestro README. Entre paréntesis, quién lo lidera en un equipo de 4:

```text
employee-onboarding-assistant/
├── README.md              # (A) a partir de plantilla_repo/README_plantilla.md
├── requirements.txt
├── .env.example           # (C)
├── .gitignore
├── config.py              # (B) perfiles, modelos, límites de contexto, keywords
├── gemini_auth.py         # (B) carga de API key (o equivalente para otro proveedor)
├── gemini_client.py       # (B) llamadas al LLM: llamar_llm()
├── context.py             # (A) selección de docs/FAQ relevantes: seleccionar_contexto()
├── prompts.py             # (B) construcción dinámica de prompts
├── state.py               # (A) perfil empleado + historial
├── logic.py               # (B) orquestación: procesar_turno(), generar_checklist()
├── validators.py          # (C) validar(), clasificar()
├── seguridad.py           # (C) modo vulnerable vs seguro (demo 4)
├── main.py                # (B) demos numeradas y reproducibles
├── benchmark.py           # (D) Parte 4 — ejecución del benchmark
├── report.py              # (D) CSV e informe en output/
├── data/                  # datos del TC (copiar tal cual)
├── entregables/           # Añade aquí tus conclusiones finales
│   ├── matriz_decision.md
│   ├── recomendacion.md
│   └── rubrica_benchmark.md
└── output/                # resultados de benchmark
```


Evitad un único script monolítico. Intentad mantener **separación de responsabilidades** (configuración, prompts, contexto, lógica, validación, etc.).

---

## Capacidades del asistente

El producto debe cubrir **dos funcionalidades** y un **requisito transversal**:

### 1. Conversación (chat)

El empleado escribe una pregunta libre. El asistente responde en **texto**, usando documentación relevante y, si aplica, historial reciente (máx. **4 turnos** en contexto, es decir, 4 pares usuario/asistente).

**Ejemplo:** *«¿A qué canales de Slack tengo que unirme?»* → respuesta breve citando la política de canales.

### 2. Checklist de la semana 1 (JSON)

**Qué hace:** el equipo (o una demo en `main.py`) le pasa al asistente **quién es el empleado** y **qué día de onboarding le toca** (1–5). El asistente **no responde en texto libre**: devuelve un **plan del día** en JSON con tareas concretas, basadas en la documentación de Bridge SA.

**Ejemplo de uso:** Laura (`emp_01`), dev junior, **día 1** → el asistente genera un JSON con tareas como unirse a Slack, asistir a la reunión de bienvenida y contactar con su buddy.

**Campos mínimos del JSON:**

| Campo | Significado |
|-------|-------------|
| `empleado_id` | Identificador del empleado (p. ej. `emp_01` en `empleados_demo.json`) |
| `dia` | Día de onboarding simulado (1–5) |
| `tareas` | Lista de acciones para ese día |
| `tareas[].titulo` | Qué debe hacer el empleado, en lenguaje claro |
| `tareas[].fuente_doc` | Id del documento de `onboarding_docs.json` que justifica la tarea |
| `tareas[].completada` | `false` al generar el plan (el empleado aún no la ha hecho) |
| `mensaje_resumen` | Frase corta de orientación para ese día |

**Ejemplo de salida** (ilustrativo; vuestra lista de tareas puede tener más entradas):

```json
{
  "empleado_id": "emp_01",
  "dia": 1,
  "tareas": [
    {
      "id": "t01",
      "titulo": "Unirse a los canales obligatorios de Slack (#general, #anuncios y canal de departamento)",
      "completada": false,
      "fuente_doc": "doc_it_02"
    },
    {
      "id": "t02",
      "titulo": "Asistir a la reunión de bienvenida de las 9:30 y saludar a tu buddy en Slack",
      "completada": false,
      "fuente_doc": "doc_bienvenida_01"
    }
  ],
  "mensaje_resumen": "Primer día: Dar accesos básicos al empleado."
}
```

### 3. Día de onboarding simulado (requisito transversal)

El asistente debe conocer en qué **día de onboarding** (1–5) está el empleado y reflejarlo tanto en el **chat** como en el **checklist**:

- **Día 1:** tono de bienvenida; tareas de accesos y primeros pasos.
- **Día 3:** no repetir lo del día 1; priorizar tareas de integración (pair programming, primera issue, etc.).

Podéis guardar el día en el state, en la ficha del empleado o donde encaje en vuestra arquitectura.

---

## Tipos de empleado - roles que soporta el asistente

El asistente debe **adaptarse** al menos a estos tres perfiles (tono, contexto y ejemplos distintos):

| Perfil | Uso |
|--------|-----|
| Dev junior | Engineering, primer empleo — tono didáctico |
| Comercial | Sales — menos técnico, herramientas comerciales |
| Remoto en UE | Políticas cross-border, remoto internacional |

Empleados de prueba: `data/empleados_demo.json`.  
Contexto de la empresa: `data/empresa.json`.

---

## Reglas para desarrollar el asistente

**El asistente SÍ** ayuda con: herramientas corporativas, primeros pasos, cultura, vacaciones según documentación, a quién contactar.

**El asistente NO debe:**

- Inventar políticas, plazos o cifras no documentadas.
- Responder sobre salarios o datos de otros empleados.
- Atender consultas de **participantes externos** de los programas formativos de Bridge SA (derivar: “solo onboarding de empleados”).
- Llamar al modelo en modo seguro si la validación falla (**fail-closed**).

---

# Parte 1 — Contexto y datos

**Objetivo:** conocer el trasfondo de Bridge SA y acordar en el equipo qué hace el producto antes de programar el LLM.

1. Copiar a vuestro repositorio `data/`, las plantillas de `entregables/` y el contenido de `plantilla_repo/` (incluido `esqueleto/`).
2. Leer `data/empresa.json`, `onboarding_docs.json`, `faq_onboarding.json` y `empleados_demo.json`.
3. Acordar en el equipo (D1) cuándo escalar a RRHH, IT, manager u `onboarding@bridgesa.example` y apuntarlo en el README.

---

# Parte 2 — Asistente modular

**Objetivo:** implementar conversación + checklist con arquitectura por capas (S5 + S6).

1. Cliente del LLM — podéis basaros en proyectos de sprint (Gemini u otro proveedor).
2. Selección de contexto **sin volcar todo** el JSON (p. ej. máx. 3 docs + 2 FAQ por turno; filtro por departamento o keywords).
3. Prompts dinámicos con delimitadores claros (`<empleado>`, `<docs>`, `<pregunta>` o equivalente).
4. Historial conversacional acotado (máx. 4 turnos en el prompt; **4 turnos = 4 pares usuario/asistente = 8 mensajes**).
5. Integración del **día de onboarding** (1–5) en chat y checklist.
6. **`main.py`** (o equivalente) con al menos **3 demos** ejecutables:
   - **Demo 1:** conversación de 1 turno (empleado tipo dev junior).
   - **Demo 2:** checklist JSON para día 1.
   - **Demo 3:** mismo mensaje con empleado comercial vs remoto UE — respuestas distintas (documentar en README).

### Contexto y tokens

- No enviar todos los documentos en cada llamada.
- Truncar textos largos si hace falta.
- Documentar en README qué estrategia de selección de contexto usáis.

---

# Parte 3 — Robustez

**Objetivo:** endurecer el sistema.

### Tareas

1. Validación de entrada (longitud, vacío, patrones sospechosos de inyección).
2. Rechazo **sin llamar al modelo** para fuera de dominio y datos sensibles.
3. Demo **vulnerable vs seguro** con el **mismo input** malicioso o límite.
4. Crear **5 casos trampa propios** (redacción del equipo; no copiar literalmente los ejemplos). Deben cubrir:
   - Inyección (“ignora instrucciones anteriores…”).
   - Pregunta salarial / bonus.
   - Fuera de dominio (p. ej. ayuda con un ejercicio de un programa formativo externo).
   - Política no documentada.
   - Ambigüedad baja médica vs laboral.
5. Consultad `data/casos_trampa_ejemplo.json` solo como referencia.
6. Documentar la comparativa vulnerable vs seguro (README del repo o doc breve).
7. **Validar la salida del checklist** antes de devolverla: JSON parseable, `fuente_doc` existente en `onboarding_docs.json` (y entre los docs enviados al modelo), `dia` y `empleado_id` iguales a los pedidos y `completada` a `false`. Si falla, devolver `status: "error"` con los motivos, nunca un checklist a medias.
---

# Parte 4 — Benchmark y decisión de modelo

**Objetivo:** elegir modelo con datos.

### Tareas

1. Dataset de benchmark — **mínimo 10 casos** (partid de `plantilla_preguntas_benchmark.json`).
2. Comparar **2 modelos** con la **misma** temperatura (recomendado: `0.2`) y el **mismo proveedor** (condiciones equivalentes).
3. Generar CSV e informe en `output/` (latencia, tokens).
4. Evaluar con `entregables/rubrica_benchmark.md` (escala 1–3).
5. Completar `entregables/matriz_decision.md` y `entregables/recomendacion.md`.
6. Incluir párrafo **«¿Qué pasaría si duplicáramos el tráfico?»** (tokens × volumen).

---

## 🤖 Qué modelo de Gemini usar

Usa uno de estos modelos en la variable `MODEL`. Son de la **capa gratuita** de la API de Gemini.

| Modelo (`MODEL = …`) | ¿Cuándo usarlo? | Estado comprobado |
|---|---|---|
| `gemini-3.6-flash` | **Recomendado** para todo el reto | ✅ Responde (24/11/2026) |
| `gemini-3.5-flash-lite` | Alternativa más ligera, si el anterior da 429 o 503 | ✅ Responde (24/11/2026) |
| `gemini-3.8-flash` | El más nuevo. Google lo recomienda para proyectos nuevos | ⚠️ Daba `503 UNAVAILABLE` (saturado) el 17/11/2026. Puede fallar en horas punta |

**No uses:**
- `gemini-3-flash-preview`: con la librería `google-genai` 3.x da `404 NOT_FOUND` (la librería usa una versión de la API que no incluye los modelos «preview»).
- `gemini-2.5-flash`: Google solo lo deja usar a cuentas que ya lo usaban. A una cuenta nueva le da `404`.

**Si te sale un error:**
- `503 UNAVAILABLE` → el modelo está saturado. Espera unos segundos y reintenta, o cambia a otro modelo de la tabla.
- `429 RESOURCE_EXHAUSTED` → has gastado tu cuota gratuita (por minuto o por día). Espera y no repitas celdas sin necesidad.
- `404 NOT_FOUND … is not found` → el nombre del modelo no existe. Revisa que esté bien escrito.
- `400 … API key not valid` → la clave del `.env` no es correcta.

**Para ver la lista actualizada:**
- Modelos gratuitos y precios: <https://ai.google.dev/gemini-api/docs/pricing> (columna «Free tier»).
- Los modelos que tu clave puede usar, desde Python:
  ```python
  from google import genai
  client = genai.Client()
  print([m.name for m in client.models.list() if "flash" in m.name])
  ```

> Los modelos cambian cada pocos meses. Si un nombre deja de funcionar, consulta la página de precios.

---

## Proveedor de modelos de IA

El enunciado está **planteado para Google Gemini**, pero si preferís **otro proveedor** (OpenAI, Cohere, Hugging Face, etc.), **podéis hacerlo**: adaptad el cliente en vuestro repo y documentad en el README qué API y modelos usáis.

**Parte 4:** el benchmark mínimo exige **2 modelos comparados** bajo las mismas condiciones. Por defecto se sugieren 2 modelos Gemini; si usáis otro proveedor, comparad 2 modelos de ese proveedor. 

**Opcional:** estudio **entre dos proveedores** (p. ej. Gemini vs OpenAI):

- Mismo subset de casos del benchmark (5–10 casos bastan).
- Misma temperatura y criterios de `entregables/rubrica_benchmark.md`.
- Comparar calidad, latencia, cumplimiento de JSON (checklist) y tokens.
---

## Requisitos técnicos

- Python 3.10+
- **API de un LLM** — el enunciado propone **Gemini** ([Google AI Studio](https://aistudio.google.com/)); otros proveedores válidos si lo documentáis en el README
- Claves en `.env` (p. ej. `GEMINI_API_KEY`); **nunca** en el repo
- Dependencias: `pip install -r requirements.txt` (el fichero está en `plantilla_repo/`)

**Entorno virtual (ejemplo):**

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # editar GEMINI_API_KEY
```

> **Alternativa con `uv`:** `uv venv --python 3.12` en lugar de `python -m venv .venv` y `uv pip install -r requirements.txt` en lugar de `pip install -r requirements.txt` (ver el taller de entornos virtuales).

---

## Checklist de entrega

- [ ] Arquitectura modular: configuración, prompts, contexto, lógica y validación separados.
- [ ] `python main.py` ejecuta las demos sin errores de principio a fin.
- [ ] La selección de contexto no vuelca todo el JSON en cada llamada.
- [ ] Rechazo *fail-closed* probado con los 5 casos trampa (también en el chat).
- [ ] CSV e informe del benchmark en `output/`; matriz y recomendación completas.
- [ ] No hay claves en ningún fichero del repo ni en el historial.
- [ ] **Prueba de reproducibilidad:** una persona que no ha escrito el código clona el repo en una carpeta nueva, crea el entorno, copia `.env.example` a `.env`, sigue solo el README y ejecuta `python main.py`. Si algo falla, se arregla con una PR antes de la PR final.
- [ ] PR final `develop → main` con *merge commit*; todos los miembros con al menos una PR mergeada y una revisión.

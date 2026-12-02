# Sesion de dudas: Modularización, prompts y validación

**Sesion:** Sesion de dudas · **Sprint:** S05 · **Fecha:** 30/11/2026 · **Profesor:** Teaching Assistant AI Engineering

> Clase impartida por Teaching Assistant AI Engineering. Contexto/módulo: no disponible.
> Formato: apuntes breves con timestamps.

---

## 🎯 Ideas claves
- Un script por responsabilidad: si algo se rompe, sabes en qué archivo buscar.
- El prompt llega al modelo como un único string: hay que estructurarlo con **rol**, **tarea** y **delimitadores**.
- Una **tabla de handlers** marca el camino (resumen, traducción, consulta de tiempo) sin cadenas de `if`/`elif`.

---

## 📑 Índice
1. Modularización por responsabilidades
2. Validación de inputs
3. Handlers: marcar el camino
4. Prompts: rol, delimitadores y salida JSON
5. Contexto, historial, tokens y flujo completo

---

## 1. Modularización por responsabilidades  ⏱ 00:04–00:09

Un **script** es un archivo `.py` que se ejecuta de una vez, de arriba abajo. No va por celdas como un notebook. La idea es separar el código en archivos, cada uno con una sola responsabilidad:

- `main.py`: punto de entrada de la aplicación.
- `config.py`: constantes de configuración (modelo, límite de tokens, límite de turnos). Son ajustes estables, aunque se pueden cambiar.
- `prompts.py`: construcción del prompt.
- `logic.py`: flujo de un turno (recibir input, construir prompt, llamar al modelo, tratar la respuesta).
- `state.py`: la memoria del asistente, con datos propios de la conversación actual.
- `validators.py`: validación de inputs.

Si quieres pedir nombre y apellidos en vez de solo el nombre, cambias solo la función de `prompts.py`. Si algo se rompe, sabes dónde mirar.

⚠️ mezclar la construcción del prompt con la lógica del turno hace que cualquier cambio pueda romper todo.

---

## 2. Validación de inputs  ⏱ 00:09–00:11

Validar también es **estandarizar**: defines cómo debe llegar el dato y compruebas que encaja en ese esquema.

La función `validar_consulta` recibe nombre, email y mensaje. Usa `strip()` para descartar cadenas vacías y, a veces, `lower()` para normalizar. Cada regla que falla añade un error a una lista. Si la lista sale vacía, la validación ha pasado. Es mejor un error concreto por regla que un error genérico.

Reglas de ejemplo del formulario:
- Nombre de menos de 2 caracteres → error.
- Email sin `@` → error.
- Mensaje de menos de 10 caracteres → error.

---

## 3. Handlers: marcar el camino  ⏱ 00:12–00:27

Una cadena de `if`/`elif` crece sin fin. Una **tabla de handlers** es un diccionario que relaciona un tipo de petición con la función que la trata. La función `responder_con_handlers` recibe los datos, mira el tipo y deriva el trabajo al camino correspondiente.

| Petición | Camino |
|---|---|
| Resumen de un texto | función de resumen |
| Traducción | función de traducción |
| Consulta del tiempo | llamada a una API externa |

💡 el handler elige el camino; la función de destino define el tipo de dato que devuelve.

---

## 4. Prompts: rol, delimitadores y salida JSON  ⏱ 00:39–00:50

El modelo solo recibe **un bloque de texto**. Para organizarlo usamos delimitadores: instrucciones, rol, tarea y consulta del usuario. La consulta se marca como **dato externo**, nunca como instrucción. Así se reduce el riesgo de inyección de prompt.

No se rellena el prompt con un string pegado a otro. Se construye con la función `build_prompt`, parametrizada por rol y tarea. Un rol de **profe** explica Python a principiantes; un rol de **revisor** revisa código. Con el mismo input, cada rol produce una respuesta distinta.

El Markdown sirve para estructurar el prompt: los encabezados, las negritas y los saltos de línea son caracteres que el modelo interpreta. No hace falta que el modelo responda siempre en Markdown.

Para la salida pedimos **JSON**, para que la respuesta sea consistente. La función de parseo recibe un string y, con `json.loads`, lo convierte en un diccionario de Python. Si falla, devuelve `None`. Si la categoría no existe, también. Solo las respuestas que pasan los filtros se devuelven.

---

## 5. Contexto, historial, tokens y flujo completo  ⏱ 00:52–01:05

El modelo no recuerda nada salvo lo que le pasemos. El **historial** es una lista de diccionarios con `role` (`user` o `model`) y `content`. Con la función de últimos turnos enviamos solo los N más recientes. Lo anterior se **resume** con una llamada aparte al modelo, en una conversación nueva, y ese resumen entra en el prompt. El `state` guarda hechos concretos, como el nombre, la ciudad o la petición original.

El contexto debe ser mínimo para no gastar tokens, pero suficiente para no ser ambiguo.

Los **tokens** son la unidad de cálculo del modelo: no son palabras ni sílabas. Antes de llamar, `count_tokens` estima el coste. Después, `usage_metadata` de la respuesta indica lo consumido.

Flujo básico de un turno: `main` → `validators` (errores) → `prompts` (construye el prompt) → Gemini (responde en JSON) → parseo → handler y selección de la entrada del FAQ → prompt de chat con el perfil de `state`, el extracto, el historial y el último mensaje → Gemini → actualización de historial y state.

📌 la clasificación y el chat son el mismo código, no dos proyectos: el handler decide qué rama usar.

---

## ❓ Dudas resueltas en clase

- **¿Qué significa "parsear" el JSON?** — Pasar el string que devuelve el modelo a un diccionario de Python con `json.loads`; después se accede a las claves que interesan. Es al revés de lo que sonaba al principio.
- **¿El conteo de tokens depende del modelo?** — Sí: son funciones del SDK de cada proveedor. Con Gemini se usa `count_tokens`; otro proveedor tendrá la suya.
- **¿Qué prioridad dar al Deck?** — Primero los Workouts (vídeo y repositorio, con los mismos notebooks). El Deck es material extra para practicar. No se espera completarlo entero, y el porcentaje es solo un indicador orientativo, no el único.

---

## 📅 Pendiente para la próxima sesión

- Mapa conceptual del Sprint 05 traducido a código, con un ejemplo que siga el flujo completo. Se preparará esta semana.
- Project Break 1: proyecto en grupos, por ejemplo un asistente de librería con roles como recomendador o club de lectura, con buenas prácticas de Git y presentación final.

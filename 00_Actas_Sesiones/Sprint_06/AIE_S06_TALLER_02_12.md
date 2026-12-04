# Taller: Desarrollo guiado por especificaciones (SDD)

> Clase impartida por Álex Cárabe. Contexto/módulo: no disponible.
> Sprint S06 · 02/12/2026 · Formato: apuntes breves con timestamps.

---

## 🎯 Ideas claves
- **Spec-Driven Development (SDD)**: la persona escribe el *qué* y el *porqué* en una especificación, y la IA avanza por fases a partir de ella.
- La base es vieja: **Waterfall**, **TDD** y **BDD** ya pedían requisitos, diseño y pruebas antes de programar.
- SDD ahorra teclear código, pero no ahorra leer: hay que revisar cada artefacto que genera la IA.

---

## 📑 Índice
1. Team Challenge 2: asistente de onboarding
2. De Waterfall a TDD y BDD
3. Las fases del SDD
4. Práctica: SDD con un RAG y abstención
5. Cierre: frameworks, contexto y próximos pasos

---

## 1. Team Challenge 2: asistente de onboarding  ⏱ 00:00–00:22

Soraya presentó el enunciado del segundo Team Challenge. Hay que construir un asistente para empleados nuevos de **Bridge S.A.** (empresa ficticia). Responde dudas con la documentación interna, indica las tareas diarias y escala a IT o People cuando hace falta.

Los datos están en `data/`, en archivos JSON que simulan una base de datos. El entregable incluye una matriz de decisión, un benchmark entre modelos de Gemini, el repositorio con su README y la carpeta `output`. Los proveedores de pago son opcionales, como bonus.

Reglas de dominio: el asistente no inventa políticas, no responde sobre salarios, no atiende a participantes externos y no llama al modelo si la validación previa falla. Se entrega el **jueves 17 de diciembre**, en equipos de 3 o 4 personas.

⚠️ ejecutar el proyecto desde cero: un 503 por saturación del modelo es aceptable, pero cualquier otro error no contemplado significa que la solución no está bien resuelta.

---

## 2. De Waterfall a TDD y BDD  ⏱ 00:23–00:38

Álex encuadra la clase como metodologías de programación. Muchas personas que llegan a la IA vienen del desarrollo de software puro y dan por hecho conceptos que no todo el mundo conoce. Sin criterio propio, se improvisa y luego cuesta justificar las decisiones.

- **Waterfall** (1970): requisitos, diseño, programación y pruebas, en cascada. Se consideró rígido, pero sus fases siguen presentes en los *mini-waterfalls* de Scrum.
- **TDD** (*test-driven development*): se escribe el test antes que la función. El ciclo es rojo (falla), verde (pasa con código mínimo) y refactorizar.
- **BDD** (*behaviour-driven development*): los tests se escriben en lenguaje natural, con la forma "dado / cuando / entonces".

💡 el test previo funciona como un ejemplo ejecutable de lo que se espera. La función se escribe hasta que lo cumple y después se optimiza.

---

## 3. Las fases del SDD  ⏱ 00:38–01:01

SDD usa esas ideas con la IA como ejecutora. La persona define qué quiere y por qué, y el resto avanza por fases, cada una con su artefacto en Markdown:

| Fase | Qué produce |
|---|---|
| Constitución | Reglas que no se negocian: stack, tests, idioma, arquitectura |
| Especificación | El qué y el porqué, con requisitos funcionales (RF) verificables |
| Clarificación | La IA pregunta por ambigüedades y la persona decide |
| Plan | Cómo, qué archivos se tocan y qué test cubre cada RF |
| Tareas | Pasos pequeños, cada uno con su criterio de hecho |
| Análisis | Revisa incongruencias entre constitución, spec y plan (en algunos frameworks) |
| Implementar | Por tarea: test en rojo, código en verde y refactor |

La especificación inicial que se mostró era deliberadamente pobre ("quiero ser millonario porque no llego a fin de mes"). Sirve de punto de partida, y la clarificación es la que la convierte en algo usable.

⚠️ la IA predice lo más probable y puede saltarse requisitos o inventar supuestos. Por eso cada fase se revisa antes de pasar a la siguiente.

---

## 4. Práctica: SDD con un RAG y abstención  ⏱ 01:01–01:50

Álex montó el entorno desde la terminal: `venv`, `pip install -r requirements.txt` y una API key gratuita de Gemini copiada desde `.env.example` a `.env`. Como el servicio gratuito se satura con facilidad, se vieron errores 503 durante la clase.

**RAG** (*retrieval-augmented generation*) funciona así:

- El CSV de la agenda cultural de Madrid se trocea en *chunks*.
- Cada *chunk* se convierte en un vector y se guarda en una base vectorial.
- La pregunta también se vectoriza y se recuperan los fragmentos más parecidos.

Al preguntar por el cine de verano gratuito en Hortaleza, el sistema respondió con fuentes. Al preguntar por la capital de Francia, recuperó fragmentos poco relevantes y el modelo no supo responder. Ahí aparece el problema: el modelo se esfuerza en responder aunque no tenga evidencia.

La solución que se especificó es una **abstención**: si la distancia del mejor fragmento supera un umbral configurable, el asistente responde con un mensaje de falta de evidencia y no llama al modelo. Así no se gastan tokens en vano. El umbral por defecto propuesto es 0,5.

Arquitectura según la constitución: la lógica vive en `src/`. `main.py` (terminal) y `app.py` (Streamlit) son capas finas que usan el mismo contrato.

📌 el rango válido del umbral quedó sin cerrar. La clarificación propuso 0 a 1, pero Soraya recordó que la distancia coseno puede llegar hasta 2.

---

## 5. Cierre: frameworks, contexto y próximos pasos  ⏱ 01:50–02:04

Tras la especificación, la IA generó el plan y la lista de tareas, con los archivos afectados y el requisito que cubre cada cambio. Álex advirtió que también puede interpretar mal un parámetro, por ejemplo un umbral escrito entre comillas o con dos valores, así que hay que probarlo.

Sobre herramientas, se mencionaron tres puntos:

- Los frameworks de SDD instalan comandos o *skills* que automatizan las fases. Álex recomendó probar **Spec Kit** y advirtió que el ecosistema cambia rápido.
- El archivo de contexto de la IA es `AGENTS.md`. Claude usa `CLAUDE.md`, que también puede leer `AGENTS.md`.
- Los subagentes son IAs nuevas, sin el sesgo de la sesión, así que pueden revisar con otra mirada.

---

## ❓ Dudas resueltas en clase

- **¿Para qué escribir el test antes?** — Es un ejemplo ejecutable de lo que se espera. Primero se ve fallar (rojo), luego se escribe la función mínima (verde) y por último se refactoriza.
- **¿Se pueden ejecutar las tareas en paralelo con varios agentes?** — Se puede. Álex prefiere ir una a una, porque cada tarea retroalimenta a las siguientes y evita deshacer trabajo.
- **¿Puede dejarse el SDD corriendo de noche?** — Se puede lanzar, pero la IA es probabilística y las empresas necesitan determinismo. Dejarla sola sin leer hace perder el control.

---

## 📅 Pendiente para la próxima sesión

- Team Challenge 2: entrega el jueves 17 de diciembre.
- Sprint 7 empieza mañana (03/12). El Team Challenge se apoya en los sprints 5, 6 y 7.
- Probar Spec Kit y las fases del SDD por cuenta propia (recomendado, no obligatorio).

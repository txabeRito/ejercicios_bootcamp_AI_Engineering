# Taller: Pesos abiertos, proveedores y llamadas a la API

> Clase impartida por Alejandro Cárabe. Sprint 08 · Data Ingestion & Embeddings.
> Sesión: Taller · Fecha: 16/12/2026.
> Formato: apuntes breves con timestamps.

---

## 🎯 Ideas claves
- Los **pesos** son la confianza entre neuronas: se ajustan al entrenar y quedan fijos al publicar el modelo.
- Un **proveedor** cobra el servicio (cómputo, latencia, tokens), no el modelo; con pesos abiertos puedes ejecutarlo en local.
- El modelo da probabilidades por token; la **temperatura** decide si elige lo más probable (0) o se arriesga (1).

---

## 📑 Índice
1. Pesos: la confianza entre neuronas
2. Proveedores y catálogos de modelos
3. Llamadas a la API: embeddings, roles y temperatura
4. Modelos en local: parámetros, MoE y cuantización

---

## 1. Pesos: la confianza entre neuronas  ⏱ 00:04–00:18

Una red neuronal es un conjunto de capas de neuronas conectadas. Cada conexión tiene un **peso**, que indica cuánto se fía una neurona de la anterior. Al principio los pesos se fijan al azar. Cada neurona tiene además un **sesgo** (*bias*), una constante que se suma y que también se reajusta.

Entrenar consiste en comparar la respuesta con la correcta y repartir la culpa hacia atrás. El **gradiente** es ese error repartido, que sirve para mover cada peso un poco. Repetido miles de veces, los pesos acaban capturando **patrones**, no respuestas memorizadas.

Con `2 + 2 = 4` el profesor usa números para simplificar. Con texto, lo que devuelve el modelo es el siguiente token.

Cuando el entrenamiento termina, los pesos quedan fijos. El modelo solo calcula con ellos.

> "la confianza que tiene una neurona respecto a la anterior"

---

## 2. Proveedores y catálogos de modelos  ⏱ 00:19–00:30

Un **proveedor de modelos** entrena y distribuye el LLM y expone un endpoint para llamarlo (Gemini, Claude, OpenAI, Cohere). Hay otros caminos:

- **Hyperscalers cloud**: Amazon Bedrock, Azure AI Studio y Vertex AI (Google). Son los que suelen encontrarse en empresas.
- **Hosting de modelos abiertos**: infraestructura que ejecuta modelos ya publicados, como Groq.
- **Hugging Face**: el **Hub** es el catálogo de modelos. Los **Inference Providers** son servidores que sirven esos modelos y cobran por millón de tokens.

💡 los modelos del Hub son de **pesos abiertos**, no de *open source*. Si quieres ser preciso, di "pesos abiertos".

📌 el proveedor cobra el servicio: cómputo, latencia y tokens por segundo. En local no pagas ese servicio, sino tu propia energía.

---

## 3. Llamadas a la API: embeddings, roles y temperatura  ⏱ 00:31–01:08

**Embeddings**: convierten texto en vectores para buscar por significado. En RAG, la base vectorial y la consulta deben usar **el mismo modelo de embeddings**; si no, las coordenadas no son comparables. Un modelo de *rerank* puntúa después qué documento se parece más.

❌ consultar una base vectorial con un modelo de embeddings distinto al que la indexó.

**Respuesta**: el texto viene como primer elemento de `content`, pero la respuesta trae más datos.

⚠️ no todo lo que devuelve la API es el texto: hay metadatos y también se cuentan tokens.

**Roles** de la lista de mensajes:

- `system`: instrucciones del asistente. Aumenta la probabilidad de cumplirlas, pero no la garantiza.
- `user`: la pregunta.
- `assistant`: una respuesta previa.

**Memoria**: el modelo no recuerda nada entre llamadas. Se guarda la lista de mensajes y se reenvía entera. Añadir la respuesta del `assistant` a esa lista crea la sensación de conversación.

**Temperatura**: con 0 el modelo casi siempre responde lo mismo, porque elige el token más probable. Con valores altos permite elegir entre más opciones. En la demo se usó 0,2 para un asistente de onboarding. Preguntar por la mejor panadería de España con temperatura 0 muestra qué respuesta da el modelo como más probable.

---

## 4. Modelos en local: parámetros, MoE y cuantización  ⏱ 01:10–01:50

Los **parámetros** son los pesos del modelo. Un modelo de 35B tiene unos 35.000 millones. Más parámetros no garantiza más inteligencia; influye también cómo se entrenó.

Un **Mixture of Experts** (MoE) tiene muchos parámetros, pero para cada pregunta activa solo una parte. El modelo de 35B de la demo activa unos 3B por respuesta, por eso gasta menos cómputo.

En Hugging Face, algunos modelos piden aceptar una licencia en la web antes de descargarse. La ficha muestra el código para usarlo con la librería `transformers`, que necesita `torch`.

**Cuantización**: comprimir los pesos a menos bits (Q8, Q4, Q2). Cuanto más comprimido, más rápido corre en tu equipo, pero peor rinde. El modelo pequeño de la demo, muy cuantizado, respondió flojo y no manejó bien el castellano.

**Tokens por segundo**: según la opinión del profesor, a partir de unos 75 tokens por segundo la respuesta es cómoda. Por debajo, se nota lenta.

---

## ❓ Dudas resueltas en clase

- **¿Los "2" del ejemplo son tokens?** — Son la entrada de la red. Se usan números para simplificar; con texto, la salida es el siguiente token.
- **¿Los pesos son la confianza entre neuronas?** — Sí: la confianza que una neurona tiene respecto a la anterior.
- **¿Qué precio es bueno?** — No hay uno ideal. Compara calidad y precio con benchmarks como SWE-bench y prueba con poco presupuesto.

---

## 📌 Glosario rápido

| Término | Significado |
|---|---|
| **Latencia** | Tiempo que tarda el modelo en empezar a responder |
| **Hiperparámetro** | Concepto de machine learning distinto de parámetro; no hace falta dominarlo aquí |

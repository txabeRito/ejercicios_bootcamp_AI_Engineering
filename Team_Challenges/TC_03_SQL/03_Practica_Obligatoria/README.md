# 🎯 Práctica Obligatoria — SQL y Bases de Datos

Esta carpeta contiene todo lo necesario para la práctica obligatoria de SQL. Se compone de **dos prácticas independientes** que hay que entregar: una para investigar con SQL y otra para diseñar e implementar una base de datos.

## 📚 SQL en un minuto

**SQL** (*Structured Query Language*) es el lenguaje estándar para trabajar con bases de datos relacionales, que guardan la información en **tablas** (filas y columnas) conectadas entre sí mediante **claves**.

- **Clave primaria (PK):** identifica de forma única cada fila de una tabla.
- **Clave foránea (FK):** referencia la PK de otra tabla y es lo que permite relacionarlas.
- **Consultar:** `SELECT` (qué columnas), `FROM` (de qué tabla), `WHERE` (qué filas), `ORDER BY` (orden) y `LIMIT` (cuántas).
- **Combinar tablas:** `JOIN` une filas de varias tablas a través de sus claves.
- **Agregar:** `GROUP BY` con `COUNT`, `SUM`, `AVG`, `MIN` o `MAX` resume datos, y `HAVING` filtra los grupos resultantes.
- **Definir y modificar datos:** `CREATE TABLE`, `INSERT`, `UPDATE` y `DELETE`.
- **Normalización:** organizar las tablas para evitar datos duplicados e incoherencias. En la Parte II se trabaja hasta la **tercera forma normal (3NF)**.

Para repasar, tenéis chuletas de referencia rápida en [`material_extra/`](./material_extra/) y el resumen [`../resumen_sql_bases_datos.html`](../resumen_sql_bases_datos.html).

## 🧩 Las dos prácticas a entregar

| # | Práctica | Herramienta | Qué se entrega |
|---|----------|-------------|----------------|
| 1 | [Parte I — SQL Murder Mystery](./Parte_I_SQL_Game.ipynb) | SQLite (`data/sql-murder-mystery.db`) y Jupyter | Un notebook con la investigación |
| 2 | [Parte II — Modelo de base de datos](./Parte_II_Modelo_BD.ipynb) | Google BigQuery, Python y Git | Un repositorio con diagrama ER, notebooks y documentación |

### Parte I — SQL Murder Mystery

Un asesinato ocurrió el 15 de enero de 2018 en *SQL City* y hay que resolverlo con queries SQL, partiendo del informe de la escena del crimen. El juego original es de Joon Park y Cathy He ([mystery.knightlab.com](http://mystery.knightlab.com)).

1. Resolved el caso en la web del juego, que tiene un intérprete SQL interactivo, y **apuntad cada query y su resultado**.
2. Montad un notebook que ejecute **las mismas queries** sobre la base de datos local [`data/sql-murder-mystery.db`](./data/sql-murder-mystery.db) y llegue a la misma resolución.
3. Subid el notebook al repositorio, dentro de `parte_1_sql_murder_mystery/`.

El esquema de tablas está en el propio notebook, en la sección «Modelo de datos».

### Parte II — Diseño e implementación de una base de datos

Tenéis que diseñar desde cero la base de datos de un **e-commerce de electrónica y accesorios tecnológicos** (elegid vosotros el nombre de la empresa), normalizada hasta **3NF**, e implementarla en **Google BigQuery**.

**Entidades mínimas:** `customers`, `categories`, `products`, `orders`, `order_items`, `payments` y `reviews`. Los campos, los tipos de dato y las relaciones los decidís vosotros, y tenéis que justificar el diseño.

**Qué hay que construir:**

1. **Diagrama ER** (PNG o PDF) con tablas, campos, tipos, PKs, FKs y cardinalidades, en `parte_2_modelo_bigquery/docs/er_diagram.png`.
2. **Implementación en BigQuery:** dataset y tablas con sus esquemas, creadas en el orden correcto según las dependencias entre claves.
3. **Datos sintéticos con Faker**, como mínimo: 500 clientes, 70 productos, 2000 pedidos, unas 4500 líneas de pedido, un pago por pedido y valoraciones para ~35% de los productos entregados. Tienen que tener sentido de negocio.
4. **Carga en BigQuery** desde DataFrames, con gestión de errores y validación de la carga.
5. **Al menos 5 queries analíticas** que demuestren que el modelo funciona (ingresos por mes, productos más vendidos, clientes por país, tiempo medio de entrega…).
6. **Justificación de 1NF, 2NF y 3NF** en el notebook o en `docs/normalizacion.md`.

**Estructura de repositorio esperada:**

```
tc-sql-tu_equipo/
├── parte_1_sql_murder_mystery/
│   └── investigacion.ipynb
├── parte_2_modelo_bigquery/
│   ├── data/
│   ├── docs/
│   │   ├── er_diagram.png
│   │   └── normalizacion.md  (opcional)
│   └── notebooks/
│       ├── 01_setup_bigquery.ipynb
│       ├── 02_generate_data.ipynb
│       └── 03_queries_verification.ipynb
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

**Opcional (bonus):** un script `seed.py` por línea de comandos que regenere toda la base de datos con parámetros.

## ⚙️ Setup de la Parte II

1. Crear un proyecto en Google Cloud, activar la API de BigQuery y crear un *Service Account* con rol `BigQuery Admin` y su clave JSON.
2. Guardar la clave en `credentials/` y copiar [`.env.example`](./.env.example) como `.env` con vuestros valores.
3. Crear y activar un entorno virtual e instalar las dependencias de [`requirements.txt`](./requirements.txt):

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

⚠️ **Nunca** subáis al repositorio el `.env`, la carpeta `credentials/` ni `venv/`. Tienen que estar en el `.gitignore`.

📖 Guía completa de BigQuery, entornos virtuales y Git flow: [`guia_tc_sql.html`](./guia_tc_sql.html).

## 👥 Organización

La práctica está pensada para hacerse **de forma individual**. Si preferís hacerla en grupo, es opcional y os organizáis vosotros: formáis el grupo y repartís el trabajo. En ese caso, cada integrante debe tener al menos una PR mergeada.

No hay sesión de presentación en directo.

## 📤 Entrega

Se entrega **dentro de plazo** a través del Campus: [https://campusvirtual.thebridge.tech/mod/assign/view.php?id=81571](https://campusvirtual.thebridge.tech/mod/assign/view.php?id=81571)

Entregad el enlace al repositorio de GitHub, que debe ser accesible (público o compartido). Debe contener:

- El notebook de la Parte I.
- El diagrama ER, los notebooks ejecutables de la Parte II y la documentación del modelo.
- `README.md` con las instrucciones de setup, `requirements.txt` actualizado, `.env.example` y `.gitignore`.
- Un historial de commits descriptivo, con formato Conventional Commits (`feat:`, `fix:`, `docs:`).

📅 La fecha límite figura en la tarea del Campus.

## 🔗 Recursos

- [BigQuery Documentation](https://cloud.google.com/bigquery/docs)
- [Faker Documentation](https://faker.readthedocs.io/)
- [pandas Documentation](https://pandas.pydata.org/docs/)
- Chuletas SQL: [`material_extra/`](./material_extra/)

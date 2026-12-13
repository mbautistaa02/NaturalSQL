# NaturalSQL

## Descripción

NaturalSQL es una aplicación que convierte consultas expresadas en español a SQL para una base de datos universitaria SQLite. Incluye análisis léxico y sintáctico con ANTLR, análisis semántico, generación de consultas SQL, operaciones CRUD y una interfaz gráfica desarrollada con Streamlit.

## Integrantes

- Andres Felipe Ramirez Montaña
- Maria Luisa Bautista Arango
- Misael Jesús Florez Anave

## Requisitos

- Python 3.12 o superior
- `uv`
- Java 17 o superior, solo si se recompilará la gramática ANTLR
- Node.js, para regenerar el diagrama ER desde la interfaz

## Compilación e instalación

Desde la carpeta raíz del proyecto:

```bash
uv sync
```

Las clases de Python de la gramática ya están generadas en `gen/`. Si se modifican los archivos de `grammar/`, regenerarlas con:

```bash
uv tool install antlr4-tools
antlr4 -Dlanguage=Python3 -no-listener -o gen grammar/SpanishSQLLexer.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener -o gen grammar/SpanishSQLParser.g4
```

Ejecutar las pruebas:

```bash
uv run python -m unittest discover -s tests -v
```

## Uso

Ejecutar la interfaz gráfica:

```bash
uv run streamlit run main.py
```

Luego:

1. Abrir la dirección que muestra Streamlit.
2. Escribir una consulta en español, por ejemplo: `Muéstrame nombre y nota promedio de cada estudiante`.
3. Pulsar **Generar consulta** para ver el SQL generado.
4. Pulsar **Ejecutar consulta** para visualizar los resultados.

También se puede probar el compilador desde terminal:

```bash
uv run python scripts/query_examples.py
uv run python scripts/parser_demo.py
```

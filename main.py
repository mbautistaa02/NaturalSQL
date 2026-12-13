import sqlite3
import subprocess
from pathlib import Path
from typing import List

import pandas as pd
import streamlit as st
from GUI.db_analysis import render_db_analysis
from src.pipeline import compile_spanish_to_sql

def execute_sql(sql: str, params: list) -> tuple[str, object | None]:
    root = Path(__file__).resolve().parent
    db_path = root / "identifier.sqlite"

    with sqlite3.connect(db_path) as connection:
        connection.row_factory = sqlite3.Row
        cursor = connection.execute(sql, params)

        operation = sql.strip().split(None, 1)[0].upper()
        if operation == "SELECT":
            rows = cursor.fetchall()
            if not rows:
                return "select", pd.DataFrame(columns=[description[0] for description in cursor.description])

            columns = [description[0] for description in cursor.description]
            return "select", pd.DataFrame([tuple(row) for row in rows], columns=columns)

        connection.commit()
        return "mutation", cursor.rowcount


st.set_page_config(
    page_title="Natural SQL",
    page_icon=":material/database:",
    layout="wide",
)


@st.cache_resource(show_spinner="Generando diagrama ER...")
def generate_er_diagram() -> tuple[str, str] | None:
    root = Path(__file__).resolve().parent
    cli_path = root / "vendor" / "sqltoerdiagram" / "bin" / "cli.js"
    schema_path = root / "database" / "Schema.sql"
    output_path = root / "svgs" / "schema.svg"

    if not schema_path.exists():
        return ("warning", f"No se encontró {schema_path}")

    # Evita regenerar si schema.svg ya existe y es más reciente que Schema.sql
    if output_path.exists() and output_path.stat().st_mtime >= schema_path.stat().st_mtime:
        return None

    # Asegura que la carpeta svgs/ exista antes de ejecutar Node
    output_path.parent.mkdir(parents=True, exist_ok=True)

    result = subprocess.run(
        ["node", str(cli_path), str(schema_path), "-o", str(output_path)],
        cwd=str(root),
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        return ("error", f"Error al generar schema.svg:\n{result.stderr}")

    return None


def render_nl_guide() -> None:
    st.subheader("1. Estructura general")
    st.info(
        "**[Verbo]** + **[Qué quieres ver]** + **[Filtros (opcional)]** + "
        "**[Relaciones/Joins (opcional)]** + **[Agrupación (opcional)]** + "
        "**[Orden (opcional)]** + **[Límite (opcional)]**"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Verbos admitidos")
        st.markdown(
            "- **Listar / Mostrar:** `muéstrame`, `mostrar`, `selecciona`, `lista`, `listar`, `dame`, `consulta`, `exponga`\n"
            "- **Sinónimos admitidos:** `obtén`, `obtiene`, `devuelve`, `devuélveme`, `recupera`, `busca`, `ver`, `¿cuáles son?`\n"
            "- **Cálculos y conteos:** `calcula`, `cuenta`, `cuántos`, `cuántas`"
        )

        st.markdown("### Funciones de agregación")
        st.markdown(
            "Usa la estructura **`<función> de <columna>`**:\n"
            "- `promedio de ...`\n"
            "- `suma de ...`\n"
            "- `mínimo de ...` / `máximo de ...`\n"
            "- `cantidad de ...`"
        )
        st.markdown(
            "**Promedio por entidad:** incluye una entidad y usa `por` para calcular una fila por estudiante, curso o departamento:\n"
            "- `nombre y promedio de NotaSeccion de los estudiantes por código`\n"
            "- `nombre y apellido y promedio de NotaSeccion de los estudiantes por código`"
        )

    with col2:
        st.markdown("### Operadores de comparación")
        st.markdown(
            "- **Igualdad:** `igual a`, `=`, `en`\n"
            "- **Desigualdad:** `distinto de`, `diferente a`, `!=`\n"
            "- **Numéricos:** `mayor que`, `menor que`, `mayor o igual a`, `menor o igual que`, `más de`, `menos de`, `>`, `<`, `>=`, `<=`\n"
            "- **Rangos:** `entre X y Y`, `desde X hasta Y`, `de X a Y`\n"
            "- **Fechas:** `antes de`, `después de`\n"
            "- **Texto:** `contiene 'texto'`, `empieza con 'texto'`, `termina con 'texto'`, `como 'texto'`"
        )

    st.divider()
    st.subheader("2. Bloques opcionales")

    with st.expander("Filtros (WHERE)", expanded=True):
        st.markdown(
            "Inicia con **`donde`**, **`que`**, **`con`**, **`cuyo`** o **`cuya`**. "
            "Puedes combinar condiciones con **`y`** / **`o`** y negar con **`no`**."
        )
        st.code(
            "Muéstrame los cursos que tienen más de 3 créditos\n"
            "Muéstrame los cursos que no tienen más de 3 créditos\n"
            "Muéstrame los cursos con créditos entre 3 y 5\n"
            "Muéstrame los cursos cuyo nombre contiene 'Datos'",
            language="text",
        )

    with st.expander("Operaciones CRUD"):
        st.markdown(
            "Usa **Inserta/agrega/crea/registra/añade/guarda**, **Actualiza/modifica/cambia/poner** o **Elimina/borra/quitar/retira/suprime**. "
            "Las actualizaciones y eliminaciones requieren **donde**; también puedes usar asignaciones naturales como `NombreCurso='Datos'` o `créditos igual a 4`."
        )
        st.code(
            "Inserta en cursos NombreCurso='Datos', Creditos=3\n"
            "Agrega un curso llamado Arquitectura con 4 créditos y 3 nivel\n"
            "Registra un curso con nombre Arquitectura y Creditos igual a 4\n"
            "Actualiza cursos establece Creditos=4 donde CodCurso igual a 1\n"
            "Cambia los créditos a 4 en el curso Arquitectura\n"
            "Elimina cursos donde CodCurso igual a 1\n"
            "Borra el curso cuyo nombre sea Arquitectura",
            language="text",
        )

    with st.expander("Relaciones entre tablas (JOIN)"):
        st.markdown(
            "Une entidades usando **`y sus`**, **`con sus`**, **`de`**, **`del`**, "
            "**`pertenece a`**, **`asociados a`** o **`<verbo> por`**."
        )
        st.code(
            "Muéstrame los cursos y sus profesores\n"
            "Muéstrame los profesores del departamento de Computer Engineering\n"
            "Muéstrame los cursos impartidos por profesores",
            language="text",
        )

    with st.expander("Agrupación, Orden y Límite (GROUP BY, ORDER BY, LIMIT)"):
        st.markdown(
            "- **Agrupar:** `por <columna>`\n"
            "- **Sin duplicados:** `sin repetir`, `únicos`, `no duplicados`\n"
            "- **Ordenar:** `ordenado por <columna> [ascendente | descendente]`\n"
            "- **Limitar:** `límite <número>` o `primeros <número>` (también al inicio: `Dame los primeros 5 cursos`)"
        )
        st.code(
            "Muéstrame nombre y nota promedio de cada estudiante\n"
            "Muéstrame nombre y apellido y promedio de NotaSeccion de cada estudiante\n"
            "Lista los cursos sin repetir\n"
            "Cuántos estudiantes por departamento\n"
            "Lista los estudiantes ordenados por apellido\n"
            "Dame los primeros 5 cursos",
            language="text",
        )


status = generate_er_diagram()
if status:
    level, message = status
    if level == "warning":
        st.warning(message)
    else:
        st.error(message)

FRASES: List[str] = [
    "Muéstrame los cursos",
    "Devuelve todas las materias",
    "Busca asignaturas con más de 3 créditos",
    "Muéstrame nombre y apellido de los estudiantes",
    "Muéstrame nombre, apellido y edad de los estudiantes",
    "Dame código y nombre de los cursos",
    "Lista nombre y oficina de los departamentos",
    "Lista los estudiantes ordenados por apellido",
    "Lista los cursos ordenados por créditos descendente",
    "Cuántos estudiantes hay",
    "Cuenta el número de cursos",
    "Cuántos estudiantes por departamento",
    "Dame el promedio de calificaciones de los estudiantes",
    "Muéstrame nombre y nota promedio de cada estudiante",
    "Muéstrame nombre y apellido y promedio de NotaSeccion de cada estudiante",
    "Dame el promedio de calificaciones de los estudiantes por departamento",
    "Muéstrame el máximo de créditos de los cursos",
    "Muéstrame el mínimo de créditos de los cursos",
    "Muéstrame los estudiantes con promedio mayor a 70",
    "Muéstrame los cursos con créditos entre 3 y 5",
    "Muéstrame los cursos cuyo nombre contiene 'Datos'",
    "Muéstrame los cursos cuyo nombre empieza con 'A'",
    "Muéstrame los cursos cuyo nombre termina con 'ión'",
    "Muéstrame los cursos que no tienen más de 3 créditos",
    "Dame los primeros 5 cursos",
    "Muéstrame los cursos y sus profesores",
    "Muéstrame los cursos impartidos por profesores",
    "Muéstrame los profesores del departamento de Computer Engineering",
    "Muéstrame los cursos y sus estudiantes",
    "Muéstrame el PrimerNombre y Apellido de los estudiantes donde NotaSeccion mayor o igual a 80 y sus cursos ordenado por Apellido ascendente limite 10",
    "Lista los estudiantes asociados al departamento de Computer Engineering ordenados por Apellido descendente limite 5",
    "Muéstrame el NombreCurso y créditos de los cursos que tienen créditos entre 3 y 5 impartidos por profesores del departamento de Computer Engineering ordenado por créditos descendente",
    "Inserta en cursos NombreCurso='Datos', Creditos=3",
    "Actualiza cursos establece Creditos=4 donde CodCurso igual a 1",
    "Elimina cursos donde CodCurso igual a 1",
]

st.title("Natural SQL", icon=":material/translate:")
st.markdown(
    "Usa el español para generar consultas SQL a partir de lenguaje natural."
)

tab_sql, tab_db, tab_doc = st.tabs(["Generar SQL", "Análisis de la base", "Guía de uso"])

with tab_db:
    render_db_analysis("identifier.sqlite", show_title=False)

with tab_doc:
    render_nl_guide()

with tab_sql:
    with st.expander("Frases de ejemplo", expanded=True):
        for frase in FRASES:
            st.markdown(f"- {frase}")

    with st.container(border=True):
        with st.form("nl2sql_form", border=False):
            frase = st.text_input(
                "Frase en español",
                placeholder="Muéstrame los cursos con más de 3 créditos",
                key="frase",
            )
            generar = st.form_submit_button(
                "Generar consulta",
                type="primary",
                icon=":material/play_arrow:",
                use_container_width=True,
            )

        if generar:
            if not frase.strip():
                st.warning("Escribe una frase antes de generar la consulta.")
            else:
                try:
                    sql, parametros = compile_spanish_to_sql(frase.strip())
                except Exception as error:
                    st.error(str(error), title="No se pudo generar la consulta")
                else:
                    st.subheader("Consulta SQL")
                    st.code(sql, language="sql", line_numbers=True)

                    if parametros:
                        st.caption("Parámetros de la consulta")
                        st.code(repr(parametros), language="python")

                    st.session_state["generated_sql"] = sql
                    st.session_state["generated_params"] = parametros

        if "generated_sql" in st.session_state:
            st.subheader("Resultado")
            ejecutar = st.button(
                "Ejecutar consulta",
                icon=":material/play_arrow:",
                use_container_width=True,
            )

            if ejecutar:
                try:
                    operation, result = execute_sql(
                        st.session_state["generated_sql"],
                        st.session_state["generated_params"],
                    )
                except sqlite3.DatabaseError as error:
                    st.error(f"Error al ejecutar SQL: {error}")
                else:
                    if operation == "select":
                        if result.empty:
                            st.info("La consulta no devolvió filas.")
                        else:
                            st.success(f"Se devolvieron {len(result)} fila(s).")
                            st.dataframe(result, hide_index=True, use_container_width=True)
                            csv = result.to_csv(index=False).encode("utf-8")
                            st.download_button(
                                "Descargar resultado CSV",
                                csv,
                                file_name="resultado_consulta.csv",
                                mime="text/csv",
                            )
                    else:
                        st.success(f"Operación completada: {result} fila(s) afectada(s).")
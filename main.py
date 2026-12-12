import subprocess
from pathlib import Path
from typing import List
import streamlit as st
from GUI.db_analysis import render_db_analysis
from src.pipeline import compile_spanish_to_sql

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



status = generate_er_diagram()
if status:
    level, message = status
    if level == "warning":
        st.warning(message)
    else:
        st.error(message)

FRASES: List[str] = [
    "Muéstrame los cursos",
    "Muéstrame cursos que tienen más de 3 créditos",
    "Muéstrame los estudiantes con promedio mayor a 70",
    "Dame el promedio de calificaciones de los estudiantes",
    "Muéstrame el nombre y apellido de los estudiantes",
    "Lista los estudiantes ordenados por apellido",
    "Cuántos estudiantes hay",
    "Dame los primeros 5 cursos",
    "Muéstrame los cursos impartidos por profesores",
    "Muéstrame los cursos impartidos por profesores del departamento de Computer Engineering",
    "Muéstrame los profesores del departamento de Computer Engineering",
    "Muéstrame los cursos que no tienen más de 3 créditos",
    "Muéstrame los cursos con créditos entre 3 y 5",
    "Muéstrame los cursos cuyo nombre contiene 'Datos'",
    "Cuántos estudiantes por departamento",
    "Muéstrame los cursos y sus profesores",
    "Muéstrame los profesores y sus departamentos",
    "Muéstrame los cursos y sus estudiantes",
]

# 2. Título y descripción arriba, y una sola declaración de pestañas
st.title("Natural SQL", icon=":material/translate:")
st.markdown(
    "Usa el español para generar consultas SQL a partir de lenguaje natural."
)

tab_sql, tab_db = st.tabs(["Generar SQL", "Análisis de la base"])

with tab_db:
    render_db_analysis("identifier.sqlite", show_title=False)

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
from __future__ import annotations
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
from database.erd_service import render_svg
from database.introspection import SchemaModel, load_schema
from database.schema_analysis import SchemaAnalysis, analyze_schema


@st.cache_data(show_spinner=False)
def _load_and_analyze(
        db_path: str, _mtime: float
) -> tuple[SchemaModel, SchemaAnalysis]:
    model = load_schema(db_path)
    return model, analyze_schema(model)


@st.cache_data(show_spinner=False)
def _render_svg_cached(
        ddl: str
) -> str:
    return render_svg(
        ddl
    )


def _mermaid_from_analysis(analysis: SchemaAnalysis) -> str:
    lines = ["erDiagram"]

    for table in analysis.model.tables:
        lines.append(f"        {table.name} {{")
        primary_key = set(table.primary_key)
        foreign_key_columns = {
            column
            for foreign_key in table.foreign_keys
            for column in foreign_key.columns
        }

        for column in table.columns:
            tags = []
            if column.name in primary_key:
                tags.append("PK")
            if column.name in foreign_key_columns:
                tags.append("FK")

            suffix = " " + " ".join(tags) if tags else ""
            type_name = (
                    (column.type or "TEXT")
                    .split("(")[0]
                    .strip()
                    .replace(" ", "_")
                    or "TEXT"
            )
            lines.append(f"        {type_name} {column.name}{suffix}")

        lines.append("    }")

    for relationship in analysis.relationships:
        cardinality = (
            "||--||" if relationship.cardinality == "1:1" else "||--o{"
        )
        label = ",".join(relationship.child_columns)
        lines.append(
            f'    {relationship.parent_table} {cardinality} '
            f'{relationship.child_table} : "{label}"'
        )

    return "\n".join(lines)


def render_db_analysis(
        db_path: str = "identifier.sqlite", *, show_title: bool = True
) -> None:
    if show_title:
        st.title("Análisis de la base de datos", icon=":material/database:")

    path = Path(db_path)
    if not path.exists():
        st.error(f"No se encontró la base de datos: {path}")
        return

    with st.spinner("Leyendo metadatos y analizando la base..."):
        model, analysis = _load_and_analyze(
            str(path.resolve()), path.stat().st_mtime
        )

    st.caption(f"`{model.path}` · analizada {model.loaded_at}")

    total_columns = sum(len(table.columns) for table in model.tables)
    total_foreign_keys = sum(
        len(table.foreign_keys) for table in model.tables
    )
    total_indexes = sum(len(table.indexes) for table in model.tables)
    errors = sum(
        1 for finding in analysis.findings if finding.severity == "error"
    )
    warnings = sum(
        1 for finding in analysis.findings if finding.severity == "warning"
    )

    metric_columns = st.columns(5)
    metric_columns[0].metric("Tablas", len(model.tables))
    metric_columns[1].metric("Columnas", total_columns)
    metric_columns[2].metric("FKs", total_foreign_keys)
    metric_columns[3].metric("Índices", total_indexes)
    metric_columns[4].metric(
        "Hallazgos",
        len(analysis.findings),
        delta=f"{errors} errores / {warnings} avisos",
        delta_color="inverse",
    )

    tab_tables, tab_relations, tab_findings, tab_ddl, tab_erd = st.tabs(
        ["Tablas", "Relaciones", "Hallazgos", "DDL", "Diagrama ER"]
    )

    with tab_tables:
        rows = [
            {
                "Tabla": table.name,
                "Filas": table.row_count,
                "Columnas": len(table.columns),
                "PK": ", ".join(table.primary_key) or "—",
                "FKs": len(table.foreign_keys),
                "Índices": len(table.indexes),
            }
            for table in model.tables
        ]
        st.dataframe(rows, hide_index=True, use_container_width=True)

    with tab_relations:
        st.subheader("Claves foráneas")
        relation_rows = [
            {
                "Origen": relationship.child_table,
                "Columnas": ", ".join(relationship.child_columns),
                "Destino": relationship.parent_table,
                "Cardinalidad": relationship.cardinality,
                "ON DELETE": relationship.on_delete,
                "Indexada": "Sí" if relationship.indexed else "No",
                "Nulable": "Sí" if relationship.nullable else "No",
            }
            for relationship in analysis.relationships
        ]
        st.dataframe(
            relation_rows, hide_index=True, use_container_width=True
        )

        st.subheader("Relaciones N:M")
        if analysis.many_to_many:
            st.dataframe(
                [
                    {
                        "Tabla puente": relation.junction_table,
                        "Tabla A": relation.left_table,
                        "Tabla B": relation.right_table,
                    }
                    for relation in analysis.many_to_many
                ],
                hide_index=True,
                use_container_width=True,
            )
        else:
            st.info("No se detectaron tablas puente N:M.")

        st.subheader("Ciclos de FK")
        if analysis.cycles:
            for cycle in analysis.cycles:
                st.code(" → ".join((*cycle, cycle[0])), language=None)
        else:
            st.success("No hay ciclos de claves foráneas.")

    with tab_findings:
        severities = st.multiselect(
            "Severidad",
            options=["error", "warning", "info"],
            default=["error", "warning", "info"],
        )
        findings = [
            {
                "Severidad": finding.severity,
                "Código": finding.code,
                "Tabla": finding.table or "",
                "Mensaje": finding.message,
                "Sugerencia": finding.suggestion or "",
            }
            for finding in analysis.findings
            if finding.severity in severities
        ]

        if findings:
            st.dataframe(
                findings, hide_index=True, use_container_width=True
            )
        else:
            st.success(
                "No hay hallazgos para las severidades seleccionadas."
            )

    with tab_ddl:
        st.caption(
            "DDL reconstruido desde la base real; se usa para el diagrama ER."
        )
        st.code(analysis.ddl, language="sql", line_numbers=True)
        st.download_button(
            "Descargar schema.sql",
            data=analysis.ddl,
            file_name="schema.sql",
            mime="text/sql",
        )

    with tab_erd:
        try:
            svg = _render_svg_cached(
                analysis.ddl
            )
        except Exception as error:
            st.info(
                "No se pudo usar sqltoerdiagram; "
                "se muestra Mermaid como respaldo."
            )
            st.caption(str(error))
            st.mermaid_chart(_mermaid_from_analysis(analysis))
        else:
            components.html(svg, height=760, scrolling=True)
            st.download_button(
                "Descargar diagrama SVG",
                data=svg,
                file_name="er_diagram.svg",
                mime="image/svg+xml",
            )
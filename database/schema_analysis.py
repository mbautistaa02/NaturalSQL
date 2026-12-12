from __future__ import annotations

from typing import Iterable
from dataclasses import dataclass
from database.introspection import (
    ForeignKeyInfo,
    SchemaModel,
    TableInfo,
    quote_identifier,
)

SEVERITY_ORDER = {"error": 0, "warning": 1, "info": 2}

@dataclass
class Finding:
    severity: str
    code: str
    message: str
    table: str | None = None
    suggestion: str | None = None


@dataclass(frozen=True)
class Relationship:
    child_table: str
    child_columns: tuple[str, ...]
    parent_table: str
    parent_columns: tuple[str, ...]
    cardinality: str
    on_delete: str
    on_update: str
    indexed: bool
    nullable: bool


@dataclass(frozen=True)
class ManyToMany:
    junction_table: str
    left_table: str
    right_table: str
    left_columns: tuple[str, ...]
    right_columns: tuple[str, ...]


@dataclass(frozen=True)
class SchemaAnalysis:
    model: SchemaModel
    relationships: tuple[Relationship, ...]
    many_to_many: tuple[ManyToMany, ...]
    cycles: tuple[tuple[str, ...], ...]
    findings: tuple[Finding, ...]
    ddl: str


def _same_columns(left: Iterable[str], right: Iterable[str]) -> bool:
    left = tuple(left)
    right = tuple(right)
    return len(left) == len(right) and set(left) == set(right)


def _unique_keys(table: TableInfo) -> list[tuple[str, ...]]:
    keys = []
    if table.primary_key:
        keys.append(table.primary_key)
    keys.extend(
        index.columns
        for index in table.indexes
        if index.unique and index.columns
    )
    return keys


def _all_indexes(table: TableInfo) -> list[tuple[str, ...]]:
    keys = []
    if table.primary_key:
        keys.append(table.primary_key)
    keys.extend(index.columns for index in table.indexes if index.columns)
    return keys


def _foreign_key_is_unique(
        table: TableInfo, foreign_key: ForeignKeyInfo
) -> bool:
    return any(
        _same_columns(key, foreign_key.columns)
        for key in _unique_keys(table)
    )


def _foreign_key_is_indexed(
        table: TableInfo, foreign_key: ForeignKeyInfo
) -> bool:
    size = len(foreign_key.columns)
    return any(
        len(index) >= size and tuple(index[:size]) == foreign_key.columns
        for index in _all_indexes(table)
    )


def _foreign_key_is_nullable(
        table: TableInfo, foreign_key: ForeignKeyInfo
) -> bool:
    columns = {column.name: column for column in table.columns}
    return any(
        columns[name].nullable
        for name in foreign_key.columns
        if name in columns
    )


def _build_relationships(model: SchemaModel) -> tuple[Relationship, ...]:
    return tuple(
        Relationship(
            child_table=table.name,
            child_columns=foreign_key.columns,
            parent_table=foreign_key.ref_table,
            parent_columns=foreign_key.ref_columns,
            cardinality=(
                "1:1"
                if _foreign_key_is_unique(table, foreign_key)
                else "1:N"
            ),
            on_delete=foreign_key.on_delete,
            on_update=foreign_key.on_update,
            indexed=_foreign_key_is_indexed(table, foreign_key),
            nullable=_foreign_key_is_nullable(table, foreign_key),
        )
        for table in model.tables
        for foreign_key in table.foreign_keys
    )


def _build_many_to_many(model: SchemaModel) -> tuple[ManyToMany, ...]:
    result = []
    for table in model.tables:
        if len(table.foreign_keys) != 2:
            continue

        left, right = table.foreign_keys
        union = tuple(dict.fromkeys((*left.columns, *right.columns)))
        if not any(
                _same_columns(key, union) for key in _unique_keys(table)
        ):
            continue

        result.append(
            ManyToMany(
                junction_table=table.name,
                left_table=left.ref_table,
                right_table=right.ref_table,
                left_columns=left.ref_columns,
                right_columns=right.ref_columns,
            )
        )
    return tuple(result)


def _build_cycles(model: SchemaModel) -> tuple[tuple[str, ...], ...]:
    table_map = model.table_map
    graph = {
        table.name: {
            foreign_key.ref_table
            for foreign_key in table.foreign_keys
            if foreign_key.ref_table in table_map
        }
        for table in model.tables
    }

    found: set[tuple[str, ...]] = set()
    visited: set[str] = set()
    stack: list[str] = []

    def visit(node: str) -> None:
        visited.add(node)
        stack.append(node)

        for neighbor in graph.get(node, set()):
            if neighbor in stack:
                start = stack.index(neighbor)
                cycle = stack[start:]
                rotations = [
                    tuple(cycle[index:] + cycle[:index])
                    for index in range(len(cycle))
                ]
                found.add(min(rotations))
            elif neighbor not in visited:
                visit(neighbor)

        stack.pop()

    for node in graph:
        if node not in visited:
            visit(node)

    return tuple(sorted(found, key=lambda cycle: (len(cycle), cycle)))


def _build_findings(
        model: SchemaModel,
        many_to_many: tuple[ManyToMany, ...],
        cycles: tuple[tuple[str, ...], ...],
) -> tuple[Finding, ...]:
    findings = []
    table_map = model.table_map

    for table in model.tables:
        if not table.columns:
            findings.append(
                Finding(
                    "error",
                    "empty_table",
                    f"La tabla {table.name} no tiene columnas.",
                    table.name,
                    "Revisa el DDL.",
                )
            )

        if not table.primary_key:
            findings.append(
                Finding(
                    "error",
                    "no_primary_key",
                    f"La tabla {table.name} no tiene PRIMARY KEY.",
                    table.name,
                    "Agrega una PK para identificar filas de forma única.",
                )
            )

        for foreign_key in table.foreign_keys:
            parent = table_map.get(foreign_key.ref_table)

            if parent is None:
                findings.append(
                    Finding(
                        "error",
                        "missing_parent_table",
                        f"{table.name}.{', '.join(foreign_key.columns)} "
                        f"referencia a {foreign_key.ref_table}, que no existe.",
                        table.name,
                        "Crea la tabla padre o corrige la FK.",
                    )
                )
                continue

            if foreign_key.ref_columns:
                missing = [
                    name
                    for name in foreign_key.ref_columns
                    if name not in parent.column_names
                ]
                if missing:
                    findings.append(
                        Finding(
                            "error",
                            "missing_parent_column",
                            f"{table.name}.{', '.join(foreign_key.columns)} "
                            f"referencia columnas inexistentes en "
                            f"{foreign_key.ref_table}: {', '.join(missing)}.",
                            table.name,
                            "Corrige la FK.",
                        )
                    )
            elif not parent.primary_key:
                findings.append(
                    Finding(
                        "error",
                        "fk_without_target_columns",
                        f"{table.name}.{', '.join(foreign_key.columns)} "
                        f"referencia {foreign_key.ref_table} sin columnas "
                        "y la tabla padre no tiene PK.",
                        table.name,
                        "Especifica las columnas referenciadas.",
                    )
                )

            if not _foreign_key_is_indexed(table, foreign_key):
                findings.append(
                    Finding(
                        "warning",
                        "fk_without_index",
                        f"{table.name}.{', '.join(foreign_key.columns)} "
                        "no tiene un índice que empiece por esas columnas.",
                        table.name,
                        "Crea un índice para acelerar joins y borrados.",
                    )
                )

            if _foreign_key_is_nullable(table, foreign_key):
                findings.append(
                    Finding(
                        "info",
                        "nullable_fk",
                        f"{table.name}.{', '.join(foreign_key.columns)} "
                        "permite NULL.",
                        table.name,
                        "Si la relación es obligatoria, agrega NOT NULL.",
                    )
                )

        for column in table.columns:
            if not column.type:
                findings.append(
                    Finding(
                        "info",
                        "column_without_type",
                        f"{table.name}.{column.name} no tiene tipo declarado.",
                        table.name,
                        "Declara un tipo explícito.",
                    )
                )

    for cycle in cycles:
        findings.append(
            Finding(
                "info",
                "fk_cycle",
                "Ciclo de claves foráneas: "
                + " → ".join((*cycle, cycle[0])),
                None,
                "Documenta el orden de inserción o usa FKs diferibles.",
                )
        )

    for relation in many_to_many:
        findings.append(
            Finding(
                "info",
                "many_to_many",
                f"{relation.junction_table} representa N:M entre "
                f"{relation.left_table} y {relation.right_table}.",
                relation.junction_table,
                "Verifica que la tabla puente tenga PK/UNIQUE "
                "sobre ambas FKs.",
            )
        )

    if model.integrity_check.lower() != "ok":
        findings.append(
            Finding(
                "error",
                "integrity_check",
                f"integrity_check: {model.integrity_check}",
                None,
                "Revisa la base con sqlite3.",
            )
        )

    seen_violations = set()
    for violation in model.foreign_key_violations:
        key = (violation.table, violation.parent)
        if key in seen_violations:
            continue
        seen_violations.add(key)
        findings.append(
            Finding(
                "error",
                "orphan_rows",
                f"{violation.table} tiene filas que no existen en "
                f"{violation.parent}.",
                violation.table,
                "Corrige o elimina las filas huérfanas.",
            )
        )

    return tuple(
        sorted(
            findings,
            key=lambda finding: (
                SEVERITY_ORDER[finding.severity],
                finding.table or "",
                finding.code,
            ),
        )
    )


def generate_ddl(model: SchemaModel) -> str:
    lines = []

    for table in model.tables:
        if not table.columns:
            lines.append(f"-- {table.name}: tabla sin columnas")
            continue

        single_pk = (
            table.primary_key[0] if len(table.primary_key) == 1 else None
        )
        definitions = []

        for column in table.columns:
            parts = [quote_identifier(column.name), column.type or "TEXT"]

            if column.name == single_pk:
                parts.append("PRIMARY KEY")

            if column.not_null:
                parts.append("NOT NULL")

            if column.default is not None and str(column.default) != "":
                parts.append(f"DEFAULT {column.default}")

            definitions.append("  " + " ".join(parts))

        if len(table.primary_key) > 1:
            columns = ", ".join(
                quote_identifier(name) for name in table.primary_key
            )
            definitions.append(f"  PRIMARY KEY ({columns})")

        for index in table.indexes:
            if not index.unique or not index.columns:
                continue
            if _same_columns(index.columns, table.primary_key):
                continue
            columns = ", ".join(
                quote_identifier(name) for name in index.columns
            )
            definitions.append(f"  UNIQUE ({columns})")

        for foreign_key in table.foreign_keys:
            columns = ", ".join(
                quote_identifier(name) for name in foreign_key.columns
            )
            reference = (
                f"REFERENCES {quote_identifier(foreign_key.ref_table)}"
            )

            if foreign_key.ref_columns:
                ref_columns = ", ".join(
                    quote_identifier(name)
                    for name in foreign_key.ref_columns
                )
                reference += f" ({ref_columns})"

            actions = ""
            if foreign_key.on_delete.upper() != "NO ACTION":
                actions += f" ON DELETE {foreign_key.on_delete}"
            if foreign_key.on_update.upper() != "NO ACTION":
                actions += f" ON UPDATE {foreign_key.on_update}"

            definitions.append(
                f"  FOREIGN KEY ({columns}) {reference}{actions}"
            )

        lines.append(f"CREATE TABLE {quote_identifier(table.name)} (")
        lines.append(",\n".join(definitions))
        lines.append(");")
        lines.append("")

    for view in model.views:
        if view.sql:
            lines.append(view.sql.rstrip(";") + ";")
            lines.append("")

    for table in model.tables:
        for index in table.indexes:
            if (
                    index.unique
                    or index.origin != "c"
                    or not index.columns
            ):
                continue
            columns = ", ".join(
                quote_identifier(name) for name in index.columns
            )
            lines.append(
                f"CREATE INDEX {quote_identifier(index.name)} "
                f"ON {quote_identifier(table.name)} ({columns});"
            )

    return "\n".join(lines).strip() + "\n"


def analyze_schema(model: SchemaModel) -> SchemaAnalysis:
    relationships = _build_relationships(model)
    many_to_many = _build_many_to_many(model)
    cycles = _build_cycles(model)
    findings = _build_findings(model, many_to_many, cycles)

    return SchemaAnalysis(
        model=model,
        relationships=relationships,
        many_to_many=many_to_many,
        cycles=cycles,
        findings=findings,
        ddl=generate_ddl(model),
    )

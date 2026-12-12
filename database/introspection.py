from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

def quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'

@dataclass
class ColumnInfo:
    name: str
    type: str
    not_null: bool
    default: str | None
    primary_key_position: int

    @property
    def is_primary_key(self) -> bool:
        return self.primary_key_position > 0

    @property
    def nullable(self) -> bool:
        return not self.not_null and not self.is_primary_key


@dataclass(frozen=True)
class ForeignKeyInfo:
    id: int
    table: str
    columns: tuple[str, ...]
    ref_table: str
    ref_columns: tuple[str, ...]
    on_update: str
    on_delete: str

@dataclass(frozen=True)
class IndexInfo:
    name: str
    unique: bool
    origin: str
    partial: bool
    columns: tuple[str, ...]


@dataclass(frozen=True)
class TableInfo:
    name: str
    sql: str | None
    columns: tuple[ColumnInfo, ...]
    primary_key: tuple[str, ...]
    foreign_keys: tuple[ForeignKeyInfo, ...]
    indexes: tuple[IndexInfo, ...]
    row_count: int

    @property
    def column_names(self) -> tuple[str, ...]:
        return tuple(column.name for column in self.columns)


@dataclass(frozen=True)
class ViewInfo:
    name: str
    sql: str | None


@dataclass(frozen=True)
class TriggerInfo:
    name: str
    table: str
    sql: str | None


@dataclass(frozen=True)
class ForeignKeyViolation:
    table: str
    rowid: int | None
    parent: str
    fkid: int | None


@dataclass(frozen=True)
class SchemaModel:
    path: str
    tables: tuple[TableInfo, ...]
    views: tuple[ViewInfo, ...]
    triggers: tuple[TriggerInfo, ...]
    integrity_check: str
    foreign_key_violations: tuple[ForeignKeyViolation, ...]
    loaded_at: str

    @property
    def table_map(self) -> dict[str, TableInfo]:
        return {table.name: table for table in self.tables}

    @property
    def total_rows(self) -> int:
        return sum(table.row_count for table in self.tables)

def _connect_readonly(path: Path) -> sqlite3.Connection:
    uri = f"{path.resolve().as_uri()}?mode=ro"
    connection = sqlite3.connect(uri, uri=True)
    connection.row_factory = sqlite3.Row
    return connection

def table_columns(connection: sqlite3.Connection, table_name: str) -> tuple[ColumnInfo, ...]:
    rows = connection.execute(
        f"PRAGMA table_info({quote_identifier(table_name)})"
    ).fetchall()
    return tuple(
        ColumnInfo(
            name=row["name"],
            type=row["type"],
            not_null=bool(row["notnull"]),
            default=row["dflt_value"],
            primary_key_position=row["pk"]
        )
        for row in rows
    )

def _table_foreign_keys( connection: sqlite3.Connection, table: str ) -> tuple[ForeignKeyInfo, ...]:
    grouped: dict[int, list[sqlite3.Row]] = {}
    for row in connection.execute(
            f"PRAGMA foreign_key_list({quote_identifier(table)})"
    ):
        grouped.setdefault(int(row["id"]), []).append(row)

    result = []
    for foreign_key_id in sorted(grouped):
        rows = sorted(grouped[foreign_key_id], key=lambda row: int(row["seq"]))
        first = rows[0]
        result.append(
            ForeignKeyInfo(
                id=foreign_key_id,
                table=table,
                columns=tuple(str(row["from"]) for row in rows),
                ref_table=str(first["table"]),
                ref_columns=tuple(
                    str(row["to"]) for row in rows if row["to"] is not None
                ),
                on_update=str(first["on_update"] or "NO ACTION"),
                on_delete=str(first["on_delete"] or "NO ACTION"),
            )
        )
    return tuple(result)


def _table_indexes( connection: sqlite3.Connection, table: str ) -> tuple[IndexInfo, ...]:
    result = []
    for row in connection.execute(
            f"PRAGMA index_list({quote_identifier(table)})"
    ):
        info = connection.execute(
            f"PRAGMA index_info({quote_identifier(str(row['name']))})"
        ).fetchall()
        result.append(
            IndexInfo(
                name=str(row["name"]),
                unique=bool(row["unique"]),
                origin=str(row["origin"]),
                partial=bool(row["partial"]) if "partial" in row.keys() else False,
                columns=tuple(
                    str(item["name"]) for item in info if item["name"] is not None
                ),
            )
        )
    return tuple(result)



def _row_count(connection: sqlite3.Connection, table: str) -> int:
    try:
        row = connection.execute(
            f"SELECT COUNT(*) AS total FROM {quote_identifier(table)}"
        ).fetchone()
        return int(row["total"])
    except sqlite3.DatabaseError:
        return 0


def load_schema(db_path: str | Path) -> SchemaModel:
    path = Path(db_path)
    if not path.exists():
        raise FileNotFoundError(f"No existe la base de datos: {path}")

    connection = _connect_readonly(path)
    try:
        objects = connection.execute(
            "SELECT type, name, tbl_name, sql FROM sqlite_master "
            "WHERE name NOT LIKE 'sqlite_%' ORDER BY type, name"
        ).fetchall()

        tables = []
        for obj in objects:
            if obj["type"] != "table":
                continue

            columns = table_columns(connection, str(obj["name"]))
            tables.append(
                TableInfo(
                    name=str(obj["name"]),
                    sql=obj["sql"],
                    columns=columns,
                    primary_key=tuple(
                        column.name
                        for column in sorted(
                            columns, key=lambda item: item.primary_key_position
                        )
                        if column.is_primary_key
                    ),
                    foreign_keys=_table_foreign_keys(
                        connection, str(obj["name"])
                    ),
                    indexes=_table_indexes(connection, str(obj["name"])),
                    row_count=_row_count(connection, str(obj["name"])),
                )
            )

        integrity_rows = connection.execute("PRAGMA integrity_check").fetchall()
        integrity = "; ".join(str(row[0]) for row in integrity_rows) or "ok"

        violations = tuple(
            ForeignKeyViolation(
                table=str(row["table"]),
                rowid=int(row["rowid"]) if row["rowid"] is not None else None,
                parent=str(row["parent"]),
                fkid=int(row["fkid"]) if row["fkid"] is not None else None,
            )
            for row in connection.execute("PRAGMA foreign_key_check").fetchall()
        )

        return SchemaModel(
            path=str(path.resolve()),
            tables=tuple(tables),
            views=tuple(
                ViewInfo(name=str(obj["name"]), sql=obj["sql"])
                for obj in objects
                if obj["type"] == "view"
            ),
            triggers=tuple(
                TriggerInfo(
                    name=str(obj["name"]),
                    table=str(obj["tbl_name"]),
                    sql=obj["sql"],
                )
                for obj in objects
                if obj["type"] == "trigger"
            ),
            integrity_check=integrity,
            foreign_key_violations=violations,
            loaded_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        )
    finally:
        connection.close()



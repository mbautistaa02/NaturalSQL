from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Any
from database.schema_analysis import SchemaAnalysis, analyze_schema
from database.introspection import ColumnInfo, TableInfo, load_schema


def normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_text = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return ascii_text.lower().replace("_", "").replace(" ", "")


def split_identifier(name: str) -> list[str]:
    step1 = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    step2 = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", step1)
    return [t.lower() for t in re.split(r"[^A-Za-z0-9]+", step2) if t]


def spanish_plurals(word: str) -> list[str]:
    w = normalize(word)
    if not w or len(w) < 3:
        return [w] if w else []

    variants = {w}
    if w.endswith("es") and len(w) > 4:
        variants.add(w[:-2])
    elif w.endswith("s") and len(w) > 3:
        variants.add(w[:-1])
    else:
        if w[-1] in "aeiou":
            variants.add(w + "s")
        elif w.endswith("z"):
            variants.add(w[:-1] + "ces")
        else:
            variants.add(w + "es")
    return sorted(variants)


TOKEN_GLOSSARY: dict[str, list[str]] = {
    "id": ["id", "codigo", "identificador"],
    "code": ["codigo", "clave"],
    "cd": ["codigo", "clave"],
    "no": ["numero", "nro"],
    "num": ["numero", "nro"],
    "name": ["nombre"],
    "fname": ["nombre", "primernombre"],
    "mname": ["segundonombre"],
    "lname": ["apellido"],
    "desc": ["descripcion"],
    "description": ["descripcion"],
    "addr": ["direccion", "domicilio"],
    "address": ["direccion", "domicilio"],
    "tel": ["telefono"],
    "phone": ["telefono"],
    "email": ["correo", "email"],
    "mail": ["correo", "email"],
    "date": ["fecha"],
    "dt": ["fecha"],
    "dob": ["fechanacimiento", "nacimiento"],
    "year": ["ano", "anio"],
    "yr": ["ano", "anio"],
    "semester": ["semestre"],
    "type": ["tipo", "categoria"],
    "kind": ["tipo"],
    "status": ["estado"],
    "state": ["estado"],
    "price": ["precio", "valor"],
    "cost": ["costo", "valor"],
    "amount": ["monto", "total"],
    "total": ["total"],
    "qty": ["cantidad"],
    "quantity": ["cantidad"],
}

ROOT_CONCEPT_HINTS: dict[str, list[str]] = {
    "nombre": ["primernombre", "nombre", "fname", "name", "titulo", "title", "denominacion"],
    "descripcion": ["descripcion", "desc", "description", "detalle"],
    "tipo": ["tipo", "type", "kind", "categoria", "category", "lectype"],
    "estado": ["estado", "status", "state"],
    "fecha": ["fecha", "date", "dt", "startdate", "created"],
    "telefono": ["telefono", "phone", "tel"],
    "direccion": ["direccion", "address", "addr", "domicilio"],
    "correo": ["correo", "email", "mail"],
    "precio": ["precio", "costo", "monto", "price", "cost", "amount", "total"],
}


def _column_aliases(col: ColumnInfo) -> list[str]:
    tokens = split_identifier(col.name)
    raw: list[str] = [col.name.lower()]
    if tokens:
        raw.append("".join(tokens))

    mapped_parts: list[list[str]] = []
    for tok in tokens:
        gloss = list(TOKEN_GLOSSARY.get(tok, [tok]))
        expanded: list[str] = []
        for g in gloss:
            expanded.extend(spanish_plurals(g))
        mapped_parts.append(list(dict.fromkeys(expanded)))

    if mapped_parts:
        primary = "".join(parts[0] for parts in mapped_parts if parts)
        if primary:
            raw.extend(spanish_plurals(primary))
        if len(mapped_parts) >= 2:
            if mapped_parts[-1]:
                raw.extend(mapped_parts[-1][:2])
            if mapped_parts[0]:
                raw.extend(mapped_parts[0][:2])
        if tokens and tokens[0] in {"id", "code", "cd", "cod", "no", "num"}:
            raw.extend(["id", "codigo"])

    seen: set[str] = set()
    out: list[str] = []
    for item in raw:
        norm = normalize(item)
        if norm and norm not in seen:
            seen.add(norm)
            out.append(norm)
    return out


def _entity_aliases_for_table(table: TableInfo) -> list[str]:
    tokens = split_identifier(table.name)
    candidates: list[str] = [table.name.lower()]
    if tokens:
        candidates.append("".join(tokens))
        for tok in tokens:
            for g in TOKEN_GLOSSARY.get(tok, [tok]):
                candidates.extend(spanish_plurals(g))
        candidates.extend(spanish_plurals("".join(tokens)))

    seen: set[str] = set()
    out: list[str] = []
    for c in candidates:
        n = normalize(c)
        if n and n not in seen:
            seen.add(n)
            out.append(n)
    return out


def _detect_date_columns(analysis: SchemaAnalysis) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    for table in analysis.model.tables:
        for col in table.columns:
            col_type = (col.type or "").upper()
            tokens = set(split_identifier(col.name))
            is_type = any(k in col_type for k in ("DATE", "TIME", "TIMESTAMP"))
            is_name = bool(tokens & {"date", "dt", "fecha", "dob"}) or any(
                t.endswith("date") or t.startswith("fecha") for t in tokens
            )
            if is_type or is_name:
                found.append((table.name, col.name))
    return found


def _detect_root_overrides(analysis: SchemaAnalysis) -> dict[tuple[str, str], str]:
    overrides: dict[tuple[str, str], str] = {}
    for table in analysis.model.tables:
        for concept, hints in ROOT_CONCEPT_HINTS.items():
            for hint in hints:
                matched_col: str | None = None
                for col in table.columns:
                    col_tokens = set(split_identifier(col.name))
                    col_norm = normalize(col.name)
                    if hint in col_tokens or col_norm.endswith(hint) or hint in col_norm:
                        matched_col = col.name
                        break
                if matched_col:
                    overrides[(table.name, normalize(concept))] = matched_col
                    break
    return overrides


def build_catalog_payload(
        analysis: SchemaAnalysis,
        extra_entity_aliases: dict[str, str] | None = None,
        extra_root_overrides: dict[tuple[str, str], str] | None = None,
        computed_fields: dict[tuple[str, str], tuple[str, str, str]] | None = None,
        aggregate_views: set[str] | None = None,
) -> dict[str, Any]:
    tables_dict: dict[str, dict[str, Any]] = {}
    entity_aliases: dict[str, str] = {}

    for table in analysis.model.tables:
        tables_dict[table.name] = {
            "pk": ",".join(table.primary_key),
            "columns": {col.name: _column_aliases(col) for col in table.columns},
        }
        for alias in _entity_aliases_for_table(table):
            entity_aliases.setdefault(alias, table.name)

    if extra_entity_aliases:
        for alias, target_table in extra_entity_aliases.items():
            entity_aliases[normalize(alias)] = target_table

    foreign_keys: list[tuple[str, str, str, str]] = []
    for rel in analysis.relationships:
        for c_col, p_col in zip(rel.child_columns, rel.parent_columns):
            foreign_keys.append((rel.child_table, c_col, rel.parent_table, p_col))

    root_overrides = _detect_root_overrides(analysis)
    if extra_root_overrides:
        for (tbl, attr), col_name in extra_root_overrides.items():
            root_overrides[(tbl, normalize(attr))] = col_name

    return {
        "tables": tables_dict,
        "date_columns": _detect_date_columns(analysis),
        "foreign_keys": foreign_keys,
        "entity_aliases": entity_aliases,
        "root_attribute_overrides": root_overrides,
        "computed_fields": computed_fields or {},
        "aggregate_views": sorted(normalize(x) for x in (aggregate_views or set())),
    }


def render_catalog_module(payload: dict[str, Any]) -> str:
    lines: list[str] = [
        "from __future__ import annotations",
        "",
        "import unicodedata",
        "from dataclasses import dataclass",
        "from typing import Any, Optional",
        "",
        "",
        "def normalize(text: str) -> str:",
        '    decomposed = unicodedata.normalize("NFKD", text)',
        '    ascii_text = "".join(ch for ch in decomposed if not unicodedata.combining(ch))',
        '    return ascii_text.lower().replace("_", "").replace(" ", "")',
        "",
        "",
        "@dataclass(frozen=True)",
        "class ForeignKey:",
        "    table: str",
        "    column: str",
        "    ref_table: str",
        "    ref_column: str",
        "",
        "",
        "@dataclass(frozen=True)",
        "class JoinEdge:",
        "    from_table: str",
        "    from_column: str",
        "    to_table: str",
        "    to_column: str",
        "",
        "",
        "TABLES: dict[str, dict[str, Any]] = {",
    ]

    for tbl_name, meta in payload["tables"].items():
        lines.append(f"    {tbl_name!r}: {{")
        lines.append(f'        "pk": {meta["pk"]!r},')
        lines.append('        "columns": {')
        for col_name, aliases in meta["columns"].items():
            lines.append(f"            {col_name!r}: {aliases!r},")
        lines.append("        },")
        lines.append("    },")
    lines.append("}")
    lines.append("")

    lines.append("DATE_COLUMNS: set[tuple[str, str]] = {")
    for tbl_name, col_name in payload["date_columns"]:
        lines.append(f"    ({tbl_name!r}, {col_name!r}),")
    lines.append("}")
    lines.append("")

    lines.append("FOREIGN_KEYS: list[ForeignKey] = [")
    for tbl, col, ref_tbl, ref_col in payload["foreign_keys"]:
        lines.append(f"    ForeignKey({tbl!r}, {col!r}, {ref_tbl!r}, {ref_col!r}),")
    lines.append("]")
    lines.append("")

    lines.append("ENTITY_ALIASES: dict[str, str] = {")
    for alias, tbl_name in payload["entity_aliases"].items():
        lines.append(f"    {alias!r}: {tbl_name!r},")
    lines.append("}")
    lines.append("")

    lines.append("ROOT_ATTRIBUTE_OVERRIDES: dict[tuple[str, str], str] = {")
    for (tbl_name, attr), col_name in payload["root_attribute_overrides"].items():
        lines.append(f"    ({tbl_name!r}, {attr!r}): {col_name!r},")
    lines.append("}")
    lines.append("")

    lines.append("COMPUTED_FIELDS: dict[tuple[str, str], tuple[str, str, str]] = {")
    for (root_tbl, attr), spec in payload["computed_fields"].items():
        lines.append(f"    ({root_tbl!r}, {normalize(attr)!r}): {spec!r},")
    lines.append("}")
    lines.append("")

    lines.append(f"AGGREGATE_VIEWS: set[str] = {set(payload['aggregate_views'])!r}")
    lines.append("")

    lines.extend([
        "_ENTITY_INDEX = {normalize(k): v for k, v in ENTITY_ALIASES.items()}",
        "",
        "_COLUMN_INDEX: dict[str, dict[str, list[str]]] = {}",
        "for _table, _meta in TABLES.items():",
        "    _idx: dict[str, list[str]] = {}",
        '    for _column, _aliases in _meta["columns"].items():',
        "        for _alias in _aliases + [_column]:",
        "            _idx.setdefault(normalize(_alias), []).append(_column)",
        "    _COLUMN_INDEX[_table] = _idx",
        "",
        "",
        "class DatabaseCatalog:",
        "    def normalize(self, text: str) -> str:",
        "        return normalize(text)",
        "",
        "    def find_entity(self, name: str) -> Optional[str]:",
        "        return _ENTITY_INDEX.get(normalize(name))",
        "",
        "    def find_columns(self, table: str, name: str) -> list[str]:",
        "        return list(_COLUMN_INDEX.get(table, {}).get(normalize(name), []))",
        "",
        "    def find_root_override(self, table: str, name: str) -> Optional[str]:",
        "        return ROOT_ATTRIBUTE_OVERRIDES.get((table, normalize(name)))",
        "",
        "    def neighbors(self, table: str) -> list[JoinEdge]:",
        "        edges: list[JoinEdge] = []",
        "        for fk in FOREIGN_KEYS:",
        "            if fk.table == table:",
        "                edges.append(JoinEdge(table, fk.column, fk.ref_table, fk.ref_column))",
        "            elif fk.ref_table == table:",
        "                edges.append(JoinEdge(table, fk.ref_column, fk.table, fk.column))",
        "        return edges",
        "",
        "    def is_date_column(self, table: str, column: str) -> bool:",
        "        return (table, column) in DATE_COLUMNS",
        "",
        "    def get_computed_field(self, root: str, name: str):",
        "        return COMPUTED_FIELDS.get((root, normalize(name)))",
        "",
        "    def is_aggregate_view(self, name: str) -> bool:",
        "        return normalize(name) in AGGREGATE_VIEWS",
        "",
        "    def get_display_column(self, table: str) -> Optional[str]:",
        '        col = self.find_root_override(table, "nombre")',
        "        if col is None:",
        '            cols = self.find_columns(table, "nombre")',
        "            col = cols[0] if cols else None",
        "        return col",
        "",
        "",
        "def find_entity(name: str) -> Optional[str]:",
        "    return _ENTITY_INDEX.get(normalize(name))",
        "",
        "",
        "def find_columns(table: str, name: str) -> list[str]:",
        "    return list(_COLUMN_INDEX.get(table, {}).get(normalize(name), []))",
        "",
        "",
        "def find_root_override(table: str, name: str) -> Optional[str]:",
        "    return ROOT_ATTRIBUTE_OVERRIDES.get((table, normalize(name)))",
        "",
        "",
        "def neighbors(table: str) -> list[JoinEdge]:",
        "    return DatabaseCatalog().neighbors(table)",
        "",
    ])

    return "\n".join(lines)


def generate_catalog_from_db(
        db_path: str | Path,
        output_path: str | Path,
        *,
        extra_entity_aliases: dict[str, str] | None = None,
        extra_root_overrides: dict[tuple[str, str], str] | None = None,
        computed_fields: dict[tuple[str, str], tuple[str, str, str]] | None = None,
        aggregate_views: set[str] | None = None,
) -> SchemaAnalysis:
    model = load_schema(db_path)
    analysis = analyze_schema(model)
    payload = build_catalog_payload(
        analysis,
        extra_entity_aliases=extra_entity_aliases,
        extra_root_overrides=extra_root_overrides,
        computed_fields=computed_fields,
        aggregate_views=aggregate_views,
    )
    Path(output_path).write_text(render_catalog_module(payload), encoding="utf-8")
    return analysis


def run():
    ROOT_DIR = Path(__file__).resolve().parent.parent
    db_path = ROOT_DIR / "identifier.sqlite"
    output_path = ROOT_DIR / "database/catalog.py"

    generate_catalog_from_db(db_path, output_path)
    print(f"Catálogo generado en: {output_path}")


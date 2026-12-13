from dataclasses import dataclass, field
from typing import Any, Optional

from src.ast.nodes import Aggregate, Attribute, Condition, OrderBy, Query, Relation, Mutation
from src.errors.compilation_errors import SemanticError
from src.generator.dialects import Dialect, SQLiteDialect
from pathlib import Path
from database import generate_catalog

# Siempre lo genera en caso de que se suba una nueva base de datos, para evitar inconsistencias.
if not Path(__file__).parent.joinpath("catalog.py").exists() or Path(__file__).parent.joinpath("catalog.py").exists():
    generate_catalog.run()
    from database import catalog as default_catalog


@dataclass
class Join:
    table: str
    alias: str
    condition: str


@dataclass
class ResolvedQuery:
    select: list
    from_table: str
    from_alias: str
    joins: list = field(default_factory=list)
    where: list = field(default_factory=list)
    params: list = field(default_factory=list)
    group_by: list = field(default_factory=list)
    order_by: list = field(default_factory=list)
    limit: Optional[int] = None
    distinct: bool = False


@dataclass
class ResolvedMutation:
    operation: str
    table: str
    assignments: list = field(default_factory=list)
    where: list = field(default_factory=list)
    params: list = field(default_factory=list)


AGGREGATE_LABELS = {
    "AVG": "PROMEDIO",
    "SUM": "SUMA",
    "MIN": "MINIMO",
    "MAX": "MAXIMO",
    "COUNT": "CANTIDAD",
}

COUNT_LIKE = {"numero", "total", "cantidad", "cuenta", "cuantos", "cuantas"}

AGGREGATE_VIEWS = {"promedio", "gpa"}


class _DefaultCatalog:
    def normalize(self, text: str) -> str:
        return default_catalog.normalize(text)

    def find_entity(self, name: str):
        entity_aliases = {
            "asignatura": "CURSO",
            "asignaturas": "CURSO",
            "materia": "CURSO",
            "materias": "CURSO",
            "docente": "PROFESOR",
            "docentes": "PROFESOR",
            "profesor": "PROFESOR",
            "profesores": "PROFESOR",
            "alumno": "ESTUDIANTE",
            "alumnos": "ESTUDIANTE",
            "telefono": "PERSONA",
        }
        normalized = default_catalog.normalize(name)
        return entity_aliases.get(normalized) or default_catalog.find_entity(name)

    def find_columns(self, table: str, name: str):
        normalized = default_catalog.normalize(name)
        aliases = {
            "creaditos": "creditos",
            "credito": "creditos",
            "codnombre": "codcurso",
            "codigonombre": "codcurso",
            "asignatura": "nombrecurso",
            "asignaturas": "nombrecurso",
            "materia": "nombrecurso",
            "materias": "nombrecurso",
            "calificacion": "notaseccion",
            "calificaciones": "notaseccion",
            "nota": "notaseccion",
            "notas": "notaseccion",
            "telefono": "telefono",
            "teléfono": "telefono",
            "direccion": "direccion",
            "dirección": "direccion",
            "departamentos": "nombredepto",
            "departamento": "nombredepto",
        }
        resolved_name = aliases.get(normalized, name)
        columns = default_catalog.find_columns(table, resolved_name)
        if not columns and normalized in {"nombre", "nombres"}:
            columns = default_catalog.find_columns(table, "NombreCurso")
        return columns

    def find_root_override(self, table: str, name: str):
        return default_catalog.find_root_override(table, name)

    def neighbors(self, table: str):
        return default_catalog.neighbors(table)

    def is_date_column(self, table: str, column: str) -> bool:
        return (table, column) in default_catalog.DATE_COLUMNS

    def get_computed_field(self, root: str, name: str):
        if name == "edad":
            return ("ESTUDIANTE", "FechaNacimiento", "age")
        return None

    def is_aggregate_view(self, name: str) -> bool:
        return name in AGGREGATE_VIEWS

    def get_display_column(self, table: str):
        column = default_catalog.find_root_override(table, "nombre")
        if column is None:
            columns = default_catalog.find_columns(table, "nombre")
            column = columns[0] if columns else None
        return column


class SemanticAnalyzer:
    def __init__(self, catalog: Any = None, dialect: Optional[Dialect] = None):
        if isinstance(catalog, Dialect) and dialect is None:
            dialect = catalog
            catalog = None
        self.catalog = catalog or _DefaultCatalog()
        self.dialect = dialect or SQLiteDialect()

    def analyze(self, query: Query) -> ResolvedQuery:
        if isinstance(query, Mutation):
            root = self.catalog.find_entity(query.entity)
            if root is None:
                raise SemanticError(f"Entidad no reconocida: {query.entity}")

            assignments = []
            params = []
            for attribute, value in query.assignments:
                columns = self.catalog.find_columns(root, attribute.name)
                if not columns:
                    raise SemanticError(f"Columna no reconocida: {attribute.name}")
                assignments.append((columns[0], value))
                if value is not None:
                    params.append(value)

            where = []
            for condition in query.conditions:
                columns = self.catalog.find_columns(root, condition.attribute.name)
                if not columns:
                    raise SemanticError(f"Columna no reconocida: {condition.attribute.name}")

                column = columns[0]
                if condition.operator == "BETWEEN":
                    sql = f"{column} BETWEEN {self.dialect.parameter(len(params) + 1)} AND {self.dialect.parameter(len(params) + 2)}"
                    params.extend([condition.value, condition.value2])
                elif condition.operator == "LIKE":
                    sql = f"{column} LIKE {self.dialect.parameter(len(params) + 1)}"
                    params.append(condition.value)
                else:
                    sql = f"{column} {condition.operator} {self.dialect.parameter(len(params) + 1)}"
                    params.append(condition.value)

                where.append(f"NOT ({sql})" if condition.negated else sql)

            if query.operation in {"UPDATE", "DELETE"} and not where:
                raise SemanticError("Las operaciones UPDATE y DELETE requieren una condición WHERE.")

            return ResolvedMutation(
                operation=query.operation,
                table=root,
                assignments=assignments,
                where=where,
                params=params,
            )

        root = self.catalog.find_entity(query.entity)
        if root is None:
            raise SemanticError(f"Entidad no reconocida: {query.entity}")

        resolver = _Resolver(root, self.catalog, self.dialect)

        group_by = []
        group_expression = None
        if query.group_by:
            group_expression = resolver.resolve_attribute(query.group_by)
            group_by.append(group_expression)

        if query.group_by:
            group_select = f"{group_expression} AS {query.group_by.name.upper()}"
            if (
                    len(query.projection) == 1
                    and isinstance(query.projection[0], Aggregate)
            ):
                select = [group_select, resolver.select_item(query.projection[0])]
            elif any(isinstance(item, Aggregate) for item in query.projection):
                selected = [resolver.select_item(item) for item in query.projection]
                select = selected
                for item in query.projection:
                    if isinstance(item, Attribute):
                        expression = resolver.resolve_attribute(item)
                        if expression not in group_by:
                            group_by.append(expression)
            elif (
                    len(query.projection) == 1
                    and isinstance(query.projection[0], Attribute)
                    and self.catalog.normalize(query.projection[0].name) in COUNT_LIKE
            ):
                select = [group_select, "COUNT(*) AS TOTAL"]
            else:
                select = [group_select, "COUNT(*) AS TOTAL"]
        elif query.count:
            select = ["COUNT(*) AS TOTAL"]
        elif query.projection:
            select = [resolver.select_item(item) for item in query.projection]
        else:
            select = [f"{resolver.root_alias}.*"]

        for join_relation in query.joins:
            if query.group_by:
                raise SemanticError(
                    "No se puede combinar una agrupación con una unión explícita."
                )
            target, path = resolver.join_entity(join_relation.entity)
            resolver._ensure_path(path)
            expression, label = resolver.join_name(target, join_relation.entity)
            select.append(f"{expression} AS {label}")

        where = []
        for index, condition in enumerate(query.conditions):
            resolved_condition = resolver.resolve_condition(condition)
            if index == 0:
                where.append(resolved_condition)
            else:
                connector = getattr(condition, "logical_operator", "AND")
                where.append(f"{connector} {resolved_condition}")
        where.extend(resolver.extra_conditions)
        for relation in query.relations:
            condition = resolver.resolve_relation(relation)
            if condition:
                where.append(condition)

        order_by = []
        if query.order:
            order_by.append(resolver.resolve_order(query.order))
            for condition in resolver.extra_conditions:
                if condition not in where:
                    where.append(condition)

        return ResolvedQuery(
            select=select,
            from_table=root,
            from_alias=resolver.root_alias,
            joins=resolver.joins,
            where=where,
            params=resolver.params,
            group_by=group_by,
            order_by=order_by,
            limit=query.limit,
            distinct=query.distinct,
        )


class _Resolver:
    def __init__(self, root: str, catalog: Any, dialect: Dialect):
        self.root = root
        self.catalog = catalog
        self.dialect = dialect
        self.root_alias = "t1"
        self.aliases = {root: self.root_alias}
        self.joins = []
        self.extra_conditions = []
        self.params = []
        self._counter = 2
        self._edges_done = set()

    def _next_alias(self) -> str:
        alias = f"t{self._counter}"
        self._counter += 1
        return alias

    def _param(self, value: Any) -> str:
        self.params.append(value)
        return self.dialect.parameter(len(self.params))

    def select_item(self, item) -> str:
        if isinstance(item, Aggregate):
            if item.function == "COUNT" and item.attribute is None:
                expression = "COUNT(*)"
            else:
                expression = f"{item.function}({self.resolve_attribute(item.attribute)})"
            return f"{expression} AS {AGGREGATE_LABELS[item.function]}"
        if self.catalog.normalize(item.name) in COUNT_LIKE:
            return "COUNT(*) AS TOTAL"
        expression = self.resolve_attribute(item)
        return f"{expression} AS {item.name.upper()}"

    def resolve_attribute(self, attribute: Attribute) -> str:
        return self._resolve_attribute(attribute)[0]

    def _resolve_attribute(self, attribute: Attribute):
        name = self.catalog.normalize(attribute.name)

        if name == "gpa":
            return self._gpa_expression(), None, None

        root_aliases = {
            ("ESTUDIANTE", "nombre"): ("PERSONA", "PrimerNombre"),
            ("ESTUDIANTE", "nombres"): ("PERSONA", "PrimerNombre"),
            ("ESTUDIANTE", "apellido"): ("PERSONA", "Apellido"),
            ("ESTUDIANTE", "apellidos"): ("PERSONA", "Apellido"),
            ("CURSO", "codigo"): ("CURSO", "CodCurso"),
            ("CURSO", "código"): ("CURSO", "CodCurso"),
            ("ESTUDIANTE", "codigo"): ("ESTUDIANTE", "PersonaID"),
            ("ESTUDIANTE", "código"): ("ESTUDIANTE", "PersonaID"),
            ("DEPARTAMENTO", "codigo"): ("DEPARTAMENTO", "CodDepto"),
            ("DEPARTAMENTO", "código"): ("DEPARTAMENTO", "CodDepto"),
        }
        root_alias = root_aliases.get((self.root, name))
        if root_alias:
            table, column = root_alias
            path = self._find_table(table)
            self._ensure_path(path)
            expression = f"{self.aliases[table]}.{column}"
            return expression, table, column

        computed = self.catalog.get_computed_field(self.root, name)
        if computed:
            table, col, fn_name = computed
            path = self._find_table(table)
            self._ensure_path(path)
            alias = self.aliases[table]
            if fn_name == "age":
                expression = self.dialect.age(alias)
            else:
                expression = getattr(self.dialect, fn_name)(alias, col)
            return expression, None, None

        override = self.catalog.find_root_override(self.root, name)
        if override:
            expression = f"{self.root_alias}.{override}"
            return expression, self.root, override

        table, column, path = self._find_attribute(name)
        self._ensure_path(path)
        expression = f"{self.aliases[table]}.{column}"
        return expression, table, column

    def resolve_condition(self, condition: Condition) -> str:
        name = self.catalog.normalize(condition.attribute.name)

        if self.catalog.is_aggregate_view(name):
            sql = self._aggregate_condition(condition)
            return f"NOT ({sql})" if condition.negated else sql

        expression, table, column = self._resolve_attribute(condition.attribute)
        is_date = (
                table is not None
                and column is not None
                and self.catalog.is_date_column(table, column)
        )

        if condition.operator == "BETWEEN":
            if is_date and isinstance(condition.value, int):
                expression = self.dialect.year(expression)
            first = self._param(condition.value)
            second = self._param(condition.value2)
            sql = f"{expression} BETWEEN {first} AND {second}"
        else:
            if is_date and isinstance(condition.value, int):
                expression = self.dialect.year(expression)
            if condition.operator in {"CONTAINS", "CONTIENE"}:
                sql = f"{expression} LIKE {self._param(f'%{condition.value}%')}"
            elif condition.operator in {"STARTS", "EMPIEZA"}:
                sql = f"{expression} LIKE {self._param(f'{condition.value}%')}"
            elif condition.operator in {"ENDS", "TERMINA"}:
                sql = f"{expression} LIKE {self._param(f'%{condition.value}')}"
            elif condition.operator == "LIKE":
                sql = f"{expression} LIKE {self._param(condition.value)}"
            else:
                sql = f"{expression} {condition.operator} {self._param(condition.value)}"

        return f"NOT ({sql})" if condition.negated else sql

    def resolve_order(self, order: OrderBy) -> str:
        name = self.catalog.normalize(order.attribute.name)
        if name in AGGREGATE_VIEWS:
            expression = self._gpa_expression()
        else:
            expression = self.resolve_attribute(order.attribute)
        return f"{expression} {order.direction}"

    def join_name(self, target: str, label: str):
        column = self.catalog.get_display_column(target)
        if column:
            return f"{self.aliases[target]}.{column}", self.catalog.normalize(label).upper()

        extra = self._find_table_from(target, "PERSONA", set())
        self._ensure_path(extra)
        alias = self.aliases["PERSONA"]
        expression = f"({alias}.PrimerNombre || ' ' || {alias}.Apellido)"
        return expression, self.catalog.normalize(label).upper()

    def join_entity(self, entity_name: str):
        entity = self.catalog.find_entity(entity_name)
        if entity is None:
            raise SemanticError(f"Entidad no reconocida: {entity_name}")

        if entity == "MIEMBRO_FACULTAD" and self.root in {"CURSO", "SECCION"}:
            return "INSTRUCTOR", self._find_table("INSTRUCTOR")

        if entity == "ESTUDIANTE" and self.root in {"CURSO", "SECCION"}:
            path = self._find_table("CURSA")
            path.append(self._edge_between("CURSA", "ESTUDIANTE"))
            return "ESTUDIANTE", path

        if entity == "CURSO" and self.root == "ESTUDIANTE":
            path = self._find_table("CURSA")
            path.extend(self._find_table_from("CURSA", "CURSO", set()))
            return "CURSO", path

        if entity == "CURSO" and self.root in {"MIEMBRO_FACULTAD", "INSTRUCTOR"}:
            path = self._find_table("INSTRUCTOR")
            path.extend(self._find_table_from("INSTRUCTOR", "CURSO", set()))
            return "CURSO", path

        return entity, self._find_table(entity)

    def _edge_between(self, from_table: str, to_table: str):
        for edge in self.catalog.neighbors(from_table):
            if edge.to_table == to_table:
                return edge
        raise SemanticError(f"No existe una relación entre {from_table} y {to_table}")

    def resolve_relation(self, relation: Relation) -> Optional[str]:
        if relation.kind == "TAUGHT_BY":
            entity_target = self.catalog.find_entity(relation.entity)
            if entity_target in {None, "MIEMBRO_FACULTAD", "INSTRUCTOR"}:
                target = "INSTRUCTOR"
            else:
                target = entity_target
        else:
            target = self.catalog.find_entity(relation.entity)
            if target is None:
                raise SemanticError(f"Entidad no reconocida: {relation.entity}")

        path = self._find_table(target)

        if not path:
            if relation.qualifier_value is None:
                return None
            return self._direct_name_filter(target, relation.qualifier_value)

        combined = list(path)
        filter_sql = None

        if relation.qualifier_value:
            value = relation.qualifier_value
            if relation.qualifier_entity:
                filter_table = self.catalog.find_entity(relation.qualifier_entity)
                if filter_table is None:
                    raise SemanticError(
                        f"Entidad no reconocida: {relation.qualifier_entity}"
                    )
                blocked = {edge.from_table for edge in path} | {
                    edge.to_table for edge in path
                }
                blocked.discard(target)
                if target == "INSTRUCTOR":
                    blocked.update(
                        {"PROFESOR", "PROF_ASOCIADO", "PROF_ASISTENTE", "ASISTENTE_INV"}
                    )
                extra = self._find_table_from(target, filter_table, blocked)
                combined.extend(extra)
                alias = f"r{len(combined)}"
                filter_column = self._name_column(filter_table)
                if filter_column is None:
                    raise SemanticError(
                        f"{filter_table} no tiene un atributo de nombre"
                    )
                parameter = self._param(f"%{value}%")
                filter_sql = (
                    f"UPPER({alias}.{filter_column}) LIKE UPPER({parameter})"
                )
            else:
                extra, alias, column = self._name_filter_path(target, path)
                combined.extend(extra)
                parameter = self._param(f"%{value}%")
                if column in {"PrimerNombre", "Apellido"}:
                    filter_sql = (
                        f"(UPPER({alias}.PrimerNombre) LIKE UPPER({parameter}) "
                        f"OR UPPER({alias}.Apellido) LIKE UPPER({parameter}))"
                    )
                else:
                    filter_sql = f"UPPER({alias}.{column}) LIKE UPPER({parameter})"

        return self._path_exists(combined, filter_sql)

    def _direct_name_filter(self, table: str, value: str) -> str:
        column = self._name_column(table)
        if column is None:
            raise SemanticError(f"{table} no tiene un atributo de nombre")
        parameter = self._param(f"%{value}%")
        return f"UPPER({self.root_alias}.{column}) LIKE UPPER({parameter})"

    def _name_filter_path(self, target: str, path):
        column = self._name_column(target)

        if column:
            alias = f"r{len(path)}" if path else self.root_alias
            return [], alias, column

        blocked = {edge.from_table for edge in path} | {edge.to_table for edge in path}
        blocked.discard(target)
        extra = self._find_table_from(target, "PERSONA", blocked)
        alias = f"r{len(path) + len(extra)}"
        return extra, alias, "PrimerNombre"

    def _path_exists(self, edges, filter_sql: Optional[str]) -> str:
        first = edges[0]
        parts = [
            f"SELECT r1.{first.to_column}",
            f"FROM {first.to_table} r1",
        ]
        for index, edge in enumerate(edges[1:], start=2):
            previous_alias = f"r{index - 1}"
            current_alias = f"r{index}"
            parts.append(
                f"JOIN {edge.to_table} {current_alias} "
                f"ON {current_alias}.{edge.to_column} = {previous_alias}.{edge.from_column}"
            )
        if filter_sql:
            parts.append(f"WHERE {filter_sql}")
        subquery = " ".join(parts)
        return f"{self.root_alias}.{first.from_column} IN ({subquery})"

    def _find_table_from(self, start: str, target: str, blocked):
        if start == target:
            return []

        level = [(start, [])]
        visited = set(blocked) | {start}

        while level:
            next_level = []
            for table, path in level:
                for edge in self.catalog.neighbors(table):
                    if edge.to_table == target:
                        return path + [edge]
                    if edge.to_table not in visited:
                        visited.add(edge.to_table)
                        next_level.append((edge.to_table, path + [edge]))
            level = next_level

        raise SemanticError(f"No existe una relación entre {start} y {target}")

    def _find_table(self, target: str):
        if target == self.root:
            return []

        level = [(self.root, [])]
        visited = {self.root}

        while level:
            next_level = []
            for table, path in level:
                for edge in self.catalog.neighbors(table):
                    if edge.to_table == target:
                        return path + [edge]
                    if edge.to_table not in visited:
                        visited.add(edge.to_table)
                        next_level.append((edge.to_table, path + [edge]))
            level = next_level

        raise SemanticError(f"No existe una relación entre {self.root} y {target}")

    def _find_attribute(self, name: str):
        level = [(self.root, [])]
        visited = {self.root}

        while level:
            matches = []
            for table, path in level:
                for column in self.catalog.find_columns(table, name):
                    matches.append((table, column, path))

            if matches:
                tables = {match[0] for match in matches}
                columns = {match[1] for match in matches}
                if len(tables) > 1 or len(columns) > 1:
                    raise SemanticError(
                        f"Atributo ambiguo '{name}': "
                        f"{', '.join(sorted(tables))}. Usa un nombre más específico."
                    )
                return matches[0]

            next_level = []
            for table, path in level:
                for edge in self.catalog.neighbors(table):
                    if edge.to_table not in visited:
                        visited.add(edge.to_table)
                        next_level.append((edge.to_table, path + [edge]))
            level = next_level

        raise SemanticError(f"No se encontró el atributo '{name}' para {self.root}")

    def _ensure_path(self, path):
        for edge in path:
            key = (edge.from_table, edge.from_column, edge.to_table, edge.to_column)
            if key in self._edges_done:
                continue
            self._edges_done.add(key)

            if edge.to_table not in self.aliases:
                alias = self._next_alias()
                self.aliases[edge.to_table] = alias
                self.joins.append(
                    Join(
                        edge.to_table,
                        alias,
                        f"{alias}.{edge.to_column} = "
                        f"{self.aliases[edge.from_table]}.{edge.from_column}",
                    )
                )
            else:
                condition = (
                    f"{self.aliases[edge.to_table]}.{edge.to_column} = "
                    f"{self.aliases[edge.from_table]}.{edge.from_column}"
                )
                if condition not in self.extra_conditions:
                    self.extra_conditions.append(condition)

    def _gpa_expression(self) -> str:
        path = self._find_table("ESTUDIANTE")
        self._ensure_path(path)
        student_alias = self.aliases["ESTUDIANTE"]
        return (
            "(SELECT AVG(gpa_t.NotaSeccion) FROM CURSA gpa_t "
            f"WHERE gpa_t.PersonaID = {student_alias}.PersonaID)"
        )

    def _aggregate_condition(self, condition: Condition) -> str:
        path = self._find_table("CURSA")
        if not path:
            raise SemanticError(
                "El promedio requiere una entidad relacionada con CURSA, no CURSA directamente."
            )

        first = path[0]
        root_column = first.from_column
        first_alias = "sq1"
        parts = [
            f"SELECT {first_alias}.{first.to_column}",
            f"FROM {first.to_table} {first_alias}",
        ]

        for index, edge in enumerate(path[1:], start=2):
            previous_alias = f"sq{index - 1}"
            current_alias = f"sq{index}"
            parts.append(
                f"JOIN {edge.to_table} {current_alias} "
                f"ON {current_alias}.{edge.to_column} = {previous_alias}.{edge.from_column}"
            )

        takes_alias = f"sq{len(path)}"
        parts.append(f"GROUP BY {first_alias}.{first.to_column}")
        if condition.operator == "BETWEEN":
            first_value = self._param(condition.value)
            second_value = self._param(condition.value2)
            parts.append(
                f"HAVING AVG({takes_alias}.NotaSeccion) "
                f"BETWEEN {first_value} AND {second_value}"
            )
        else:
            parameter = self._param(condition.value)
            parts.append(
                f"HAVING AVG({takes_alias}.NotaSeccion) {condition.operator} {parameter}"
            )

        subquery = " ".join(parts)
        return f"{self.root_alias}.{root_column} IN ({subquery})"

    def _name_column(self, table: str):
        column = self.catalog.find_root_override(table, "nombre")
        if column is None:
            columns = self.catalog.find_columns(table, "nombre")
            column = columns[0] if columns else None
        return column
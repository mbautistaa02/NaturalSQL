from src.generator.dialects import Dialect
from src.semantic.analyzer import ResolvedMutation, ResolvedQuery


class SQLGenerator:
    def __init__(self, dialect: Dialect):
        self.dialect = dialect

    def generate(self, query: ResolvedQuery) -> str:
        if isinstance(query, ResolvedMutation):
            if query.operation == "INSERT":
                columns = ", ".join(column for column, _ in query.assignments)
                placeholders = []
                position = 1
                for _, value in query.assignments:
                    if value is None:
                        placeholders.append("NULL")
                    else:
                        placeholders.append(self.dialect.parameter(position))
                        position += 1
                return f"INSERT INTO {query.table} ({columns})\nVALUES ({', '.join(placeholders)})"

            if query.operation == "UPDATE":
                assignments = []
                position = 1
                for column, value in query.assignments:
                    if value is None:
                        assignments.append(f"{column} = NULL")
                    else:
                        assignments.append(f"{column} = {self.dialect.parameter(position)}")
                        position += 1
                lines = [f"UPDATE {query.table}", "SET " + ", ".join(assignments)]
                if query.where:
                    lines.append("WHERE")
                    lines.extend(f"  {condition}{' AND' if index < len(query.where) - 1 else ''}" for index, condition in enumerate(query.where))
                return "\n".join(lines)

            lines = [f"DELETE FROM {query.table}"]
            if query.where:
                lines.append("WHERE")
                lines.extend(f"  {condition}{' AND' if index < len(query.where) - 1 else ''}" for index, condition in enumerate(query.where))
            return "\n".join(lines)

        prefix = "SELECT DISTINCT" if query.distinct else "SELECT"
        lines = [prefix]

        for index, item in enumerate(query.select):
            comma = "," if index < len(query.select) - 1 else ""
            lines.append(f"  {item}{comma}")

        lines.append(f"FROM {query.from_table} {query.from_alias}")

        for join in query.joins:
            lines.append(f"JOIN {join.table} {join.alias} ON {join.condition}")

        if query.where:
            lines.append("WHERE")
            for index, condition in enumerate(query.where):
                connector = " AND" if index < len(query.where) - 1 else ""
                lines.append(f"  {condition}{connector}")

        if query.group_by:
            lines.append("GROUP BY " + ", ".join(query.group_by))

        if query.order_by:
            lines.append("ORDER BY " + ", ".join(query.order_by))

        if query.limit is not None:
            lines.append(self.dialect.limit(query.limit))

        return "\n".join(lines)


import sqlite3


class SemanticAnalyzer:

    def __init__(self, database_path):
        self.connection = sqlite3.connect(database_path)
        self.schema = self.load_schema()

    def load_schema(self):

        schema = {}

        cursor = self.connection.cursor()

        cursor.execute("""
                       SELECT name
                       FROM sqlite_master
                       WHERE type = 'table'
                         AND name NOT LIKE 'sqlite_%'
                       """)

        tables = cursor.fetchall()

        for (table,) in tables:

            cursor.execute(f'PRAGMA table_info("{table}")')

            columns = cursor.fetchall()

            schema[table.lower()] = {
                column[1].lower(): column[2].upper()
                for column in columns
            }

        return schema

    def analyze(self, ast):

        table = ast.table.lower()

        # Validar tabla
        if table not in self.schema:
            raise ValueError(
                f"La tabla '{ast.table}' no existe"
            )

        # Validar condición
        if ast.condition:

            column = ast.condition.column.lower()

            if column not in self.schema[table]:
                raise ValueError(
                    f"La columna '{column}' no existe "
                    f"en la tabla '{table}'"
                )

            column_type = self.schema[table][column]

            operator = ast.condition.operator

            value = ast.condition.value

            # Validar tipos de datos
            if column_type in ("INTEGER", "REAL"):
                try:
                    float(value)
                except ValueError:
                    raise TypeError(
                        f"La columna '{column}' "
                        "requiere un valor numérico"
                    )

        return True

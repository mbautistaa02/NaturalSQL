
class SQLGenerator:

    def generate(self, ast):

        sql = "SELECT *\n"

        # FROM
        table = self.quote_identifier(ast.table)
        sql += f"FROM {table}"

        # WHERE
        if ast.condition:
            column = self.quote_identifier(ast.condition.column)
            operator = ast.condition.operator
            value = self.format_value(ast.condition.value)

            sql += f"\nWHERE {column} {operator} {value}"

        sql += ";"

        return sql

    def quote_identifier(self, identifier):
        # Escapar identificadores para SQLite
        escaped = identifier.replace('"', '""')
        return f'"{escaped}"'

    def format_value(self, value):

        # Números
        try:
            float(value)
            return value
        except ValueError:
            pass

        # Cadenas de texto
        escaped = value.replace("'", "''")
        return f"'{escaped}'"

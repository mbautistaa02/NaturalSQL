
import sqlite3


class SQLExecutor:

    def __init__(self, database_path):
        self.connection = sqlite3.connect(database_path)
        self.connection.row_factory = sqlite3.Row

    def execute(self, sql):
        cursor = self.connection.cursor()

        cursor.execute(sql)

        columns = [description[0] for description in cursor.description]

        rows = cursor.fetchall()

        results = [dict(row) for row in rows]

        return {
            "columns": columns,
            "rows": results
        }

    def close(self):
        self.connection.close()

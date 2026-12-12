from src.generator.base import SQLGenerator
from src.generator.dialects import SQLiteDialect


class SQLiteGenerator(SQLGenerator):
    def __init__(self):
        super().__init__(SQLiteDialect())

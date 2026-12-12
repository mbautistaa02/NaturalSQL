from src.generator.base import SQLGenerator
from src.generator.dialects import OracleDialect


class OracleGenerator(SQLGenerator):
    def __init__(self):
        super().__init__(OracleDialect())

from abc import ABC, abstractmethod


class Dialect(ABC):
    name: str

    @abstractmethod
    def parameter(self, position: int) -> str:
        raise NotImplementedError

    @abstractmethod
    def year(self, expression: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def age(self, alias: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def limit(self, count: int) -> str:
        raise NotImplementedError


class OracleDialect(Dialect):
    name = "oracle"

    def parameter(self, position: int) -> str:
        return f":{position}"

    def year(self, expression: str) -> str:
        return f"EXTRACT(YEAR FROM {expression})"

    def age(self, alias: str) -> str:
        return f"TRUNC(MONTHS_BETWEEN(SYSDATE, {alias}.FechaNacimiento) / 12)"

    def limit(self, count: int) -> str:
        return f"FETCH FIRST {count} ROWS ONLY"


class SQLiteDialect(Dialect):
    name = "sqlite"

    def parameter(self, position: int) -> str:
        return "?"

    def year(self, expression: str) -> str:
        return f"CAST(strftime('%Y', {expression}) AS INTEGER)"

    def age(self, alias: str) -> str:
        return (
            f"CAST((julianday('now') - julianday({alias}.FechaNacimiento)) / 365.25 "
            "AS INTEGER)"
        )

    def limit(self, count: int) -> str:
        return f"LIMIT {count}"


DIALECTS = {
    "oracle": OracleDialect,
    "sqlite": SQLiteDialect,
}


def get_dialect(name: str) -> Dialect:
    try:
        return DIALECTS[name.lower()]()
    except KeyError:
        available = ", ".join(sorted(DIALECTS))
        raise ValueError(
            f"Dialecto no soportado: {name}. Disponibles: {available}"
        ) from None

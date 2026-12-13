import re

from antlr4 import CommonTokenStream, InputStream

from gen.SpanishSQLLexer import SpanishSQLLexer
from gen.SpanishSQLParser import SpanishSQLParser
from src.ast.builder import ASTBuilder
from src.errors.compilation_errors import LexicalError, SyntaxError
from src.errors.lexer_errors import LexerErrorListener
from src.errors.parser_errors import ParserErrorListener
from src.generator.base import SQLGenerator
from src.generator.dialects import get_dialect
from src.semantic.analyzer import SemanticAnalyzer
from src.ast.nodes import Attribute, Condition, Mutation


def _parse_value(raw: str):
    value = raw.strip().rstrip(".;")
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if re.fullmatch(r"-?\d+(\.\d+)?", value):
        return float(value)
    normalized = value.lower()
    if normalized in {"true", "verdadero"}:
        return True
    if normalized in {"false", "falso"}:
        return False
    if normalized in {"null", "nulo", "ninguno"}:
        return None
    return value


def _split_items(text: str) -> list[str]:
    return [item.strip() for item in re.split(r"\s*,\s*|\s+y\s+(?=[A-Za-zÁÉÍÓÚáéíóúÑñ_][A-Za-zÁÉÍÓÚáéíóúÑñ0-9_]*\s*(?:=|:))", text) if item.strip()] 


def _parse_assignment(item: str) -> tuple[Attribute, object]:
    match = re.match(r"([A-Za-zÁÉÍÓÚáéíóúÑñ_][A-Za-zÁÉÍÓÚáéíóúÑñ0-9_]*)\s*(?:=|:)\s*(.+)$", item)
    if not match:
        raise SyntaxError(f"Asignación inválida: '{item}'. Usa columna=valor.")
    return Attribute(match.group(1)), _parse_value(match.group(2))


def _parse_condition(text: str) -> Condition:
    text = text.strip()
    match = re.match(r"(.+?)\s*(igual\s+a|=|>=|<=|>|<|!=|<>|mayor\s+(?:que|o igual a)|menor\s+(?:que|o igual que))\s*(.+)$", text, re.IGNORECASE)
    if match:
        attribute = Attribute(match.group(1).strip())
        operator_text = re.sub(r"\s+", " ", match.group(2).lower().strip())
        operators = {
            "=": "=", "igual a": "=", "!=": "!=", "<>": "!=",
            ">": ">", "<": "<", ">=": ">=", "<=": "<=",
        }
        if operator_text in operators:
            operator = operators[operator_text]
        elif "mayor" in operator_text:
            operator = ">=" if "igual" in operator_text else ">"
        elif "menor" in operator_text:
            operator = "<=" if "igual" in operator_text else "<"
        else:
            operator = "="
        return Condition(attribute, operator, _parse_value(match.group(3)))

    match = re.match(r"(.+?)\s+contiene\s+['\"](.+)['\"]$", text, re.IGNORECASE)
    if match:
        return Condition(Attribute(match.group(1).strip()), "LIKE", f"%{match.group(2)}%")
    raise SyntaxError("Condición inválida. Usa una expresión como CodCurso = 1 o CodCurso igual a 1.")


def _entity_from(text: str) -> str:
    text = re.sub(r"^(?:el|la|los|las|un|una)\s+", "", text.strip(), flags=re.IGNORECASE)
    text = text.strip().rstrip(".;")
    if not text:
        raise SyntaxError("Falta la entidad o tabla de la operación CRUD.")
    return text


def _parse_mutation(text: str):
    if re.match(r"^(?:insertar|inserta|agregar|agrega|crear|crea)\b", text, re.IGNORECASE):
        match = re.match(r"^(?:insertar|inserta|agregar|agrega|crear|crea)\s+(?:en|a|al|un|una|el|la)?\s*(.+)$", text, re.IGNORECASE)
        rest = match.group(1).strip() if match else ""
        rest = re.sub(r"^los\s+|^las\s+", "", rest, flags=re.IGNORECASE)
        if re.search(r"\b(?:con|valores)\b", rest, re.IGNORECASE):
            entity, assignment_text = re.split(r"\s+(?:con|valores)\s+", rest, maxsplit=1, flags=re.IGNORECASE)
        else:
            parts = rest.split(None, 1)
            entity = parts[0]
            assignment_text = parts[1] if len(parts) > 1 else ""
        if not assignment_text:
            raise SyntaxError("Insertar requiere valores. Ejemplo: Inserta en cursos NombreCurso='Datos', Creditos=3")
        assignments = [_parse_assignment(item) for item in _split_items(assignment_text)]
        return Mutation("INSERT", _entity_from(entity), assignments=assignments)

    if re.match(r"^(?:actualizar|actualiza|modificar|modifica)\b", text, re.IGNORECASE):
        rest = re.sub(r"^(?:actualizar|actualiza|modificar|modifica)\s+", "", text, flags=re.IGNORECASE)
        if " donde " not in rest.lower():
            raise SyntaxError("Actualizar requiere una condición 'donde' para evitar modificar toda la tabla.")
        entity_and_assignments, condition_text = re.split(r"\s+donde\s+", rest, maxsplit=1, flags=re.IGNORECASE)
        match = re.match(r"(.+?)\s+(?:establece|establecer|pone|pon|con)\s+(.+)$", entity_and_assignments, re.IGNORECASE)
        if match:
            entity, assignment_text = match.group(1), match.group(2)
        else:
            parts = entity_and_assignments.split(None, 1)
            entity = parts[0]
            assignment_text = parts[1] if len(parts) > 1 else ""
        if not assignment_text:
            raise SyntaxError("Actualizar requiere al menos una asignación, por ejemplo Creditos=4.")
        assignments = [_parse_assignment(item) for item in _split_items(assignment_text)]
        conditions = [_parse_condition(part) for part in re.split(r"\s+y\s+(?=[A-Za-zÁÉÍÓÚáéíóúÑñ_])", condition_text)]
        return Mutation("UPDATE", _entity_from(entity), assignments=assignments, conditions=conditions)

    if re.match(r"^(?:eliminar|elimina|borrar|borra)\b", text, re.IGNORECASE):
        rest = re.sub(r"^(?:eliminar|elimina|borrar|borra)\s+", "", text, flags=re.IGNORECASE)
        if " donde " not in rest.lower():
            raise SyntaxError("Eliminar requiere una condición 'donde' para evitar borrar toda la tabla.")
        entity, condition_text = re.split(r"\s+donde\s+", rest, maxsplit=1, flags=re.IGNORECASE)
        conditions = [_parse_condition(part) for part in re.split(r"\s+y\s+(?=[A-Za-zÁÉÍÓÚáéíóúÑñ_])", condition_text)]
        return Mutation("DELETE", _entity_from(entity), conditions=conditions)

    return None


def _normalize_natural_query(text: str) -> str:
    normalized = text.strip()
    replacements = (
        (r"(?i)^\s*obt(?:én|en|iene)\b", "Muéstrame"),
        (r"(?i)^\s*(?:devuelve|devuélveme|recupera)\b", "Muéstrame"),
        (r"(?i)^\s*(?:busca|ver|consulta)\b", "Muéstrame"),
        (r"(?i)^\s*(?:¿)?cuáles\s+son\s+(?:los|las)?\s*", "Muéstrame los "),
        (r"(?i)^\s*ordena(?:r)?\b", "Lista"),
        (r"(?i)\bdecreciente\b", "descendente"),
        (r"(?i)\bcreciente\b", "ascendente"),
        (r"(?i)\bdistintos?\b", "diferentes"),
        (r"(?i)\b(?:número|numero|total)\s+de\b", "cantidad de"),
        (r"(?i)\bmayores\b", "mayor"),
        (r"(?i)\bmenores\b", "menor"),
        (r"(?i)\b(asociados?|pertenecientes?)\s+al\b", r"\1 a el"),
    )
    for pattern, replacement in replacements:
        normalized = re.sub(pattern, replacement, normalized)

    normalized = normalized.replace("¿", "").replace("?", "")

    # Expresiones equivalentes para promedios por estudiante.
    normalized = re.sub(r"(?i)\bnota promedio\b", "promedio de NotaSeccion", normalized)
    normalized = re.sub(r"(?i)\bpromedio de las notas\b", "promedio de NotaSeccion", normalized)
    normalized = re.sub(r"(?i)\bpromedio de calificaciones\b", "promedio de NotaSeccion", normalized)
    normalized = re.sub(r"(?i)\b(?:de )?cada\s+", "", normalized)

    if (
        re.search(r"(?i)\b(?:estudiante|estudiantes)\b", normalized)
        and re.search(r"(?i)\bnombre\b", normalized)
        and re.search(r"(?i)\bpromedio\b", normalized)
        and not re.search(r"(?i)\bpor\b", normalized)
    ):
        projection = "nombre y apellido y" if re.search(r"(?i)\bapellido\b", normalized) else "nombre y"
        normalized = f"Muéstrame {projection} promedio de NotaSeccion de los estudiantes por código"

    if not re.match(r"(?i)^\s*(?:insertar|inserta|agregar|agrega|crear|crea|añadir|añade|registrar|registra|guardar|guarda|actualizar|actualiza|modificar|modifica|cambiar|cambia|poner|pone|eliminar|elimina|borrar|borra|quitar|quita|retirar|retira|suprimir|suprime)\b", normalized):
        normalized = re.sub(r"\s*,\s*", " y ", normalized)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return normalized


def parse_spanish(text: str):
    text = _normalize_natural_query(text)
    lexer = SpanishSQLLexer(InputStream(text))
    lexer_errors = LexerErrorListener()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lexer_errors)

    parser = SpanishSQLParser(CommonTokenStream(lexer))
    parser_errors = ParserErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(parser_errors)

    tree = parser.consulta()

    if lexer_errors.errors:
        raise LexicalError("; ".join(lexer_errors.errors))
    if parser_errors.errors:
        raise SyntaxError("; ".join(parser_errors.errors))

    query = ASTBuilder().visit(tree)
    if hasattr(query, "distinct") and re.search(r"(?i)\b(?:sin repetir|únicos|unicos|no duplicados)\b", text):
        query.distinct = True
    return query


def compile_spanish_to_sql(text: str, dialect: str = "sqlite"):
    query = parse_spanish(text)
    selected_dialect = get_dialect(dialect)
    resolved = SemanticAnalyzer(selected_dialect).analyze(query)
    sql = SQLGenerator(selected_dialect).generate(resolved)
    return sql, resolved.params

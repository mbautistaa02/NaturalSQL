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

def parse_spanish(text: str):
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

    return ASTBuilder().visit(tree)


def compile_spanish_to_sql(text: str, dialect: str = "sqlite"):
    query = parse_spanish(text)
    selected_dialect = get_dialect(dialect)
    resolved = SemanticAnalyzer(selected_dialect).analyze(query)
    sql = SQLGenerator(selected_dialect).generate(resolved)
    return sql, resolved.params

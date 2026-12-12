from antlr4 import InputStream

from gen.SpanishSQLLexer import SpanishSQLLexer

text = "Muéstrame todos los empleados donde el salario sea mayor que 50000"

lexer = SpanishSQLLexer(InputStream(text))

for token in lexer.getAllTokens():
    nombre = SpanishSQLLexer.symbolicNames[token.type]
    print(f"{nombre:20} {token.text!r:30} linea={token.line} col={token.column}")

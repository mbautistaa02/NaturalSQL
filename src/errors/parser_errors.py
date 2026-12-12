from antlr4.error.ErrorListener import ErrorListener


class ParserErrorListener(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"Error de sintaxis en línea {line}, columna {column}: {msg}")

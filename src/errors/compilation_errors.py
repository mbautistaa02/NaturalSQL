class CompilationError(Exception):
    """Error controlado durante el proceso de traducción."""


class LexicalError(CompilationError):
    pass


class SyntaxError(CompilationError):
    pass


class SemanticError(CompilationError):
    pass


from src.lexer.tokens import TokenType
from src.ast.nodes import SelectNode, ConditionNode


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        return self.tokens[self.position]

    def advance(self):
        self.position += 1

    def expect(self, token_type):

        token = self.current_token()

        if token.type != token_type:
            raise SyntaxError(
                f"Se esperaba {token_type.name}, "
                f"pero se encontró {token.type.name}"
            )

        self.advance()
        return token

    def parse(self):

        self.expect(TokenType.SELECT)

        table = self.expect(TokenType.IDENTIFIER)

        condition = None

        if self.current_token().type == TokenType.WHERE:
            self.advance()
            condition = self.parse_condition()

        self.expect(TokenType.EOF)

        return SelectNode(table.value, condition)

    def parse_condition(self):

        column = self.expect(TokenType.IDENTIFIER)

        operator = self.parse_operator()

        value = self.current_token()

        if value.type not in (
                TokenType.NUMBER,
                TokenType.STRING
        ):
            raise SyntaxError("Se esperaba un valor")

        self.advance()

        return ConditionNode(
            column.value,
            operator,
            value.value
        )

    def parse_operator(self):

        token = self.current_token()

        if token.type == TokenType.GREATER_THAN:
            self.advance()
            self.expect(TokenType.IDENTIFIER)  # "que"
            return ">"

        if token.type == TokenType.LESS_THAN:
            self.advance()
            self.expect(TokenType.IDENTIFIER)  # "que"
            return "<"

        if token.type == TokenType.EQUAL:
            self.advance()
            self.expect(TokenType.IDENTIFIER)  # "a"
            return "="

        raise SyntaxError("Operador no reconocido")


from src.lexer.tokens import Token, TokenType


class Lexer:

    KEYWORDS = {
        "mostrar": TokenType.SELECT,
        "listar": TokenType.SELECT,
        "de": TokenType.FROM,
        "donde": TokenType.WHERE,
        "y": TokenType.AND,
        "o": TokenType.OR,
        "no": TokenType.NOT,
        "mayor": TokenType.GREATER_THAN,
        "menor": TokenType.LESS_THAN,
        "igual": TokenType.EQUAL,
    }

    def __init__(self, text):
        self.text = text
        self.position = 0
        self.tokens = []

    def tokenize(self):

        while self.position < len(self.text):

            char = self.text[self.position]

            if char.isspace():
                self.position += 1
                continue

            if char.isdigit():
                self.read_number()
                continue

            if char in "\"'":
                self.read_string()
                continue

            if char.isalpha() or char == "_":
                self.read_identifier()
                continue

            if char == ">":
                self.add_token(TokenType.GREATER_THAN, char)
                self.position += 1
                continue

            if char == "<":
                self.add_token(TokenType.LESS_THAN, char)
                self.position += 1
                continue

            if char == "=":
                self.add_token(TokenType.EQUAL, char)
                self.position += 1
                continue

            raise ValueError(
                f"Carácter desconocido '{char}' "
                f"en posición {self.position}"
            )

        self.tokens.append(
            Token(TokenType.EOF, None, self.position)
        )

        return self.tokens

    def add_token(self, token_type, value):
        self.tokens.append(
            Token(token_type, value, self.position)
        )

    def read_number(self):
        start = self.position

        while (
                self.position < len(self.text)
                and (
                        self.text[self.position].isdigit()
                        or self.text[self.position] == "."
                )
        ):
            self.position += 1

        value = self.text[start:self.position]

        if value.count(".") > 1:
            raise ValueError(f"Número inválido: {value}")

        self.tokens.append(
            Token(TokenType.NUMBER, value, start)
        )

    def read_string(self):
        quote = self.text[self.position]
        start = self.position

        self.position += 1

        while (
                self.position < len(self.text)
                and self.text[self.position] != quote
        ):
            self.position += 1

        if self.position >= len(self.text):
            raise ValueError("Cadena sin cerrar")

        value = self.text[start + 1:self.position]

        self.position += 1

        self.tokens.append(
            Token(TokenType.STRING, value, start)
        )

    def read_identifier(self):
        start = self.position

        while (
                self.position < len(self.text)
                and (
                        self.text[self.position].isalnum()
                        or self.text[self.position] == "_"
                )
        ):
            self.position += 1

        value = self.text[start:self.position]

        token_type = self.KEYWORDS.get(
            value.lower(),
            TokenType.IDENTIFIER
        )

        self.tokens.append(
            Token(token_type, value, start)
        )

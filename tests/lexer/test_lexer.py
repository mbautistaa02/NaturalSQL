import unittest

from antlr4 import InputStream

from gen.SpanishSQLLexer import SpanishSQLLexer


class LexerTest(unittest.TestCase):
    def tokens(self, text):
        lexer = SpanishSQLLexer(InputStream(text))
        return [
            (SpanishSQLLexer.symbolicNames[token.type], token.text)
            for token in lexer.getAllTokens()
        ]

    def test_accents_and_case(self):
        tokens = self.tokens("MuéstraMe los cursos")
        names = [name for name, _ in tokens]
        self.assertEqual(names, ["MUESTRAME", "LOS", "ID"])

    def test_accented_keywords(self):
        tokens = self.tokens("más de 3 créditos")
        self.assertEqual(tokens[0], ("MAS", "más"))
        self.assertEqual(tokens[1], ("DE", "de"))
        self.assertEqual(tokens[2], ("NUMERO", "3"))
        self.assertEqual(tokens[3][0], "ID")

    def test_multiple_spaces_are_ignored(self):
        tokens = self.tokens("Dame   los    cursos")
        self.assertEqual([name for name, _ in tokens], ["DAME", "LOS", "ID"])


if __name__ == "__main__":
    unittest.main()

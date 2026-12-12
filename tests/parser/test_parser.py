import unittest

from src.errors.compilation_errors import SyntaxError
from src.pipeline import parse_spanish


class ParserTest(unittest.TestCase):
    def test_entity_only(self):
        query = parse_spanish("Muéstrame los cursos")
        self.assertEqual(query.entity, "cursos")
        self.assertEqual(query.projection, [])

    def test_condition_after_entity(self):
        query = parse_spanish("Muéstrame cursos que tienen más de 3 créditos")
        self.assertEqual(query.entity, "cursos")
        self.assertEqual(len(query.conditions), 1)
        self.assertEqual(query.conditions[0].operator, ">")
        self.assertEqual(query.conditions[0].value, 3)

    def test_projection_and_entity(self):
        query = parse_spanish("Muéstrame el nombre y apellido de los estudiantes")
        self.assertEqual(query.entity, "estudiantes")
        self.assertEqual([item.name for item in query.projection], ["nombre", "apellido"])

    def test_count(self):
        query = parse_spanish("Cuántos estudiantes hay")
        self.assertTrue(query.count)

    def test_order_and_direction(self):
        query = parse_spanish("Lista los estudiantes ordenados por apellido descendente")
        self.assertEqual(query.order.attribute.name, "apellido")
        self.assertEqual(query.order.direction, "DESC")

    def test_limit(self):
        query = parse_spanish("Dame los primeros 5 cursos")
        self.assertEqual(query.limit, 5)

    def test_relation_clause(self):
        query = parse_spanish(
            "Muéstrame los cursos impartidos por profesores del departamento de Computer Engineering"
        )
        self.assertEqual(len(query.relations), 1)
        relation = query.relations[0]
        self.assertEqual(relation.kind, "TAUGHT_BY")
        self.assertEqual(relation.entity, "profesores")
        self.assertEqual(relation.qualifier_entity, "departamento")
        self.assertEqual(relation.qualifier_value, "Computer Engineering")

    def test_negated_condition(self):
        query = parse_spanish("Muéstrame los cursos que no tienen más de 3 créditos")
        self.assertTrue(query.conditions[0].negated)

    def test_between_condition(self):
        query = parse_spanish("Muéstrame los cursos con créditos entre 3 y 5")
        condition = query.conditions[0]
        self.assertEqual(condition.operator, "BETWEEN")
        self.assertEqual((condition.value, condition.value2), (3, 5))

    def test_range_variants(self):
        query = parse_spanish("Muéstrame los cursos con créditos de 3 a 5")
        self.assertEqual(query.conditions[0].operator, "BETWEEN")
        self.assertEqual((query.conditions[0].value, query.conditions[0].value2), (3, 5))

        query = parse_spanish(
            "Muéstrame los estudiantes con nacimiento desde 2000 hasta 2010"
        )
        self.assertEqual(query.conditions[0].operator, "BETWEEN")
        self.assertEqual((query.conditions[0].value, query.conditions[0].value2), (2000, 2010))

    def test_implicit_equality(self):
        query = parse_spanish("Muéstrame los cursos con 3 créditos")
        self.assertEqual(query.conditions[0].operator, "=")
        self.assertEqual(query.conditions[0].value, 3)

    def test_compound_comparison(self):
        query = parse_spanish(
            "Muéstrame los cursos con créditos mayor o igual a 3"
        )
        self.assertEqual(query.conditions[0].operator, ">=")

    def test_group_by(self):
        query = parse_spanish("Cuántos estudiantes por departamento")
        self.assertEqual(query.group_by.name, "departamento")

    def test_explicit_join(self):
        query = parse_spanish("Muéstrame los cursos y sus profesores")
        self.assertEqual(len(query.joins), 1)
        self.assertEqual(query.joins[0].kind, "JOIN")
        self.assertEqual(query.joins[0].entity, "profesores")

    def test_invalid_sentence_raises_syntax_error(self):
        with self.assertRaises(SyntaxError):
            parse_spanish("Muéstrame")


if __name__ == "__main__":
    unittest.main()

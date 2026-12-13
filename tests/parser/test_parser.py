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

    def test_associated_department_relation(self):
        query = parse_spanish(
            "Lista los estudiantes asociados al departamento de Computer Engineering ordenados por Apellido descendente limite 5"
        )
        self.assertEqual(len(query.relations), 1)
        relation = query.relations[0]
        self.assertEqual(relation.kind, "BELONGS_TO")
        self.assertEqual(relation.entity, "departamento")
        self.assertEqual(relation.qualifier_value, "Computer Engineering")
        self.assertEqual(query.order.direction, "DESC")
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

    def test_general_synonyms_and_questions(self):
        query = parse_spanish("Obtén los cursos")
        self.assertEqual(query.entity, "cursos")

        query = parse_spanish("¿Cuáles son los cursos?")
        self.assertEqual(query.entity, "cursos")

    def test_or_conditions_keep_connector(self):
        query = parse_spanish("Muéstrame cursos con créditos mayores a 5 o menores a 2")
        self.assertEqual(len(query.conditions), 2)
        self.assertEqual(query.conditions[1].logical_operator, "OR")

    def test_comma_projection_is_normalized(self):
        query = parse_spanish("Muéstrame nombre, apellido y edad de los estudiantes")
        self.assertEqual([item.name for item in query.projection], ["nombre", "apellido", "edad"])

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

    def test_crud_mutations(self):
        query = parse_spanish("Inserta en cursos NombreCurso='Datos', Creditos=3")
        self.assertEqual(query.operation, "INSERT")
        self.assertEqual(query.entity, "cursos")

        query = parse_spanish("Actualiza cursos establece Creditos=4 donde CodCurso=1")
        self.assertEqual(query.operation, "UPDATE")
        self.assertEqual(len(query.assignments), 1)
        self.assertEqual(len(query.conditions), 1)

        query = parse_spanish("Elimina cursos donde CodCurso=1")
        self.assertEqual(query.operation, "DELETE")

    def test_natural_crud_variants(self):
        query = parse_spanish("Agrega un curso llamado Arquitectura con 4 créditos")
        self.assertEqual(query.operation, "INSERT")
        self.assertEqual(query.entity, "curso")
        assignments = {attribute.name: value for attribute, value in query.assignments}
        self.assertEqual(assignments["nombre"], "Arquitectura")
        self.assertEqual(assignments["créditos"], 4)

        query = parse_spanish("Cambia los créditos a 4 en el curso Arquitectura")
        self.assertEqual(query.operation, "UPDATE")
        self.assertEqual(query.assignments[0][1], 4)
        self.assertEqual(query.conditions[0].attribute.name, "nombre")
        self.assertEqual(query.conditions[0].value, "Arquitectura")

        query = parse_spanish("Agrega un curso llamado Arquitectura con creaditos = 4 y codNombre igual a 1001")
        assignments = {attribute.name: value for attribute, value in query.assignments}
        self.assertEqual(assignments["creaditos"], 4)
        self.assertEqual(assignments["codNombre"], 1001)

        query = parse_spanish("Agrega un curso llamado Arquitectura con 4 créditos y 3 nivel")
        assignments = {attribute.name: value for attribute, value in query.assignments}
        self.assertEqual(assignments, {"nombre": "Arquitectura", "créditos": 4, "nivel": 3})

        query = parse_spanish("Añade un curso llamado Arquitectura con Creditos igual a 4")
        self.assertEqual(query.operation, "INSERT")

        query = parse_spanish("Registra un curso con nombre Arquitectura y creaditos = 4")
        self.assertEqual(query.operation, "INSERT")

        query = parse_spanish("Modifica el curso llamado Arquitectura estableciendo Creditos=4")
        self.assertEqual(query.operation, "UPDATE")

        query = parse_spanish("Borra el curso llamado Arquitectura")
        self.assertEqual(query.operation, "DELETE")

        query = parse_spanish("Retira el curso nombre Arquitectura")
        self.assertEqual(query.operation, "DELETE")

        for sentence in (
            "Retira el curso con nombre Arquitectura",
            "Suprime el curso cuyo nombre es Arquitectura",
            "Borra el curso cuyo nombre sea Arquitectura",
            "Elimina el curso llamado Arquitectura",
        ):
            query = parse_spanish(sentence)
            self.assertEqual(query.operation, "DELETE")
            self.assertEqual(query.conditions[0].value, "Arquitectura")

        query = parse_spanish("Borra el curso cuyo nombre sea Arquitectura")
        self.assertEqual(query.operation, "DELETE")
        self.assertEqual(query.conditions[0].attribute.name, "nombre")
        self.assertEqual(query.conditions[0].value, "Arquitectura")

    def test_invalid_sentence_raises_syntax_error(self):
        with self.assertRaises(SyntaxError):
            parse_spanish("Muéstrame")


if __name__ == "__main__":
    unittest.main()

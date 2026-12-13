import unittest

from src.errors.compilation_errors import SemanticError
from src.generator.dialects import get_dialect
from src.semantic.analyzer import SemanticAnalyzer
from src.pipeline import parse_spanish
from database import catalog


class SemanticTest(unittest.TestCase):
    def analyze(self, text, dialect="sqlite"):
        return SemanticAnalyzer(get_dialect(dialect)).analyze(parse_spanish(text))

    def test_catalog_has_all_tables(self):
        expected = {
            "PERSON", "STUDENT", "FAC_MEMBER", "INSTRUCTOR", "PROFFESOR",
            "ASSOC_PROF", "ASSIST_PROF", "RES_ASSIST", "COURSE", "SECTION",
            "TAKES", "TEACHES", "CURRICULUM", "DEPARTMENT", "COLLEGE",
            "DEPT_MAJOR", "AREAS", "STUDIES", "SUBJECTS", "MANDATORY",
            "OPTIONAL", "TECHNICAL", "N_TECHNICAL", "LABORATORY",
            "THEORETICAL", "ASSISTS",
        }
        self.assertEqual(set(catalog.TABLES), expected)

    def test_course_credit_condition(self):
        resolved = self.analyze("Muéstrame cursos que tienen más de 3 créditos")
        self.assertEqual(resolved.from_table, "COURSE")
        self.assertEqual(resolved.where, ["t1.CREDITS > ?"])
        self.assertEqual(resolved.params, [3])

    def test_student_name_join(self):
        resolved = self.analyze("Muéstrame el nombre y apellido de los estudiantes")
        self.assertEqual(resolved.from_table, "STUDENT")
        self.assertEqual(resolved.select, [
            "t2.FNAME AS NOMBRE",
            "t2.LNAME AS APELLIDO",
        ])
        self.assertEqual(resolved.joins[0].table, "PERSON")

    def test_average_condition_uses_subquery(self):
        resolved = self.analyze("Muéstrame los estudiantes con promedio mayor a 70")
        self.assertEqual(resolved.from_table, "STUDENT")
        self.assertIn("AVG(sq1.SECPOINT)", resolved.where[0])
        self.assertEqual(resolved.params, [70])

    def test_average_projection_joins_takes(self):
        resolved = self.analyze("Dame el promedio de calificaciones de los estudiantes")
        self.assertEqual(resolved.select, ["AVG(t2.SECPOINT) AS PROMEDIO"])
        self.assertEqual(resolved.joins[0].table, "TAKES")

    def test_unknown_entity_raises_semantic_error(self):
        with self.assertRaises(SemanticError):
            self.analyze("Muéstrame los dragones")

    def test_unknown_attribute_raises_semantic_error(self):
        with self.assertRaises(SemanticError):
            self.analyze("Muéstrame los cursos con color mayor a 3")

    def test_courses_taught_by_professors(self):
        resolved = self.analyze("Muéstrame los cursos impartidos por profesores")
        self.assertEqual(resolved.from_table, "COURSE")
        self.assertIn("INSTRUCTOR", resolved.where[0])
        self.assertEqual(resolved.params, [])

    def test_courses_taught_by_department(self):
        resolved = self.analyze(
            "Muéstrame los cursos impartidos por profesores del departamento de Computer Engineering"
        )
        self.assertEqual(resolved.from_table, "COURSE")
        self.assertIn("FAC_MEMBER", resolved.where[0])
        self.assertIn("UPPER(r5.DNAME)", resolved.where[0])
        self.assertEqual(resolved.params, ["%Computer Engineering%"])

    def test_professors_from_department(self):
        resolved = self.analyze(
            "Muéstrame los profesores del departamento de Computer Engineering"
        )
        self.assertEqual(resolved.from_table, "FAC_MEMBER")
        self.assertEqual(resolved.where, [
            "t1.DCODE IN (SELECT r1.DCODE FROM DEPARTMENT r1 "
            "WHERE UPPER(r1.DNAME) LIKE UPPER(?))"
        ])
        self.assertEqual(resolved.params, ["%Computer Engineering%"])

    def test_negation(self):
        resolved = self.analyze(
            "Muéstrame los cursos que no tienen más de 3 créditos"
        )
        self.assertEqual(resolved.where, ["NOT (t1.CREDITS > ?)"])
        self.assertEqual(resolved.params, [3])

    def test_between(self):
        resolved = self.analyze("Muéstrame los cursos con créditos entre 3 y 5")
        self.assertEqual(resolved.where, ["t1.CREDITS BETWEEN ? AND ?"])
        self.assertEqual(resolved.params, [3, 5])

    def test_date_comparison_extracts_year(self):
        resolved = self.analyze(
            "Muéstrame los estudiantes con nacimiento después de 2000"
        )
        self.assertEqual(
            resolved.where,
            ["CAST(strftime('%Y', t1.FechaNacimiento) AS INTEGER) > ?"],
        )
        self.assertEqual(resolved.params, [2000])

    def test_date_range_extracts_year(self):
        resolved = self.analyze(
            "Muéstrame los estudiantes con nacimiento desde 2000 hasta 2010"
        )
        self.assertEqual(
            resolved.where,
            ["CAST(strftime('%Y', t1.FechaNacimiento) AS INTEGER) BETWEEN ? AND ?"],
        )
        self.assertEqual(resolved.params, [2000, 2010])

    def test_sqlite_age_expression(self):
        resolved = self.analyze("Muéstrame la edad de los estudiantes")
        self.assertIn("julianday('now')", resolved.select[0])
        self.assertIn("AS EDAD", resolved.select[0])

    def test_oracle_date_and_bindings(self):
        resolved = self.analyze(
            "Muéstrame los estudiantes con nacimiento después de 2000",
            dialect="oracle",
        )
        self.assertEqual(resolved.where, ["EXTRACT(YEAR FROM t1.FechaNacimiento) > :1"])
        self.assertEqual(resolved.params, [2000])

    def test_oracle_age_expression(self):
        resolved = self.analyze(
            "Muéstrame la edad de los estudiantes", dialect="oracle"
        )
        self.assertIn("MONTHS_BETWEEN(SYSDATE", resolved.select[0])
        self.assertIn("FechaNacimiento", resolved.select[0])
        self.assertIn("AS EDAD", resolved.select[0])

    def test_contains_and_ends_with(self):
        resolved = self.analyze("Muéstrame los cursos cuyo nombre contiene 'Datos'")
        self.assertEqual(resolved.where, ["t1.CONAME LIKE ?"])
        self.assertEqual(resolved.params, ["%Datos%"])

        resolved = self.analyze(
            "Muéstrame los cursos con nombre que termina con 'II'"
        )
        self.assertEqual(resolved.params, ["%II"])

    def test_group_by_count(self):
        resolved = self.analyze("Cuántos estudiantes por departamento")
        self.assertEqual(resolved.select, [
            "t2.DNAME AS DEPARTAMENTO",
            "COUNT(*) AS TOTAL",
        ])
        self.assertEqual(resolved.group_by, ["t2.DNAME"])

    def test_group_by_average(self):
        resolved = self.analyze(
            "Dame el promedio de calificaciones de los estudiantes por departamento"
        )
        self.assertEqual(resolved.select, [
            "t2.DNAME AS DEPARTAMENTO",
            "AVG(t3.SECPOINT) AS PROMEDIO",
        ])
        self.assertEqual(resolved.group_by, ["t2.DNAME"])

    def test_explicit_join_courses_professors(self):
        resolved = self.analyze("Muéstrame los cursos y sus profesores")
        self.assertEqual(resolved.from_table, "COURSE")
        self.assertTrue(resolved.select[-1].endswith("AS PROFESORES"))
        joined_tables = [join.table for join in resolved.joins]
        self.assertIn("TEACHES", joined_tables)
        self.assertIn("INSTRUCTOR", joined_tables)
        self.assertIn("PERSON", joined_tables)

    def test_explicit_join_professors_departments(self):
        resolved = self.analyze("Muéstrame los profesores y sus departamentos")
        self.assertEqual(resolved.from_table, "FAC_MEMBER")
        self.assertEqual(resolved.select[-1], "t2.DNAME AS DEPARTAMENTOS")


if __name__ == "__main__":
    unittest.main()

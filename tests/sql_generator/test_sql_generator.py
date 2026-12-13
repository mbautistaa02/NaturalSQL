import unittest

from src.pipeline import compile_spanish_to_sql


class SqliteGeneratorTest(unittest.TestCase):
    def test_simple_select(self):
        sql, params = compile_spanish_to_sql("Muéstrame los cursos")
        self.assertEqual(sql, "SELECT\n  t1.*\nFROM COURSE t1")
        self.assertEqual(params, [])

    def test_count_query(self):
        sql, params = compile_spanish_to_sql("Cuántos estudiantes hay")
        self.assertEqual(sql, "SELECT\n  COUNT(*) AS TOTAL\nFROM STUDENT t1")
        self.assertEqual(params, [])

    def test_associated_department_query(self):
        sql, params = compile_spanish_to_sql(
            "Lista los estudiantes asociados al departamento de Computer Engineering ordenados por Apellido descendente limite 5"
        )
        self.assertIn("JOIN PERSONA", sql)
        self.assertIn("DEPARTAMENTO", sql)
        self.assertIn("Computer Engineering", repr(params))
        self.assertIn("ORDER BY t2.Apellido DESC", sql)
        self.assertIn("LIMIT 5", sql)

    def test_multiple_columns(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame nombre y apellido de los estudiantes"
        )
        self.assertIn("t2.PrimerNombre AS NOMBRE", sql)
        self.assertIn("t2.Apellido AS APELLIDO", sql)
        self.assertEqual(params, [])

        sql, _ = compile_spanish_to_sql(
            "Muéstrame nombre, apellido y edad de los estudiantes"
        )
        self.assertIn("t2.PrimerNombre AS NOMBRE", sql)
        self.assertIn("t2.Apellido AS APELLIDO", sql)
        self.assertIn("AS EDAD", sql)

        sql, _ = compile_spanish_to_sql("Dame código y nombre de los cursos")
        self.assertIn("t1.CodCurso AS CÓDIGO", sql)
        self.assertIn("t1.NombreCurso AS NOMBRE", sql)

    def test_average_grades_query(self):
        sql, params = compile_spanish_to_sql(
            "Dame el promedio de calificaciones de los estudiantes"
        )
        self.assertIn("AVG(t2.NotaSeccion) AS PROMEDIO", sql)
        self.assertIn("JOIN CURSA t2", sql)
        self.assertEqual(params, [])

    def test_average_grade_per_student(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame nombre y nota promedio de cada estudiante"
        )
        self.assertIn("t2.PrimerNombre AS NOMBRE", sql)
        self.assertIn("AVG(t3.NotaSeccion) AS PROMEDIO", sql)
        self.assertIn("GROUP BY", sql)
        self.assertEqual(params, [])

    def test_condition_uses_qmark_parameter(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame cursos que tienen más de 3 créditos"
        )
        self.assertIn("t1.CREDITS > ?", sql)
        self.assertEqual(params, [3])

    def test_order_and_limit(self):
        sql, params = compile_spanish_to_sql(
            "Lista los estudiantes ordenados por apellido"
        )
        self.assertIn("JOIN PERSON t2", sql)
        self.assertIn("ORDER BY t2.LNAME ASC", sql)
        self.assertEqual(params, [])

        sql, _ = compile_spanish_to_sql("Dame los primeros 5 cursos")
        self.assertIn("LIMIT 5", sql)
        self.assertNotIn("FETCH FIRST", sql)

    def test_group_by_and_bind_parameters(self):
        sql, params = compile_spanish_to_sql("Cuántos estudiantes por departamento")
        self.assertIn("GROUP BY t2.DNAME", sql)
        self.assertIn("COUNT(*) AS TOTAL", sql)
        self.assertEqual(params, [])

        sql, params = compile_spanish_to_sql(
            "Muéstrame los cursos con créditos entre 3 y 5"
        )
        self.assertIn("t1.CREDITS BETWEEN ? AND ?", sql)
        self.assertEqual(params, [3, 5])

    def test_negation_and_text_search(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame los cursos cuyo nombre contiene 'Datos'"
        )
        self.assertIn("t1.CONAME LIKE ?", sql)
        self.assertEqual(params, ["%Datos%"])

        sql, params = compile_spanish_to_sql(
            "Muéstrame los cursos que no tienen más de 3 créditos"
        )
        self.assertIn("NOT (t1.CREDITS > ?)", sql)
        self.assertEqual(params, [3])

    def test_or_condition_and_distinct(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame cursos con créditos mayores a 5 o menores a 2"
        )
        self.assertIn("t1.Creditos > ?", sql)
        self.assertIn("OR t1.Creditos < ?", sql)
        self.assertEqual(params, [5, 2])

        sql, _ = compile_spanish_to_sql("Lista los cursos sin repetir")
        self.assertIn("SELECT DISTINCT", sql)

    def test_crud_mutations(self):
        sql, params = compile_spanish_to_sql(
            "Inserta en cursos NombreCurso='Datos', Creditos=3"
        )
        self.assertIn("INSERT INTO CURSO", sql)
        self.assertEqual(params, ["Datos", 3])

        sql, params = compile_spanish_to_sql(
            "Actualiza cursos establece Creditos=4 donde CodCurso igual a 1"
        )
        self.assertIn("UPDATE CURSO", sql)
        self.assertIn("SET Creditos = ?", sql)
        self.assertEqual(params, [4, 1])

        sql, params = compile_spanish_to_sql(
            "Elimina cursos donde CodCurso = 1"
        )
        self.assertIn("DELETE FROM CURSO", sql)
        self.assertEqual(params, [1])

    def test_natural_insert_assignment_variants(self):
        sql, params = compile_spanish_to_sql(
            "Agrega un curso llamado Arquitectura con creaditos = 4 y codNombre igual a 1001"
        )
        self.assertIn("INSERT INTO CURSO (NombreCurso, Creditos, CodCurso)", sql)
        self.assertEqual(params, ["Arquitectura", 4, 1001])

    def test_mutation_condition_has_no_select_alias(self):
        sql, params = compile_spanish_to_sql(
            "Elimina cursos donde NombreCurso='sin eliminar'"
        )
        self.assertIn("WHERE\n  NombreCurso = ?", sql)
        self.assertNotIn("t1.", sql)
        self.assertEqual(params, ["sin eliminar"])

    def test_date_functions(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame los estudiantes con nacimiento después de 2000"
        )
        self.assertIn("CAST(strftime('%Y', t1.FechaNacimiento) AS INTEGER) > ?", sql)
        self.assertEqual(params, [2000])

        sql, params = compile_spanish_to_sql(
            "Muéstrame la edad de los estudiantes"
        )
        self.assertIn("julianday('now')", sql)
        self.assertIn("FechaNacimiento", sql)
        self.assertIn("AS EDAD", sql)


class OracleGeneratorTest(unittest.TestCase):
    def test_oracle_uses_bind_and_fetch_first(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame cursos que tienen más de 3 créditos", dialect="oracle"
        )
        self.assertIn("t1.CREDITS > :1", sql)
        self.assertEqual(params, [3])

        sql, _ = compile_spanish_to_sql(
            "Dame los primeros 10 cursos", dialect="oracle"
        )
        self.assertIn("FETCH FIRST 10 ROWS ONLY", sql)
        self.assertNotIn("LIMIT", sql)

    def test_oracle_date_and_age_functions(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame los estudiantes con nacimiento después de 2000",
            dialect="oracle",
        )
        self.assertIn("EXTRACT(YEAR FROM t1.FechaNacimiento) > :1", sql)
        self.assertEqual(params, [2000])

        sql, _ = compile_spanish_to_sql(
            "Muéstrame la edad de los estudiantes", dialect="oracle"
        )
        self.assertIn("MONTHS_BETWEEN(SYSDATE", sql)
        self.assertIn("FechaNacimiento", sql)


class DialectValidationTest(unittest.TestCase):
    def test_unknown_dialect_raises_value_error(self):
        with self.assertRaises(ValueError):
            compile_spanish_to_sql("Muéstrame los cursos", dialect="mysql")


if __name__ == "__main__":
    unittest.main()

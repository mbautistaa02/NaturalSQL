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

    def test_date_functions(self):
        sql, params = compile_spanish_to_sql(
            "Muéstrame los estudiantes con nacimiento después de 2000"
        )
        self.assertIn("CAST(strftime('%Y', t1.DOB) AS INTEGER) > ?", sql)
        self.assertEqual(params, [2000])

        sql, params = compile_spanish_to_sql(
            "Muéstrame la edad de los estudiantes"
        )
        self.assertIn("julianday('now')", sql)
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
        self.assertIn("EXTRACT(YEAR FROM t1.DOB) > :1", sql)
        self.assertEqual(params, [2000])

        sql, _ = compile_spanish_to_sql(
            "Muéstrame la edad de los estudiantes", dialect="oracle"
        )
        self.assertIn("MONTHS_BETWEEN(SYSDATE", sql)


class DialectValidationTest(unittest.TestCase):
    def test_unknown_dialect_raises_value_error(self):
        with self.assertRaises(ValueError):
            compile_spanish_to_sql("Muéstrame los cursos", dialect="mysql")


if __name__ == "__main__":
    unittest.main()

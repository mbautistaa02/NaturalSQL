import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.pipeline import compile_spanish_to_sql


EXAMPLES = [
    "Muéstrame los cursos",
    "Obtén los cursos",
    "Devuelve todas las materias",
    "Busca asignaturas con más de 3 créditos",
    "Lista los cursos ordenados por créditos descendente",
    "Ordena los cursos por nombre ascendente",
    "Muéstrame nombre, apellido y edad de los estudiantes",
    "Muéstrame el nombre y apellido de los estudiantes",
    "Cuántos estudiantes hay",
    "Cuenta el número de cursos",
    "Dame el promedio de calificaciones de los estudiantes",
    "Suma de créditos de los cursos",
    "Muéstrame el máximo de créditos de los cursos",
    "Muéstrame el mínimo de créditos de los cursos",
    "Muéstrame los estudiantes con promedio mayor a 70",
    "Muéstrame cursos que tienen más de 3 créditos",
    "Muéstrame cursos con créditos entre 3 y 5",
    "Muéstrame cursos con créditos de 3 a 5",
    "Muéstrame estudiantes nacidos desde 2000 hasta 2010",
    "Muéstrame los cursos cuyo nombre contiene 'Datos'",
    "Muéstrame los cursos cuyo nombre empieza con 'A'",
    "Muéstrame los cursos cuyo nombre termina con 'ión'",
    "Muéstrame los cursos que no tienen más de 3 créditos",
    "Muéstrame cursos con créditos mayores a 5 o menores a 2",
    "Muéstrame los cursos y sus profesores",
    "Muéstrame los cursos impartidos por profesores",
    "Muéstrame los profesores del departamento de Computer Engineering",
    "Cuántos estudiantes por departamento",
    "Dame el promedio de calificaciones de los estudiantes por departamento",
    "Dame los primeros 5 cursos",
    "Dame los 5 primeros cursos",
    "Lista los cursos sin repetir",
    "Lista los cursos distintos",
    "¿Cuáles son los cursos?",
    "¿Cuántos departamentos existen?",
    "Inserta en cursos NombreCurso='Datos', Creditos=3",
    "Añade un curso llamado Arquitectura con 4 créditos",
    "Actualiza cursos establece Creditos=4 donde CodCurso igual a 1",
    "Cambia los créditos a 4 en el curso Arquitectura",
    "Elimina cursos donde CodCurso igual a 1",
    "Borra el curso llamado Arquitectura",
]


if __name__ == "__main__":
    successes = 0
    failures = 0
    for phrase in EXAMPLES:
        try:
            sql, params = compile_spanish_to_sql(phrase)
            successes += 1
            print(f"OK  | {phrase}\n     {sql.replace(chr(10), ' ')} | params={params}")
        except Exception as error:
            failures += 1
            print(f"FAIL| {phrase}\n     {type(error).__name__}: {error}")
    print(f"\nResultado: {successes} exitosas, {failures} con error")

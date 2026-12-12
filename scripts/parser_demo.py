from src.pipeline import parse_spanish

frases = [
    "Muéstrame los cursos",
    "Muéstrame cursos que tienen más de 3 créditos",
    "Muéstrame los estudiantes con promedio mayor a 70",
    "Dame el promedio de calificaciones de los estudiantes",
    "Muéstrame el nombre y apellido de los estudiantes",
    "Lista los estudiantes ordenados por apellido",
    "Cuántos estudiantes hay",
    "Dame los primeros 5 cursos",
    "Muéstrame los cursos impartidos por profesores del departamento de Computer Engineering",
    "Muéstrame los cursos con créditos entre 3 y 5",
    "Cuántos estudiantes por departamento",
    "Muéstrame los cursos y sus profesores",
]

for frase in frases:
    query = parse_spanish(frase)
    print(f"\n{frase}")
    print(query)

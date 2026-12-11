
import os

from src.lexer.lexer import Lexer
from src.parser.parser import Parser
from src.semantic.analyzer import SemanticAnalyzer
from src.generator.sql_generator import SQLGenerator
from src.executor.sql_executor import SQLExecutor


query = "Mostrar estudiantes donde edad mayor que 20"

database_path = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "database",
        "academic.db"
    )
)

analyzer = None
executor = None

try:

    # 1. ANÁLISIS LÉXICO
    print("\n--- ANÁLISIS LÉXICO ---")

    lexer = Lexer(query)
    tokens = lexer.tokenize()

    for token in tokens:
        print(token)


    # 2. ANÁLISIS SINTÁCTICO
    print("\n--- ANÁLISIS SINTÁCTICO ---")

    parser = Parser(tokens)
    ast = parser.parse()

    print("Estructura sintáctica válida")


    # 3. ANÁLISIS SEMÁNTICO
    print("\n--- ANÁLISIS SEMÁNTICO ---")

    analyzer = SemanticAnalyzer(database_path)
    analyzer.analyze(ast)

    print("Consulta semánticamente válida")


    # 4. GENERACIÓN SQL
    print("\n--- GENERACIÓN SQL ---")

    generator = SQLGenerator()
    sql = generator.generate(ast)

    print(sql)


    # 5. EJECUCIÓN SQL
    print("\n--- RESULTADOS ---")

    executor = SQLExecutor(database_path)

    results = executor.execute(sql)

    if not results["rows"]:
        print("No se encontraron resultados.")

    else:

        print(" | ".join(results["columns"]))
        print("-" * 60)

        for row in results["rows"]:
            print(" | ".join(str(value) for value in row.values()))

        print("\nTotal de registros:", len(results["rows"]))


except (ValueError, TypeError, SyntaxError, Exception) as error:

    print("\nERROR:", error)

finally:

    if analyzer is not None:
        analyzer.connection.close()

    if executor is not None:
        executor.close()

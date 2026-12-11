
import sqlite3
import os

database_path = "database/academic.db"

connection = sqlite3.connect(database_path)

with open("database/schema.sql", encoding="utf-8") as file:
    connection.executescript(file.read())

with open("database/seed.sql", encoding="utf-8") as file:
    connection.executescript(file.read())

connection.commit()
connection.close()

print("Base de datos creada correctamente")

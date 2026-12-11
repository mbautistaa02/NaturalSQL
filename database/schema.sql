
CREATE TABLE estudiantes (
                             id INTEGER PRIMARY KEY,
                             nombre TEXT NOT NULL,
                             edad INTEGER,
                             carrera TEXT,
                             promedio REAL
);

CREATE TABLE profesores (
                            id INTEGER PRIMARY KEY,
                            nombre TEXT NOT NULL,
                            departamento TEXT
);

CREATE TABLE materias (
                          id INTEGER PRIMARY KEY,
                          nombre TEXT NOT NULL,
                          creditos INTEGER
);

CREATE TABLE matriculas (
                            id INTEGER PRIMARY KEY,
                            estudiante_id INTEGER,
                            materia_id INTEGER,
                            nota REAL,
                            FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
                            FOREIGN KEY (materia_id) REFERENCES materias(id)
);

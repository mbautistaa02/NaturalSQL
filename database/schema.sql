CREATE TABLE IF NOT EXISTS AREAS (
    PersonaID INTEGER NOT NULL,
    NumTesis INTEGER NOT NULL,
    Area TEXT NOT NULL,
    PRIMARY KEY (PersonaID, NumTesis, Area),
    FOREIGN KEY (PersonaID, NumTesis) REFERENCES ESTUDIOS (PersonaID, NumTesis)
);

CREATE TABLE IF NOT EXISTS PROF_ASISTENTE (
                                              PersonaID INTEGER PRIMARY KEY AUTOINCREMENT,
                                              FOREIGN KEY (PersonaID) REFERENCES INSTRUCTOR (InstructorID)
);

CREATE TABLE IF NOT EXISTS ASISTE (
    SeccionID INTEGER NOT NULL,
    AsistenteID INTEGER NOT NULL,
    PRIMARY KEY (SeccionID, AsistenteID),
    FOREIGN KEY (SeccionID) REFERENCES SECCION (SeccionID),
    FOREIGN KEY (AsistenteID) REFERENCES ASISTENTE_INV (PersonaID)
);

CREATE TABLE IF NOT EXISTS PROF_ASOCIADO (
                                             PersonaID INTEGER PRIMARY KEY AUTOINCREMENT,
                                             FOREIGN KEY (PersonaID) REFERENCES INSTRUCTOR (InstructorID)
);

CREATE TABLE IF NOT EXISTS FACULTAD (
                                        NombreFacultad TEXT NOT NULL,
                                        TelFacultad TEXT,
                                        OficinaFacultad TEXT,
                                        DecanoID INTEGER,
                                        PRIMARY KEY (NombreFacultad),
                                        FOREIGN KEY (DecanoID) REFERENCES PROFESOR (PersonaID)
);

CREATE TABLE IF NOT EXISTS CURSO (
                                     CodCurso INTEGER PRIMARY KEY AUTOINCREMENT,
                                     NombreCurso TEXT,
                                     DescCurso TEXT,
                                     Creditos INTEGER,
                                     Nivel INTEGER,
                                     CodCurriculo INTEGER,
                                     TipoCurso INTEGER,
                                     FOREIGN KEY (CodCurriculo) REFERENCES CURRICULO (CodCurriculo)
);

CREATE TABLE IF NOT EXISTS CURSA (
                                     PersonaID INTEGER NOT NULL,
                                     SeccionID INTEGER NOT NULL,
                                     NotaSeccion INTEGER,
                                     PRIMARY KEY (PersonaID, SeccionID),
                                     FOREIGN KEY (PersonaID) REFERENCES ESTUDIANTE (PersonaID),
                                     FOREIGN KEY (SeccionID) REFERENCES SECCION (SeccionID)
);

CREATE TABLE IF NOT EXISTS CURRICULO (
                                         CodCurriculo INTEGER PRIMARY KEY AUTOINCREMENT,
                                         Vigencia INTEGER,
                                         TipoEducacion INTEGER,
                                         IdiomaEducacion TEXT,
                                         CodDepto INTEGER,
                                         FOREIGN KEY (CodDepto) REFERENCES DEPARTAMENTO (CodDepto)
);

CREATE TABLE IF NOT EXISTS DEPARTAMENTO (
                                            CodDepto INTEGER PRIMARY KEY AUTOINCREMENT,
                                            NombreDepto TEXT,
                                            OficinaDepto TEXT,
                                            TelDepto TEXT,
                                            AreaDepto INTEGER,
                                            NombreFacultad TEXT,
                                            DirectorID INTEGER,
                                            FechaInicioDir TEXT,
                                            FOREIGN KEY (NombreFacultad) REFERENCES FACULTAD (NombreFacultad),
                                            FOREIGN KEY (DirectorID) REFERENCES PROFESOR (PersonaID),
                                            FOREIGN KEY (AreaDepto) REFERENCES ESPECIALIDAD_DEPTO (CodEspecialidad)
);

CREATE TABLE IF NOT EXISTS ESPECIALIDAD_DEPTO (
                                                  CodEspecialidad INTEGER PRIMARY KEY AUTOINCREMENT,
                                                  NombreEspecialidad TEXT
);

CREATE TABLE IF NOT EXISTS MIEMBRO_FACULTAD (
                                                PersonaID INTEGER PRIMARY KEY AUTOINCREMENT,
                                                CodDepto INTEGER,
                                                TipoDocente INTEGER,
                                                FOREIGN KEY (PersonaID) REFERENCES PERSONA (PersonaID),
                                                FOREIGN KEY (CodDepto) REFERENCES DEPARTAMENTO (CodDepto)
);

CREATE TABLE IF NOT EXISTS INSTRUCTOR (
                                          InstructorID INTEGER PRIMARY KEY AUTOINCREMENT,
                                          FOREIGN KEY (InstructorID) REFERENCES MIEMBRO_FACULTAD (PersonaID)
);

CREATE TABLE IF NOT EXISTS TEMAS (
                                     CodCurso INTEGER NOT NULL,
                                     Tema TEXT NOT NULL,
                                     PRIMARY KEY (CodCurso, Tema),
                                     FOREIGN KEY (CodCurso) REFERENCES CURSO (CodCurso)
);

CREATE TABLE IF NOT EXISTS LABORATORIO (
                                           SeccionID INTEGER PRIMARY KEY AUTOINCREMENT,
                                           DiasLab TEXT,
                                           EdificioLab TEXT,
                                           NumSalaLab INTEGER,
                                           FOREIGN KEY (SeccionID) REFERENCES SECCION (SeccionID)
);

CREATE TABLE IF NOT EXISTS OBLIGATORIO (
                                           CodCurso INTEGER PRIMARY KEY AUTOINCREMENT,
                                           FOREIGN KEY (CodCurso) REFERENCES CURSO (CodCurso)
);

CREATE TABLE IF NOT EXISTS NO_TECNICO (
                                          CodCurso INTEGER PRIMARY KEY AUTOINCREMENT,
                                          FOREIGN KEY (CodCurso) REFERENCES OPCIONAL (CodCurso)
);

CREATE TABLE IF NOT EXISTS OPCIONAL (
                                        CodCurso INTEGER PRIMARY KEY AUTOINCREMENT,
                                        FOREIGN KEY (CodCurso) REFERENCES CURSO (CodCurso)
);

CREATE TABLE IF NOT EXISTS PERSONA (
                                       PersonaID INTEGER PRIMARY KEY AUTOINCREMENT,
                                       PrimerNombre TEXT,
                                       SegundoNombre TEXT,
                                       Apellido TEXT,
                                       Telefono TEXT,
                                       Direccion TEXT
);

CREATE TABLE IF NOT EXISTS PROFESOR (
                                        PersonaID INTEGER PRIMARY KEY AUTOINCREMENT,
                                        FOREIGN KEY (PersonaID) REFERENCES INSTRUCTOR (InstructorID)
);

CREATE TABLE IF NOT EXISTS ASISTENTE_INV (
                                             PersonaID INTEGER PRIMARY KEY AUTOINCREMENT,
                                             FOREIGN KEY (PersonaID) REFERENCES MIEMBRO_FACULTAD (PersonaID)
);

CREATE TABLE IF NOT EXISTS SECCION (
                                       SeccionID INTEGER PRIMARY KEY AUTOINCREMENT,
                                       Semestre INTEGER,
                                       AnioSeccion INTEGER,
                                       CodCurso INTEGER,
                                       FOREIGN KEY (CodCurso) REFERENCES CURSO (CodCurso)
);

CREATE TABLE IF NOT EXISTS ESTUDIANTE (
                                          PersonaID INTEGER PRIMARY KEY AUTOINCREMENT,
                                          FechaNacimiento TEXT,
                                          CodDepto INTEGER,
                                          FOREIGN KEY (CodDepto) REFERENCES DEPARTAMENTO (CodDepto),
                                          FOREIGN KEY (PersonaID) REFERENCES PERSONA (PersonaID)
);

CREATE TABLE IF NOT EXISTS ESTUDIOS (
                                        PersonaID INTEGER NOT NULL,
                                        NumTesis INTEGER NOT NULL,
                                        NombreTesis TEXT,
                                        TipoTesis TEXT,
                                        AnioPublicacion INTEGER,
                                        PRIMARY KEY (PersonaID, NumTesis),
                                        FOREIGN KEY (PersonaID) REFERENCES PERSONA (PersonaID)
);

CREATE TABLE IF NOT EXISTS DICTA (
                                     SeccionID INTEGER NOT NULL,
                                     InstructorID INTEGER NOT NULL,
                                     PRIMARY KEY (SeccionID, InstructorID),
                                     FOREIGN KEY (SeccionID) REFERENCES SECCION (SeccionID),
                                     FOREIGN KEY (InstructorID) REFERENCES INSTRUCTOR (InstructorID)
);

CREATE TABLE IF NOT EXISTS TECNICO (
                                       CodCurso INTEGER PRIMARY KEY AUTOINCREMENT,
                                       FOREIGN KEY (CodCurso) REFERENCES OPCIONAL (CodCurso)
);

CREATE TABLE IF NOT EXISTS TEORICO (
                                       SeccionID INTEGER PRIMARY KEY AUTOINCREMENT,
                                       DiasTeoria TEXT,
                                       EdificioTeoria TEXT,
                                       NumSalaTeoria INTEGER,
                                       FOREIGN KEY (SeccionID) REFERENCES SECCION (SeccionID)
);
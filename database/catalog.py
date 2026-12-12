import unicodedata
from dataclasses import dataclass

def normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_text = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return ascii_text.lower().replace("_", "").replace(" ", "")


@dataclass(frozen=True)
class ForeignKey:
    table: str
    column: str
    ref_table: str
    ref_column: str


@dataclass(frozen=True)
class JoinEdge:
    from_table: str
    from_column: str
    to_table: str
    to_column: str


TABLES = {
    "PERSON": {
        "pk": "PERSONID",
        "columns": {
            "PERSONID": ["id", "codigo", "codigopersona"],
            "FNAME": ["nombre", "nombres", "primernombre", "nombrepila"],
            "MNAME": ["segundonombre"],
            "LNAME": ["apellido", "apellidos", "apellidopaterno"],
            "PHONE": ["telefono", "tel", "telefonopersona"],
            "ADDRESS": ["direccion", "domicilio"],
        },
    },
    "STUDENT": {
        "pk": "PERSONID",
        "columns": {
            "PERSONID": ["id", "codigo"],
            "DOB": ["fechanacimiento", "nacimiento", "dob", "fechanacimiento"],
            "DCODE": ["codigodepartamento", "departamentoid"],
        },
    },
    "FAC_MEMBER": {
        "pk": "PERSONID",
        "columns": {
            "PERSONID": ["id", "codigo"],
            "DCODE": ["codigodepartamento", "departamentoid"],
            "LECTYPE": ["tipoprofesor", "categoria", "lectype"],
        },
    },
    "INSTRUCTOR": {
        "pk": "INSTID",
        "columns": {"INSTID": ["id", "codigo", "instructorid"]},
    },
    "PROFFESOR": {
        "pk": "PERSONID",
        "columns": {"PERSONID": ["id", "codigo"]},
    },
    "ASSOC_PROF": {
        "pk": "PERSONID",
        "columns": {"PERSONID": ["id", "codigo"]},
    },
    "ASSIST_PROF": {
        "pk": "PERSONID",
        "columns": {"PERSONID": ["id", "codigo"]},
    },
    "RES_ASSIST": {
        "pk": "PERSONID",
        "columns": {"PERSONID": ["id", "codigo"]},
    },
    "COURSE": {
        "pk": "COCODE",
        "columns": {
            "COCODE": ["id", "codigo", "clave"],
            "CONAME": ["nombre", "nombrecurso", "curso", "materia", "asignatura"],
            "CODESC": ["descripcion", "desc"],
            "CREDITS": ["creditos", "creditostotales"],
            "LEVEL": ["nivel"],
            "CURRCODE": ["codigocurriculum", "curriculum"],
            "COTYPE": ["tipocurso"],
        },
    },
    "SECTION": {
        "pk": "SECTIONID",
        "columns": {
            "SECTIONID": ["id", "codigo", "seccionid"],
            "SEMESTER": ["semestre"],
            "SECYEAR": ["ano", "anio", "year", "anolectivo"],
            "COCODE": ["codigocurso", "cursoid"],
        },
    },
    "TAKES": {
        "pk": "PERSONID,SECTIONID",
        "columns": {
            "PERSONID": ["id", "estudianteid", "alumnoid"],
            "SECTIONID": ["codigoseccion", "seccionid"],
            "SECPOINT": ["nota", "calificacion", "calificaciones", "puntaje", "punto", "puntos"],
        },
    },
    "TEACHES": {
        "pk": "SECTIONID,INSTID",
        "columns": {
            "SECTIONID": ["codigoseccion", "seccionid"],
            "INSTID": ["id", "instructorid", "profesorid"],
        },
    },
    "CURRICULUM": {
        "pk": "CURRCODE",
        "columns": {
            "CURRCODE": ["id", "codigo"],
            "VALIDITY": ["vigencia", "validez"],
            "EDTYPE": ["tipoeducacion"],
            "EDLANG": ["idioma"],
            "DCODE": ["codigodepartamento"],
        },
    },
    "DEPARTMENT": {
        "pk": "DCODE",
        "columns": {
            "DCODE": ["id", "codigo", "clave"],
            "DNAME": ["nombredepartamento", "departamento", "departamentos"],
            "DOFFICE": ["oficina"],
            "DPHONE": ["telefonodepartamento"],
            "DAREA": ["codigoarea"],
            "CNAME": ["colegio", "facultad"],
            "CHAIRID": ["jefe", "director", "chair"],
            "CSTARTDATE": ["fechainicio"],
        },
    },
    "COLLEGE": {
        "pk": "CNAME",
        "columns": {
            "CNAME": ["nombrecolegio", "colegio", "facultad"],
            "CPHONE": ["telefonocolegio"],
            "COFFICE": ["oficinacolegio"],
            "DEANID": ["decano"],
        },
    },
    "DEPT_MAJOR": {
        "pk": "MAJORCODE",
        "columns": {
            "MAJORCODE": ["id", "codigo"],
            "MAJORNAME": ["nombrearea", "programa"],
        },
    },
    "AREAS": {
        "pk": "PERSONID,THESENO,AREA",
        "columns": {
            "PERSONID": ["id"],
            "THESENO": ["numerotesis"],
            "AREA": ["area", "areainvestigacion"],
        },
    },
    "STUDIES": {
        "pk": "PERSONID,THESENO",
        "columns": {
            "PERSONID": ["id"],
            "THESENO": ["numerotesis"],
            "THESENAME": ["nombretesis", "tesis", "titulo"],
            "THESISTYPE": ["tipotesis"],
            "PUBYEAR": ["anopublicacion", "publicacion"],
        },
    },
    "SUBJECTS": {
        "pk": "COCODE,SUBJECT",
        "columns": {
            "COCODE": ["codigocurso"],
            "SUBJECT": ["tema", "materia", "palabraclave"],
        },
    },
    "MANDATORY": {"pk": "COCODE", "columns": {"COCODE": ["id", "codigocurso"]}},
    "OPTIONAL": {"pk": "COCODE", "columns": {"COCODE": ["id", "codigocurso"]}},
    "TECHNICAL": {"pk": "COCODE", "columns": {"COCODE": ["id", "codigocurso"]}},
    "N_TECHNICAL": {"pk": "COCODE", "columns": {"COCODE": ["id", "codigocurso"]}},
    "LABORATORY": {
        "pk": "SECTIONID",
        "columns": {
            "SECTIONID": ["id", "codigoseccion"],
            "LWEEKDAYS": ["diaslaboratorio"],
            "LBUILDING": ["edificiolaboratorio"],
            "LROOMNO": ["salalaboratorio"],
        },
    },
    "THEORETICAL": {
        "pk": "SECTIONID",
        "columns": {
            "SECTIONID": ["id", "codigoseccion"],
            "TWEEKDAYS": ["diassemana"],
            "TBUILDING": ["edificio"],
            "TROOMNO": ["sala", "aula"],
        },
    },
    "ASSISTS": {
        "pk": "SECTIONID,ASSISTID",
        "columns": {
            "SECTIONID": ["codigoseccion"],
            "ASSISTID": ["id", "asistenteid"],
        },
    },
}

DATE_COLUMNS = {
    ("STUDENT", "DOB"),
    ("DEPARTMENT", "CSTARTDATE"),
}

FOREIGN_KEYS = [
    ForeignKey("ASSIST_PROF", "PERSONID", "INSTRUCTOR", "INSTID"),
    ForeignKey("ASSOC_PROF", "PERSONID", "INSTRUCTOR", "INSTID"),
    ForeignKey("PROFFESOR", "PERSONID", "INSTRUCTOR", "INSTID"),
    ForeignKey("RES_ASSIST", "PERSONID", "FAC_MEMBER", "PERSONID"),
    ForeignKey("INSTRUCTOR", "INSTID", "FAC_MEMBER", "PERSONID"),
    ForeignKey("ASSISTS", "SECTIONID", "SECTION", "SECTIONID"),
    ForeignKey("ASSISTS", "ASSISTID", "RES_ASSIST", "PERSONID"),
    ForeignKey("TEACHES", "SECTIONID", "SECTION", "SECTIONID"),
    ForeignKey("TEACHES", "INSTID", "INSTRUCTOR", "INSTID"),
    ForeignKey("COLLEGE", "DEANID", "PROFFESOR", "PERSONID"),
    ForeignKey("COURSE", "CURRCODE", "CURRICULUM", "CURRCODE"),
    ForeignKey("CURRICULUM", "DCODE", "DEPARTMENT", "DCODE"),
    ForeignKey("DEPARTMENT", "CNAME", "COLLEGE", "CNAME"),
    ForeignKey("DEPARTMENT", "CHAIRID", "PROFFESOR", "PERSONID"),
    ForeignKey("DEPARTMENT", "DAREA", "DEPT_MAJOR", "MAJORCODE"),
    ForeignKey("FAC_MEMBER", "PERSONID", "PERSON", "PERSONID"),
    ForeignKey("FAC_MEMBER", "DCODE", "DEPARTMENT", "DCODE"),
    ForeignKey("LABORATORY", "SECTIONID", "SECTION", "SECTIONID"),
    ForeignKey("MANDATORY", "COCODE", "COURSE", "COCODE"),
    ForeignKey("OPTIONAL", "COCODE", "COURSE", "COCODE"),
    ForeignKey("TECHNICAL", "COCODE", "OPTIONAL", "COCODE"),
    ForeignKey("N_TECHNICAL", "COCODE", "OPTIONAL", "COCODE"),
    ForeignKey("THEORETICAL", "SECTIONID", "SECTION", "SECTIONID"),
    ForeignKey("TAKES", "PERSONID", "STUDENT", "PERSONID"),
    ForeignKey("TAKES", "SECTIONID", "SECTION", "SECTIONID"),
    ForeignKey("SUBJECTS", "COCODE", "COURSE", "COCODE"),
    ForeignKey("STUDIES", "PERSONID", "PERSON", "PERSONID"),
    ForeignKey("STUDENT", "DCODE", "DEPARTMENT", "DCODE"),
    ForeignKey("STUDENT", "PERSONID", "PERSON", "PERSONID"),
    ForeignKey("SECTION", "COCODE", "COURSE", "COCODE"),
]

ENTITY_ALIASES = {
    "estudiante": "STUDENT",
    "estudiantes": "STUDENT",
    "alumno": "STUDENT",
    "alumnos": "STUDENT",
    "curso": "COURSE",
    "cursos": "COURSE",
    "materia": "COURSE",
    "materias": "COURSE",
    "asignatura": "COURSE",
    "asignaturas": "COURSE",
    "profesor": "FAC_MEMBER",
    "profesores": "FAC_MEMBER",
    "docente": "FAC_MEMBER",
    "docentes": "FAC_MEMBER",
    "academico": "FAC_MEMBER",
    "academicos": "FAC_MEMBER",
    "instructor": "INSTRUCTOR",
    "instructores": "INSTRUCTOR",
    "persona": "PERSON",
    "personas": "PERSON",
    "departamento": "DEPARTMENT",
    "departamentos": "DEPARTMENT",
    "colegio": "COLLEGE",
    "colegios": "COLLEGE",
    "facultad": "COLLEGE",
    "facultades": "COLLEGE",
    "seccion": "SECTION",
    "secciones": "SECTION",
    "grupo": "SECTION",
    "grupos": "SECTION",
    "matricula": "TAKES",
    "matriculas": "TAKES",
    "inscripcion": "TAKES",
    "inscripciones": "TAKES",
    "curriculum": "CURRICULUM",
    "curriculos": "CURRICULUM",
    "plan": "CURRICULUM",
    "planes": "CURRICULUM",
    "tesis": "STUDIES",
    "area": "AREAS",
    "areas": "AREAS",
    "laboratorio": "LABORATORY",
    "laboratorios": "LABORATORY",
    "aula": "THEORETICAL",
    "aulas": "THEORETICAL",
}

ROOT_ATTRIBUTE_OVERRIDES = {
    ("DEPARTMENT", "nombre"): "DNAME",
    ("DEPARTMENT", "telefono"): "DPHONE",
    ("DEPARTMENT", "oficina"): "DOFFICE",
    ("DEPARTMENT", "area"): "DAREA",
    ("COLLEGE", "nombre"): "CNAME",
    ("COLLEGE", "telefono"): "CPHONE",
    ("COLLEGE", "oficina"): "COFFICE",
    ("DEPT_MAJOR", "nombre"): "MAJORNAME",
    ("DEPT_MAJOR", "area"): "MAJORNAME",
    ("STUDIES", "nombre"): "THESENAME",
    ("STUDIES", "tesis"): "THESENAME",
    ("STUDIES", "tipo"): "THESISTYPE",
    ("CURRICULUM", "tipo"): "EDTYPE",
    ("COURSE", "tipo"): "COTYPE",
    ("FAC_MEMBER", "tipo"): "LECTYPE",
    ("PERSON", "nombre"): "FNAME",
    ("COURSE", "nombre"): "CONAME",
}

_ENTITY_INDEX = {normalize(key): value for key, value in ENTITY_ALIASES.items()}

_COLUMN_INDEX = {}
for _table, _meta in TABLES.items():
    _index = {}
    for _column, _aliases in _meta["columns"].items():
        for _alias in _aliases + [_column]:
            _index.setdefault(normalize(_alias), []).append(_column)
    _COLUMN_INDEX[_table] = _index


def find_entity(name: str):
    return _ENTITY_INDEX.get(normalize(name))


def find_columns(table: str, name: str):
    return list(_COLUMN_INDEX.get(table, {}).get(normalize(name), []))


def find_root_override(table: str, name: str):
    return ROOT_ATTRIBUTE_OVERRIDES.get((table, normalize(name)))


def neighbors(table: str):
    edges = []
    for fk in FOREIGN_KEYS:
        if fk.table == table:
            edges.append(JoinEdge(table, fk.column, fk.ref_table, fk.ref_column))
        elif fk.ref_table == table:
            edges.append(JoinEdge(table, fk.ref_column, fk.table, fk.column))
    return edges

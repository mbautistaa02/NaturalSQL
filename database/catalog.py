from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from typing import Any, Optional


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


TABLES: dict[str, dict[str, Any]] = {
    'AREAS': {
        "pk": 'PersonaID,NumTesis,Area',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
            'NumTesis': ['numtesis', 'numerotesi', 'numerotesis', 'tesi', 'tesis', 'numero', 'numeros', 'id', 'codigo'],
            'Area': ['area', 'areas'],
        },
    },
    'ASISTE': {
        "pk": 'SeccionID,AsistenteID',
        "columns": {
            'SeccionID': ['seccionid', 'seccionides', 'id', 'codigo', 'seccion', 'secciones'],
            'AsistenteID': ['asistenteid', 'asistenteides', 'id', 'codigo', 'asistente', 'asistentes'],
        },
    },
    'ASISTENTE_INV': {
        "pk": 'PersonaID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
        },
    },
    'CURRICULO': {
        "pk": 'CodCurriculo',
        "columns": {
            'CodCurriculo': ['codcurriculo', 'codcurriculos', 'curriculo', 'curriculos', 'cod', 'codes', 'id', 'codigo'],
            'Vigencia': ['vigencia', 'vigencias'],
            'TipoEducacion': ['tipoeducacion', 'tipoeducaciones', 'educacion', 'educaciones', 'tipo', 'tipos'],
            'IdiomaEducacion': ['idiomaeducacion', 'idiomaeducaciones', 'educacion', 'educaciones', 'idioma', 'idiomas'],
            'CodDepto': ['coddepto', 'coddeptos', 'depto', 'deptos', 'cod', 'codes', 'id', 'codigo'],
        },
    },
    'CURSA': {
        "pk": 'PersonaID,SeccionID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
            'SeccionID': ['seccionid', 'seccionides', 'id', 'codigo', 'seccion', 'secciones'],
            'NotaSeccion': ['notaseccion', 'notasecciones', 'seccion', 'secciones', 'nota', 'notas'],
        },
    },
    'CURSO': {
        "pk": 'CodCurso',
        "columns": {
            'CodCurso': ['codcurso', 'codcursos', 'curso', 'cursos', 'cod', 'codes', 'id', 'codigo'],
            'NombreCurso': ['nombrecurso', 'nombrecursos', 'curso', 'cursos', 'nombre', 'nombres'],
            'DescCurso': ['desccurso', 'descripcioncurso', 'descripcioncursos', 'curso', 'cursos', 'descripcion', 'descripciones'],
            'Creditos': ['creditos', 'credito'],
            'Nivel': ['nivel', 'niveles'],
            'CodCurriculo': ['codcurriculo', 'codcurriculos', 'curriculo', 'curriculos', 'cod', 'codes', 'id', 'codigo'],
            'TipoCurso': ['tipocurso', 'tipocursos', 'curso', 'cursos', 'tipo', 'tipos'],
        },
    },
    'DEPARTAMENTO': {
        "pk": 'CodDepto',
        "columns": {
            'CodDepto': ['coddepto', 'coddeptos', 'depto', 'deptos', 'cod', 'codes', 'id', 'codigo'],
            'NombreDepto': ['nombredepto', 'nombredeptos', 'depto', 'deptos', 'nombre', 'nombres'],
            'OficinaDepto': ['oficinadepto', 'oficinadeptos', 'depto', 'deptos', 'oficina', 'oficinas'],
            'TelDepto': ['teldepto', 'telefonodepto', 'telefonodeptos', 'depto', 'deptos', 'telefono', 'telefonos'],
            'AreaDepto': ['areadepto', 'areadeptos', 'depto', 'deptos', 'area', 'areas'],
            'NombreFacultad': ['nombrefacultad', 'nombrefacultades', 'facultad', 'facultades', 'nombre', 'nombres'],
            'DirectorID': ['directorid', 'directorides', 'id', 'codigo', 'director', 'directores'],
            'FechaInicioDir': ['fechainiciodir', 'fechainiciodires', 'dir', 'dires', 'fecha', 'fechas'],
        },
    },
    'DICTA': {
        "pk": 'SeccionID,InstructorID',
        "columns": {
            'SeccionID': ['seccionid', 'seccionides', 'id', 'codigo', 'seccion', 'secciones'],
            'InstructorID': ['instructorid', 'instructorides', 'id', 'codigo', 'instructor', 'instructores'],
        },
    },
    'ESPECIALIDAD_DEPTO': {
        "pk": 'CodEspecialidad',
        "columns": {
            'CodEspecialidad': ['codespecialidad', 'codespecialidades', 'especialidad', 'especialidades', 'cod', 'codes', 'id', 'codigo'],
            'NombreEspecialidad': ['nombreespecialidad', 'nombreespecialidades', 'especialidad', 'especialidades', 'nombre', 'nombres'],
        },
    },
    'ESTUDIANTE': {
        "pk": 'PersonaID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
            'FechaNacimiento': ['fechanacimiento', 'fechanacimientos', 'nacimiento', 'nacimientos', 'fecha', 'fechas'],
            'CodDepto': ['coddepto', 'coddeptos', 'depto', 'deptos', 'cod', 'codes', 'id', 'codigo'],
        },
    },
    'ESTUDIOS': {
        "pk": 'PersonaID,NumTesis',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
            'NumTesis': ['numtesis', 'numerotesi', 'numerotesis', 'tesi', 'tesis', 'numero', 'numeros', 'id', 'codigo'],
            'NombreTesis': ['nombretesis', 'nombretesi', 'tesi', 'tesis', 'nombre', 'nombres'],
            'TipoTesis': ['tipotesis', 'tipotesi', 'tesi', 'tesis', 'tipo', 'tipos'],
            'AnioPublicacion': ['aniopublicacion', 'aniopublicaciones', 'publicacion', 'publicaciones', 'anio', 'anios'],
        },
    },
    'FACULTAD': {
        "pk": 'NombreFacultad',
        "columns": {
            'NombreFacultad': ['nombrefacultad', 'nombrefacultades', 'facultad', 'facultades', 'nombre', 'nombres'],
            'TelFacultad': ['telfacultad', 'telefonofacultad', 'telefonofacultades', 'facultad', 'facultades', 'telefono', 'telefonos'],
            'OficinaFacultad': ['oficinafacultad', 'oficinafacultades', 'facultad', 'facultades', 'oficina', 'oficinas'],
            'DecanoID': ['decanoid', 'decanoides', 'id', 'codigo', 'decano', 'decanos'],
        },
    },
    'INSTRUCTOR': {
        "pk": 'InstructorID',
        "columns": {
            'InstructorID': ['instructorid', 'instructorides', 'id', 'codigo', 'instructor', 'instructores'],
        },
    },
    'LABORATORIO': {
        "pk": 'SeccionID',
        "columns": {
            'SeccionID': ['seccionid', 'seccionides', 'id', 'codigo', 'seccion', 'secciones'],
            'DiasLab': ['diaslab', 'dialab', 'dialabes', 'lab', 'labes', 'dia', 'dias'],
            'EdificioLab': ['edificiolab', 'edificiolabes', 'lab', 'labes', 'edificio', 'edificios'],
            'NumSalaLab': ['numsalalab', 'numerosalalab', 'numerosalalabes', 'lab', 'labes', 'numero', 'numeros', 'id', 'codigo'],
        },
    },
    'MIEMBRO_FACULTAD': {
        "pk": 'PersonaID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
            'CodDepto': ['coddepto', 'coddeptos', 'depto', 'deptos', 'cod', 'codes', 'id', 'codigo'],
            'TipoDocente': ['tipodocente', 'tipodocentes', 'docente', 'docentes', 'tipo', 'tipos'],
        },
    },
    'NO_TECNICO': {
        "pk": 'CodCurso',
        "columns": {
            'CodCurso': ['codcurso', 'codcursos', 'curso', 'cursos', 'cod', 'codes', 'id', 'codigo'],
        },
    },
    'OBLIGATORIO': {
        "pk": 'CodCurso',
        "columns": {
            'CodCurso': ['codcurso', 'codcursos', 'curso', 'cursos', 'cod', 'codes', 'id', 'codigo'],
        },
    },
    'OPCIONAL': {
        "pk": 'CodCurso',
        "columns": {
            'CodCurso': ['codcurso', 'codcursos', 'curso', 'cursos', 'cod', 'codes', 'id', 'codigo'],
        },
    },
    'PERSONA': {
        "pk": 'PersonaID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
            'PrimerNombre': ['primernombre', 'primernombres', 'nombre', 'nombres', 'primer', 'primeres'],
            'SegundoNombre': ['segundonombre', 'segundonombres', 'nombre', 'nombres', 'segundo', 'segundos'],
            'Apellido': ['apellido', 'apellidos'],
            'Telefono': ['telefono', 'telefonos'],
            'Direccion': ['direccion', 'direcciones'],
        },
    },
    'PROFESOR': {
        "pk": 'PersonaID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
        },
    },
    'PROF_ASISTENTE': {
        "pk": 'PersonaID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
        },
    },
    'PROF_ASOCIADO': {
        "pk": 'PersonaID',
        "columns": {
            'PersonaID': ['personaid', 'personaides', 'id', 'codigo', 'persona', 'personas'],
        },
    },
    'SECCION': {
        "pk": 'SeccionID',
        "columns": {
            'SeccionID': ['seccionid', 'seccionides', 'id', 'codigo', 'seccion', 'secciones'],
            'Semestre': ['semestre', 'semestres'],
            'AnioSeccion': ['anioseccion', 'aniosecciones', 'seccion', 'secciones', 'anio', 'anios'],
            'CodCurso': ['codcurso', 'codcursos', 'curso', 'cursos', 'cod', 'codes', 'id', 'codigo'],
        },
    },
    'TECNICO': {
        "pk": 'CodCurso',
        "columns": {
            'CodCurso': ['codcurso', 'codcursos', 'curso', 'cursos', 'cod', 'codes', 'id', 'codigo'],
        },
    },
    'TEMAS': {
        "pk": 'CodCurso,Tema',
        "columns": {
            'CodCurso': ['codcurso', 'codcursos', 'curso', 'cursos', 'cod', 'codes', 'id', 'codigo'],
            'Tema': ['tema', 'temas'],
        },
    },
    'TEORICO': {
        "pk": 'SeccionID',
        "columns": {
            'SeccionID': ['seccionid', 'seccionides', 'id', 'codigo', 'seccion', 'secciones'],
            'DiasTeoria': ['diasteoria', 'diateoria', 'diateorias', 'teoria', 'teorias', 'dia', 'dias'],
            'EdificioTeoria': ['edificioteoria', 'edificioteorias', 'teoria', 'teorias', 'edificio', 'edificios'],
            'NumSalaTeoria': ['numsalateoria', 'numerosalateoria', 'numerosalateorias', 'teoria', 'teorias', 'numero', 'numeros', 'id', 'codigo'],
        },
    },
}

DATE_COLUMNS: set[tuple[str, str]] = {
    ('DEPARTAMENTO', 'FechaInicioDir'),
    ('ESTUDIANTE', 'FechaNacimiento'),
}

FOREIGN_KEYS: list[ForeignKey] = [
    ForeignKey('AREAS', 'PersonaID', 'ESTUDIOS', 'PersonaID'),
    ForeignKey('AREAS', 'NumTesis', 'ESTUDIOS', 'NumTesis'),
    ForeignKey('ASISTE', 'AsistenteID', 'ASISTENTE_INV', 'PersonaID'),
    ForeignKey('ASISTE', 'SeccionID', 'SECCION', 'SeccionID'),
    ForeignKey('ASISTENTE_INV', 'PersonaID', 'MIEMBRO_FACULTAD', 'PersonaID'),
    ForeignKey('CURRICULO', 'CodDepto', 'DEPARTAMENTO', 'CodDepto'),
    ForeignKey('CURSA', 'SeccionID', 'SECCION', 'SeccionID'),
    ForeignKey('CURSA', 'PersonaID', 'ESTUDIANTE', 'PersonaID'),
    ForeignKey('CURSO', 'CodCurriculo', 'CURRICULO', 'CodCurriculo'),
    ForeignKey('DEPARTAMENTO', 'AreaDepto', 'ESPECIALIDAD_DEPTO', 'CodEspecialidad'),
    ForeignKey('DEPARTAMENTO', 'DirectorID', 'PROFESOR', 'PersonaID'),
    ForeignKey('DEPARTAMENTO', 'NombreFacultad', 'FACULTAD', 'NombreFacultad'),
    ForeignKey('DICTA', 'InstructorID', 'INSTRUCTOR', 'InstructorID'),
    ForeignKey('DICTA', 'SeccionID', 'SECCION', 'SeccionID'),
    ForeignKey('ESTUDIANTE', 'PersonaID', 'PERSONA', 'PersonaID'),
    ForeignKey('ESTUDIANTE', 'CodDepto', 'DEPARTAMENTO', 'CodDepto'),
    ForeignKey('ESTUDIOS', 'PersonaID', 'PERSONA', 'PersonaID'),
    ForeignKey('FACULTAD', 'DecanoID', 'PROFESOR', 'PersonaID'),
    ForeignKey('INSTRUCTOR', 'InstructorID', 'MIEMBRO_FACULTAD', 'PersonaID'),
    ForeignKey('LABORATORIO', 'SeccionID', 'SECCION', 'SeccionID'),
    ForeignKey('MIEMBRO_FACULTAD', 'CodDepto', 'DEPARTAMENTO', 'CodDepto'),
    ForeignKey('MIEMBRO_FACULTAD', 'PersonaID', 'PERSONA', 'PersonaID'),
    ForeignKey('NO_TECNICO', 'CodCurso', 'OPCIONAL', 'CodCurso'),
    ForeignKey('OBLIGATORIO', 'CodCurso', 'CURSO', 'CodCurso'),
    ForeignKey('OPCIONAL', 'CodCurso', 'CURSO', 'CodCurso'),
    ForeignKey('PROFESOR', 'PersonaID', 'INSTRUCTOR', 'InstructorID'),
    ForeignKey('PROF_ASISTENTE', 'PersonaID', 'INSTRUCTOR', 'InstructorID'),
    ForeignKey('PROF_ASOCIADO', 'PersonaID', 'INSTRUCTOR', 'InstructorID'),
    ForeignKey('SECCION', 'CodCurso', 'CURSO', 'CodCurso'),
    ForeignKey('TECNICO', 'CodCurso', 'OPCIONAL', 'CodCurso'),
    ForeignKey('TEMAS', 'CodCurso', 'CURSO', 'CodCurso'),
    ForeignKey('TEORICO', 'SeccionID', 'SECCION', 'SeccionID'),
]

ENTITY_ALIASES: dict[str, str] = {
    'areas': 'AREAS',
    'area': 'AREAS',
    'asiste': 'ASISTE',
    'asistes': 'ASISTE',
    'asistenteinv': 'ASISTENTE_INV',
    'asistente': 'ASISTENTE_INV',
    'asistentes': 'ASISTENTE_INV',
    'inv': 'ASISTENTE_INV',
    'inves': 'ASISTENTE_INV',
    'asistenteinves': 'ASISTENTE_INV',
    'curriculo': 'CURRICULO',
    'curriculos': 'CURRICULO',
    'cursa': 'CURSA',
    'cursas': 'CURSA',
    'curso': 'CURSO',
    'cursos': 'CURSO',
    'departamento': 'DEPARTAMENTO',
    'departamentos': 'DEPARTAMENTO',
    'dicta': 'DICTA',
    'dictas': 'DICTA',
    'especialidaddepto': 'ESPECIALIDAD_DEPTO',
    'especialidad': 'ESPECIALIDAD_DEPTO',
    'especialidades': 'ESPECIALIDAD_DEPTO',
    'depto': 'ESPECIALIDAD_DEPTO',
    'deptos': 'ESPECIALIDAD_DEPTO',
    'especialidaddeptos': 'ESPECIALIDAD_DEPTO',
    'estudiante': 'ESTUDIANTE',
    'estudiantes': 'ESTUDIANTE',
    'estudios': 'ESTUDIOS',
    'estudio': 'ESTUDIOS',
    'facultad': 'FACULTAD',
    'facultades': 'FACULTAD',
    'instructor': 'INSTRUCTOR',
    'instructores': 'INSTRUCTOR',
    'laboratorio': 'LABORATORIO',
    'laboratorios': 'LABORATORIO',
    'miembrofacultad': 'MIEMBRO_FACULTAD',
    'miembro': 'MIEMBRO_FACULTAD',
    'miembros': 'MIEMBRO_FACULTAD',
    'miembrofacultades': 'MIEMBRO_FACULTAD',
    'notecnico': 'NO_TECNICO',
    'numero': 'NO_TECNICO',
    'numeros': 'NO_TECNICO',
    'nro': 'NO_TECNICO',
    'nros': 'NO_TECNICO',
    'tecnico': 'NO_TECNICO',
    'tecnicos': 'NO_TECNICO',
    'notecnicos': 'NO_TECNICO',
    'obligatorio': 'OBLIGATORIO',
    'obligatorios': 'OBLIGATORIO',
    'opcional': 'OPCIONAL',
    'opcionales': 'OPCIONAL',
    'persona': 'PERSONA',
    'personas': 'PERSONA',
    'profesor': 'PROFESOR',
    'profesores': 'PROFESOR',
    'profasistente': 'PROF_ASISTENTE',
    'prof': 'PROF_ASISTENTE',
    'profes': 'PROF_ASISTENTE',
    'profasistentes': 'PROF_ASISTENTE',
    'profasociado': 'PROF_ASOCIADO',
    'asociado': 'PROF_ASOCIADO',
    'asociados': 'PROF_ASOCIADO',
    'profasociados': 'PROF_ASOCIADO',
    'seccion': 'SECCION',
    'secciones': 'SECCION',
    'temas': 'TEMAS',
    'tema': 'TEMAS',
    'teorico': 'TEORICO',
    'teoricos': 'TEORICO',
}

ROOT_ATTRIBUTE_OVERRIDES: dict[tuple[str, str], str] = {
    ('CURRICULO', 'tipo'): 'TipoEducacion',
    ('CURSO', 'nombre'): 'NombreCurso',
    ('CURSO', 'descripcion'): 'DescCurso',
    ('CURSO', 'tipo'): 'TipoCurso',
    ('DEPARTAMENTO', 'nombre'): 'NombreDepto',
    ('DEPARTAMENTO', 'fecha'): 'FechaInicioDir',
    ('DEPARTAMENTO', 'telefono'): 'TelDepto',
    ('ESPECIALIDAD_DEPTO', 'nombre'): 'NombreEspecialidad',
    ('ESTUDIANTE', 'fecha'): 'FechaNacimiento',
    ('ESTUDIOS', 'nombre'): 'NombreTesis',
    ('ESTUDIOS', 'tipo'): 'TipoTesis',
    ('FACULTAD', 'nombre'): 'NombreFacultad',
    ('FACULTAD', 'telefono'): 'TelFacultad',
    ('MIEMBRO_FACULTAD', 'tipo'): 'TipoDocente',
    ('PERSONA', 'nombre'): 'PrimerNombre',
    ('PERSONA', 'telefono'): 'Telefono',
    ('PERSONA', 'direccion'): 'Direccion',
}

COMPUTED_FIELDS: dict[tuple[str, str], tuple[str, str, str]] = {
}

AGGREGATE_VIEWS: set[str] = set()

_ENTITY_INDEX = {normalize(k): v for k, v in ENTITY_ALIASES.items()}

_COLUMN_INDEX: dict[str, dict[str, list[str]]] = {}
for _table, _meta in TABLES.items():
    _idx: dict[str, list[str]] = {}
    for _column, _aliases in _meta["columns"].items():
        for _alias in _aliases + [_column]:
            _idx.setdefault(normalize(_alias), []).append(_column)
    _COLUMN_INDEX[_table] = _idx


class DatabaseCatalog:
    def normalize(self, text: str) -> str:
        return normalize(text)

    def find_entity(self, name: str) -> Optional[str]:
        return _ENTITY_INDEX.get(normalize(name))

    def find_columns(self, table: str, name: str) -> list[str]:
        return list(_COLUMN_INDEX.get(table, {}).get(normalize(name), []))

    def find_root_override(self, table: str, name: str) -> Optional[str]:
        return ROOT_ATTRIBUTE_OVERRIDES.get((table, normalize(name)))

    def neighbors(self, table: str) -> list[JoinEdge]:
        edges: list[JoinEdge] = []
        for fk in FOREIGN_KEYS:
            if fk.table == table:
                edges.append(JoinEdge(table, fk.column, fk.ref_table, fk.ref_column))
            elif fk.ref_table == table:
                edges.append(JoinEdge(table, fk.ref_column, fk.table, fk.column))
        return edges

    def is_date_column(self, table: str, column: str) -> bool:
        return (table, column) in DATE_COLUMNS

    def get_computed_field(self, root: str, name: str):
        return COMPUTED_FIELDS.get((root, normalize(name)))

    def is_aggregate_view(self, name: str) -> bool:
        return normalize(name) in AGGREGATE_VIEWS

    def get_display_column(self, table: str) -> Optional[str]:
        col = self.find_root_override(table, "nombre")
        if col is None:
            cols = self.find_columns(table, "nombre")
            col = cols[0] if cols else None
        return col


def find_entity(name: str) -> Optional[str]:
    return _ENTITY_INDEX.get(normalize(name))


def find_columns(table: str, name: str) -> list[str]:
    return list(_COLUMN_INDEX.get(table, {}).get(normalize(name), []))


def find_root_override(table: str, name: str) -> Optional[str]:
    return ROOT_ATTRIBUTE_OVERRIDES.get((table, normalize(name)))


def neighbors(table: str) -> list[JoinEdge]:
    return DatabaseCatalog().neighbors(table)

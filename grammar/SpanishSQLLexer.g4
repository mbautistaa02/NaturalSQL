lexer grammar SpanishSQLLexer;

// Fragmentos para aceptar palabras con y sin acento
fragment FA: [AaÁá];
fragment FE: [EeÉé];
fragment FI: [IiÍí];
fragment FO: [OoÓó];
fragment FU: [UuÚú];

// Verbos de consulta
MUESTRAME : [Mm][Uu]FE[Ss][Tt][Rr]FA[Mm]FE;
SELECCIONA : [Se][Ee][Ll][Ee][Cc][Cc][Ii][Oo][Nn][Aa];
MOSTRAR   : [Mm][Oo][Ss][Tt][Rr]FA[Rr];
LISTA     : [Ll][Ii][Ss][Tt]FA;
LISTAR    : [Ll][Ii][Ss][Tt]FA[Rr];
DAME      : [Dd]FA[Mm]FE;
CONSULTA  : [Cc][Oo][Nn][Ss][Uu][Ll][Tt]FA;
CALCULA   : [Cc]FA[Ll][Cc][Uu][Ll]FA;
CUENTA    : [Cc][Uu]FE[Nn][Tt]FA;
CUANTOS   : [Cc][Uu]FA[Nn][Tt][Oo][Ss];
CUANTAS   : [Cc][Uu]FA[Nn][Tt]FA[Ss];
EXPONGA   : [Ee][Xx][Pp][Oo][Nn][Gg]FA;

// Operaciones CRUD
INSERTAR  : [Ii][Nn][Ss][Ee][Rr][Tt]FA[Rr];
INSERTA   : [Ii][Nn][Ss][Ee][Rr][Tt]FA;
AGREGAR   : [Aa][Gg][Rr][Ee][Gg]FA[Rr];
AGREGA    : [Aa][Gg][Rr][Ee][Gg]FA;
AÑADIR    : [Aa][Ññ][Aa][Dd][Ii][Rr];
AÑADE     : [Aa][Ññ][Aa][Dd][Ee];
REGISTRAR : [Rr][Ee][Gg][Ii][Ss][Tt][Rr]FA[Rr];
REGISTRA  : [Rr][Ee][Gg][Ii][Ss][Tt][Rr]FA;
GUARDAR   : [Gg][Uu]FA[Rr][Dd]FA[Rr];
GUARDA    : [Gg][Uu]FA[Rr][Dd]FA;
CREAR     : [Cc][Rr][Ee]FA[Rr];
CREA      : [Cc][Rr][Ee]FA;
ACTUALIZAR: [Aa][Cc][Tt][Uu]FA[Ll][Ii][Zz]FA[Rr];
ACTUALIZA : [Aa][Cc][Tt][Uu]FA[Ll][Ii][Zz]FA;
MODIFICAR : [Mm][Oo][Dd][Ii][Ff][Ii][Cc]FA[Rr];
MODIFICA  : [Mm][Oo][Dd][Ii][Ff][Ii][Cc]FA;
ELIMINAR  : [Ee][Ll][Ii][Mm][Ii][Nn]FA[Rr];
ELIMINA   : [Ee][Ll][Ii][Mm][Ii][Nn]FA;
BORRAR    : [Bb][Oo][Rr][Rr]FA[Rr];
BORRA     : [Bb][Oo][Rr][Rr]FA;
QUITAR    : [Qq][Uu][Ii][Tt]FA[Rr];
QUITA     : [Qq][Uu][Ii][Tt]FA;
RETIRAR   : [Rr][Ee][Tt][Ii][Rr]FA[Rr];
RETIRA    : [Rr][Ee][Tt][Ii][Rr]FA;
SUPRIMIR  : [Ss][Uu][Pp][Rr][Ii][Mm][Ii][Rr];
SUPRIME   : [Ss][Uu][Pp][Rr][Ii][Mm][Ee];
CAMBIAR   : [Cc]FA[Mm][Bb][Ii]FA[Rr];
CAMBIA    : [Cc]FA[Mm][Bb][Ii]FA;
PONER     : [Pp][Oo][Nn][Ee][Rr];
PONE      : [Pp][Oo][Nn][Ee];
LLAMADO   : [Ll][Ll][Aa][Mm]FA[Dd][Oo];
LLAMADA   : [Ll][Ll][Aa][Mm]FA[Dd]FA;
NOMBRE    : [Nn][Oo][Mm][Bb][Rr][Ee];
ES        : [Ee][Ss];
SEA       : [Ss][Ee]FA;
ESTABLECE : [Ee][Ss][Tt]FA[Bb][Ll][Ee][Cc][Ee];
ESTABLECER: [Ee][Ss][Tt]FA[Bb][Ll][Ee][Cc][Ee][Rr];
ESTABLECIENDO: [Ee][Ss][Tt]FA[Bb][Ll][Ee][Cc][Ii][Ee][Nn][Dd][Oo];
PONIENDO  : [Pp][Oo][Nn][Ii][Ee][Nn][Dd][Oo];
ASIGNAR   : [Aa][Ss][Ii][Gg][Nn]FA[Rr];
VALORES   : [Vv]FA[Ll][Oo][Rr][Ee][Ss];

// Determinantes
TODOS    : [Tt][Oo][Dd][Oo][Ss];
TODAS    : [Tt][Oo][Dd]FA[Ss];
EL       : [Ee][Ll];
LA       : [Ll]FA;
LOS      : [Ll][Oo][Ss];
LAS      : [Ll]FA[Ss];
UN       : [Uu][Nn];
UNA      : [Uu][Nn]FA;

// Palabras estructurales
DE        : [Dd]FE;
DEL       : [Dd]FE[Ll];
AL        : FA[Ll];
A         : FA;
EN        : FE[Nn];
QUE       : [Qq][Uu]FE;
DONDE     : [Dd][Oo][Nn][Dd]FE;
CON       : [Cc][Oo][Nn];
SIN       : [Ss][Ii][Nn];
POR       : [Pp][Oo][Rr];
PARA      : [Pp]FA[Rr]FA;
CADA      : [Cc]FA[Dd]FA;
Y         : [Yy];
O         : [Oo];
NO        : [Nn][Oo];
HAY       : [Hh]FA[Yy];
SUS       : [Ss][Uu][Ss];

// Operadores en palabras
MAYOR     : [Mm]FA[Yy][Oo][Rr];
MENOR     : [Mm]FE[Nn][Oo][Rr];
IGUAL     : [Ii][Gg][Uu]FA[Ll];
DISTINTO  : [Dd][Ii][Ss][Tt][Ii][Nn][Tt][Oo];
DIFERENTE : [Dd][Ii][Ff]FE[Rr]FE[Nn][Tt]FE;
MAS       : [Mm]FA[Ss];
MENOS     : [Mm]FE[Nn][Oo][Ss];
COMO      : [Cc][Oo][Mm][Oo];
CONTIENE  : [Cc][Oo][Nn][Tt][Ii]FE[Nn]FE;
EMPIEZA   : FE[Mm][Pp][Ii]FE[Zz]FA;
TERMINA   : [Tt]FE[Rr][Mm][Ii][Nn]FA;
ENTRE     : FE[Nn][Tt][Rr]FE;
ANTES     : FA[Nn][Tt]FE[Ss];
DESPUES   : [Dd]FE[Ss][Pp][Uu]FE[Ss];
DESDE     : [Dd]FE[Ss][Dd]FE;
HASTA     : [Hh]FA[Ss][Tt]FA;
CUYO      : [Cc][Uu][Yy][Oo];
CUYA      : [Cc][Uu][Yy]FA;

// Formas verbales genéricas de posesión o pertenencia
TIENE     : [Tt][Ii]FE[Nn]FE;
TIENEN    : [Tt][Ii]FE[Nn]FE[Nn];
TENGAN    : [Tt]FE[Nn][Gg]FA[Nn];
ESTA      : FE[Ss][Tt]FA;
ESTAN     : FE[Ss][Tt]FA[Nn];
PERTENECE : [Pp]FE[Rr][Tt]FE[Nn]FE[Cc]FE;
PERTENECEN: [Pp]FE[Rr][Tt]FE[Nn]FE[Cc]FE[Nn];
ASOCIADO  : [Aa][Ss][Oo][Cc][Ii]FA[Dd][Oo];
ASOCIADOS : [Aa][Ss][Oo][Cc][Ii]FA[Dd][Oo][Ss];

// Agregaciones
PROMEDIO  : [Pp][Rr][Oo][Mm]FE[Dd][Ii][Oo];
SUMA      : [Ss][Uu][Mm]FA;
MINIMO    : [Mm][Ii][Nn][Ii][Mm][Oo];
MAXIMO    : [Mm]FA[Xx][Ii][Mm][Oo];
CANTIDAD  : [Cc]FA[Nn][Tt][Ii][Dd]FA[Dd];

// Orden y límite
ORDEN       : [Oo][Rr][Dd]FE[Nn];
ORDENADO    : [Oo][Rr][Dd]FE[Nn]FA[Dd][Oo];
ORDENADOS   : [Oo][Rr][Dd]FE[Nn]FA[Dd]([Oo][Ss]|FA[Ss]);
ASCENDENTE  : FA[Ss][Cc]FE[Nn][Dd]FE[Nn][Tt]FE;
DESCENDENTE : [Dd]FE[Ss][Cc]FE[Nn][Dd]FE[Nn][Tt]FE;
PRIMER      : [Pp][Rr][Ii][Mm]FE[Rr];
PRIMEROS    : [Pp][Rr][Ii][Mm]FE[Rr][Oo][Ss];
LIMITE      : [Ll][Ii][Mm][Ii][Tt]FE;

// Operadores simbólicos
GE        : '>=';
LE        : '<=';
NE        : '!=' | '<>';
EQ        : '=';
GT        : '>';
LT        : '<';

// Símbolos
LPAREN    : '(';
RPAREN    : ')';
PUNTO     : '.';
COMA      : ',';

// Literales (FECHA antes que NUMERO para que 2024-01-01 no se parta)
FECHA     : [0-9]{4} '-' [0-9]{2} '-' [0-9]{2}
          | [0-9]{2} '/' [0-9]{2} '/' [0-9]{4}
          ;
NUMERO    : '-'? [0-9]+ ('.' [0-9]+)?;
CADENA    : '\'' ~[\r\n']* '\''
          | '"' ~[\r\n"]* '"'
          ;

// Identificadores genéricos (tablas, columnas, verbos específicos y valores)
ID        : [a-zA-ZáéíóúÁÉÍÓÚñÑüÜ_]
            [a-zA-ZáéíóúÁÉÍÓÚñÑüÜ0-9_]*;

// Ignorados (se quita '.' de PUNTUACION para permitir tabla.columna)
WS        : [ \t\r\n]+ -> skip;
PUNTUACION: [;:¿?¡!] -> skip;

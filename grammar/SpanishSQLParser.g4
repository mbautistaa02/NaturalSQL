parser grammar SpanishSQLParser;

options {
  tokenVocab = SpanishSQLLexer;
}

consulta
    : verboConsulta (TODOS | TODAS)? seleccion HAY?
      clausulaDonde?
      clausulaJoin*
      clausulaAgrupacion?
      clausulaOrden?
      clausulaLimite?
      EOF
    ;

verboConsulta
    : MUESTRAME | MOSTRAR | LISTA | LISTAR | DAME | CONSULTA | EXPONGA

    | CALCULA | CUENTA | CUANTOS | CUANTAS
    ;

determinante
    : EL | LA | LOS | LAS | UN | UNA
    ;

// Permite que ciertas palabras clave funcionen también como nombres de tablas/columnas
identificador
    : ID
    | ORDEN | PROMEDIO | SUMA | MINIMO | MAXIMO | CANTIDAD | LIMITE
    ;

entidad
    : identificador (DE identificador)?
    ;

atributoSimple
    : identificador (DE identificador)?
    ;

atributo
    : atributoSimple
    | agregado
    ;

seleccion
    : determinante? limiteInicial? (proyeccion DE)? determinante? entidad
    ;

limiteInicial
    : (PRIMER | PRIMEROS | LIMITE) NUMERO
    | NUMERO
    ;

proyeccion
    : atributo (Y atributo)*
    ;

agregado
    : (PROMEDIO | SUMA | MINIMO | MAXIMO | CANTIDAD) DE atributoSimple
    ;

clausulaDonde
    : (DONDE | QUE | CON | CUYO | CUYA) condicion ((Y | O) condicion)*
    ;

clausulaJoin
    : (Y | CON) SUS? determinante? entidad

    | (DE | DEL) determinante? entidad (valorNombre)?
    | (PERTENECE | PERTENECEN | ASOCIADO | ASOCIADOS) (A | CON)? determinante? entidad (valorNombre)?
    | ID POR determinante? entidad (valorNombre)?
    ;

valorNombre
    : CADENA
    | ID+
    ;

condicion
    : NO? (TIENE | TIENEN | TENGAN | HAY | ID)?
      ( atributo operador valor
      | operador valor atributoSimple
      | atributo ENTRE valor Y valor
      | ENTRE valor Y valor atributoSimple

      | atributo (DE | DESDE) valor (A | HASTA) valor
      | atributoSimple QUE? CONTIENE CADENA
      | atributoSimple QUE? EMPIEZA CON CADENA
      | atributoSimple QUE? TERMINA CON CADENA
      | atributoSimple COMO CADENA
      | NUMERO atributoSimple
      | atributoSimple NUMERO
      )
    ;

operador
    : (MAYOR | MENOR) O IGUAL (A | QUE)?

    | MAYOR (QUE | A)?
    | MENOR (QUE | A)?
    | MAS (DE | QUE)?
    | MENOS (DE | QUE)?
    | IGUAL (A)?

    | (DISTINTO | DIFERENTE) (DE | A)?
    | (ANTES | DESPUES) (DE)?
    | DESDE | HASTA | EN
    | GE | LE | NE | EQ | GT | LT
    ;

valor
    : NUMERO
    | CADENA
    | identificador
    ;

clausulaAgrupacion
    : POR determinante? atributo
    ;

clausulaOrden
    : (ORDEN | ORDENADO | ORDENADOS) POR? atributo (ASCENDENTE | DESCENDENTE)?
    ;

clausulaLimite
    : (LIMITE | PRIMER | PRIMEROS) NUMERO
    ;

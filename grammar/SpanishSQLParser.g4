parser grammar SpanishSQLParser;

options {
  tokenVocab = SpanishSQLLexer;
}

consulta
    : consultaSelect
    | consultaInsert
    | consultaUpdate
    | consultaDelete
    ;

consultaSelect
    : verboConsulta (TODOS | TODAS)? seleccion HAY?
      clausulaDonde?
      clausulaJoin*
      clausulaAgrupacion?
      clausulaOrden?
      clausulaLimite?
      EOF
    ;

consultaInsert
    : (INSERTAR | INSERTA | AGREGAR | AGREGA | CREAR | CREA | AÑADIR | AÑADE | REGISTRAR | REGISTRA | GUARDAR | GUARDA)
      (EN | A | AL)? determinante? entidad
      (CON | VALORES)? asignacion (COMA asignacion)* EOF
    | (INSERTAR | INSERTA | AGREGAR | AGREGA | CREAR | CREA | AÑADIR | AÑADE | REGISTRAR | REGISTRA | GUARDAR | GUARDA)
      (EN | A | AL)? determinante? entidad
      (LLAMADO | LLAMADA) valorNombre
      (CON datoNatural ((COMA | Y) datoNatural)*)?
      EOF
    | (INSERTAR | INSERTA | AGREGAR | AGREGA | CREAR | CREA | AÑADIR | AÑADE | REGISTRAR | REGISTRA | GUARDAR | GUARDA)
      (EN | A | AL)? determinante? entidad
      (CON)? NOMBRE valorNombre
      ((COMA | Y) datoNatural)*
      EOF
    ;

consultaUpdate
    : (ACTUALIZAR | ACTUALIZA | MODIFICAR | MODIFICA | CAMBIAR | CAMBIA | PONER | PONE) entidad
      (ESTABLECE | ESTABLECER | ASIGNAR | CON)
      asignacion (COMA asignacion)*
      clausulaDonde EOF
    | (CAMBIAR | CAMBIA | PONER | PONE) (LOS | LAS)? asignacionNatural
      EN determinante? entidad valorNombre EOF
    | (ACTUALIZAR | ACTUALIZA | MODIFICAR | MODIFICA | CAMBIAR | CAMBIA | PONER | PONE)
      determinante? entidad (LLAMADO | LLAMADA) valorNombre
      (ESTABLECE | ESTABLECER | ESTABLECIENDO | PONIENDO | ASIGNAR)
      asignacion (COMA asignacion)* EOF
    ;

consultaDelete
    : (ELIMINAR | ELIMINA | BORRAR | BORRA | QUITAR | QUITA | RETIRAR | RETIRA | SUPRIMIR | SUPRIME) entidad
      clausulaDonde EOF
    | (ELIMINAR | ELIMINA | BORRAR | BORRA | QUITAR | QUITA | RETIRAR | RETIRA | SUPRIMIR | SUPRIME) determinante? entidad
      ((CUYO | CUYA) atributoSimple (SEA | ES) valorNombre
       | (LLAMADO | LLAMADA) valorNombre
       | CON NOMBRE valorNombre
       | NOMBRE valorNombre) EOF
    ;

asignacionNatural
    : atributoSimple A valor
    ;

datoNatural
    : valor atributoSimple
    | atributoSimple (EQ | IGUAL A?) valor
    ;

asignacion
    : atributoSimple (EQ | IGUAL A?) valor
    ;

verboConsulta
    : MUESTRAME | MOSTRAR | LISTA | LISTAR | DAME | CONSULTA | EXPONGA | SELECCIONA

    | CALCULA | CUENTA | CUANTOS | CUANTAS
    ;

determinante
    : EL | LA | LOS | LAS | UN | UNA
    ;

// Permite que ciertas palabras clave funcionen también como nombres de tablas/columnas
identificador
    : ID
    | ORDEN | PROMEDIO | SUMA | MINIMO | MAXIMO | CANTIDAD | LIMITE
    | NOMBRE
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

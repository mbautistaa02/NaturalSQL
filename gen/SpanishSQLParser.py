# Generated from C:/Users/ramir/Desktop/SEMESTRE-9/lenguajes/NaturalSQL/grammar/SpanishSQLParser.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,91,310,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,1,0,
        1,0,3,0,43,8,0,1,0,1,0,3,0,47,8,0,1,0,3,0,50,8,0,1,0,5,0,53,8,0,
        10,0,12,0,56,9,0,1,0,3,0,59,8,0,1,0,3,0,62,8,0,1,0,3,0,65,8,0,1,
        0,1,0,1,1,1,1,1,2,1,2,1,3,1,3,1,4,1,4,1,4,3,4,78,8,4,1,5,1,5,1,5,
        3,5,83,8,5,1,6,1,6,3,6,87,8,6,1,7,3,7,90,8,7,1,7,3,7,93,8,7,1,7,
        1,7,1,7,3,7,98,8,7,1,7,3,7,101,8,7,1,7,1,7,1,8,1,8,1,8,3,8,108,8,
        8,1,9,1,9,1,9,5,9,113,8,9,10,9,12,9,116,9,9,1,10,1,10,1,10,1,10,
        1,11,1,11,1,11,1,11,5,11,126,8,11,10,11,12,11,129,9,11,1,12,1,12,
        3,12,133,8,12,1,12,3,12,136,8,12,1,12,1,12,1,12,3,12,141,8,12,1,
        12,1,12,3,12,145,8,12,1,12,1,12,3,12,149,8,12,1,12,3,12,152,8,12,
        1,12,1,12,3,12,156,8,12,1,12,1,12,1,12,3,12,161,8,12,1,12,1,12,3,
        12,165,8,12,3,12,167,8,12,1,13,1,13,4,13,171,8,13,11,13,12,13,172,
        3,13,175,8,13,1,14,3,14,178,8,14,1,14,3,14,181,8,14,1,14,1,14,1,
        14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,
        14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,3,
        14,211,8,14,1,14,1,14,1,14,1,14,1,14,3,14,218,8,14,1,14,1,14,1,14,
        1,14,1,14,1,14,3,14,226,8,14,1,14,1,14,1,14,1,14,1,14,1,14,1,14,
        1,14,1,14,1,14,1,14,1,14,1,14,3,14,241,8,14,1,15,1,15,1,15,1,15,
        3,15,247,8,15,1,15,1,15,3,15,251,8,15,1,15,1,15,3,15,255,8,15,1,
        15,1,15,3,15,259,8,15,1,15,1,15,3,15,263,8,15,1,15,1,15,3,15,267,
        8,15,1,15,1,15,3,15,271,8,15,1,15,1,15,3,15,275,8,15,1,15,1,15,1,
        15,1,15,1,15,1,15,1,15,1,15,1,15,3,15,286,8,15,1,16,1,16,1,16,3,
        16,291,8,16,1,17,1,17,3,17,295,8,17,1,17,1,17,1,18,1,18,3,18,301,
        8,18,1,18,1,18,3,18,305,8,18,1,19,1,19,1,19,1,19,0,0,20,0,2,4,6,
        8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,0,23,1,0,12,13,1,
        0,1,11,1,0,14,19,3,0,62,67,74,74,87,87,1,0,72,74,1,0,62,66,2,0,25,
        27,53,54,1,0,32,33,2,0,27,27,32,32,1,0,20,21,2,0,60,61,90,91,2,0,
        23,23,27,27,3,0,35,35,55,57,87,87,2,0,20,20,51,51,2,0,23,23,52,52,
        1,0,37,38,2,0,23,23,25,25,2,0,20,20,25,25,1,0,40,41,2,0,20,20,23,
        23,1,0,49,50,1,0,67,69,1,0,70,71,364,0,40,1,0,0,0,2,68,1,0,0,0,4,
        70,1,0,0,0,6,72,1,0,0,0,8,74,1,0,0,0,10,79,1,0,0,0,12,86,1,0,0,0,
        14,89,1,0,0,0,16,107,1,0,0,0,18,109,1,0,0,0,20,117,1,0,0,0,22,121,
        1,0,0,0,24,166,1,0,0,0,26,174,1,0,0,0,28,177,1,0,0,0,30,285,1,0,
        0,0,32,290,1,0,0,0,34,292,1,0,0,0,36,298,1,0,0,0,38,306,1,0,0,0,
        40,42,3,2,1,0,41,43,7,0,0,0,42,41,1,0,0,0,42,43,1,0,0,0,43,44,1,
        0,0,0,44,46,3,14,7,0,45,47,5,35,0,0,46,45,1,0,0,0,46,47,1,0,0,0,
        47,49,1,0,0,0,48,50,3,22,11,0,49,48,1,0,0,0,49,50,1,0,0,0,50,54,
        1,0,0,0,51,53,3,24,12,0,52,51,1,0,0,0,53,56,1,0,0,0,54,52,1,0,0,
        0,54,55,1,0,0,0,55,58,1,0,0,0,56,54,1,0,0,0,57,59,3,34,17,0,58,57,
        1,0,0,0,58,59,1,0,0,0,59,61,1,0,0,0,60,62,3,36,18,0,61,60,1,0,0,
        0,61,62,1,0,0,0,62,64,1,0,0,0,63,65,3,38,19,0,64,63,1,0,0,0,64,65,
        1,0,0,0,65,66,1,0,0,0,66,67,5,0,0,1,67,1,1,0,0,0,68,69,7,1,0,0,69,
        3,1,0,0,0,70,71,7,2,0,0,71,5,1,0,0,0,72,73,7,3,0,0,73,7,1,0,0,0,
        74,77,3,6,3,0,75,76,5,20,0,0,76,78,3,6,3,0,77,75,1,0,0,0,77,78,1,
        0,0,0,78,9,1,0,0,0,79,82,3,6,3,0,80,81,5,20,0,0,81,83,3,6,3,0,82,
        80,1,0,0,0,82,83,1,0,0,0,83,11,1,0,0,0,84,87,3,10,5,0,85,87,3,20,
        10,0,86,84,1,0,0,0,86,85,1,0,0,0,87,13,1,0,0,0,88,90,3,4,2,0,89,
        88,1,0,0,0,89,90,1,0,0,0,90,92,1,0,0,0,91,93,3,16,8,0,92,91,1,0,
        0,0,92,93,1,0,0,0,93,97,1,0,0,0,94,95,3,18,9,0,95,96,5,20,0,0,96,
        98,1,0,0,0,97,94,1,0,0,0,97,98,1,0,0,0,98,100,1,0,0,0,99,101,3,4,
        2,0,100,99,1,0,0,0,100,101,1,0,0,0,101,102,1,0,0,0,102,103,3,8,4,
        0,103,15,1,0,0,0,104,105,7,4,0,0,105,108,5,85,0,0,106,108,5,85,0,
        0,107,104,1,0,0,0,107,106,1,0,0,0,108,17,1,0,0,0,109,114,3,12,6,
        0,110,111,5,32,0,0,111,113,3,12,6,0,112,110,1,0,0,0,113,116,1,0,
        0,0,114,112,1,0,0,0,114,115,1,0,0,0,115,19,1,0,0,0,116,114,1,0,0,
        0,117,118,7,5,0,0,118,119,5,20,0,0,119,120,3,10,5,0,120,21,1,0,0,
        0,121,122,7,6,0,0,122,127,3,28,14,0,123,124,7,7,0,0,124,126,3,28,
        14,0,125,123,1,0,0,0,126,129,1,0,0,0,127,125,1,0,0,0,127,128,1,0,
        0,0,128,23,1,0,0,0,129,127,1,0,0,0,130,132,7,8,0,0,131,133,5,36,
        0,0,132,131,1,0,0,0,132,133,1,0,0,0,133,135,1,0,0,0,134,136,3,4,
        2,0,135,134,1,0,0,0,135,136,1,0,0,0,136,137,1,0,0,0,137,167,3,8,
        4,0,138,140,7,9,0,0,139,141,3,4,2,0,140,139,1,0,0,0,140,141,1,0,
        0,0,141,142,1,0,0,0,142,144,3,8,4,0,143,145,3,26,13,0,144,143,1,
        0,0,0,144,145,1,0,0,0,145,167,1,0,0,0,146,148,7,10,0,0,147,149,7,
        11,0,0,148,147,1,0,0,0,148,149,1,0,0,0,149,151,1,0,0,0,150,152,3,
        4,2,0,151,150,1,0,0,0,151,152,1,0,0,0,152,153,1,0,0,0,153,155,3,
        8,4,0,154,156,3,26,13,0,155,154,1,0,0,0,155,156,1,0,0,0,156,167,
        1,0,0,0,157,158,5,87,0,0,158,160,5,29,0,0,159,161,3,4,2,0,160,159,
        1,0,0,0,160,161,1,0,0,0,161,162,1,0,0,0,162,164,3,8,4,0,163,165,
        3,26,13,0,164,163,1,0,0,0,164,165,1,0,0,0,165,167,1,0,0,0,166,130,
        1,0,0,0,166,138,1,0,0,0,166,146,1,0,0,0,166,157,1,0,0,0,167,25,1,
        0,0,0,168,175,5,86,0,0,169,171,5,87,0,0,170,169,1,0,0,0,171,172,
        1,0,0,0,172,170,1,0,0,0,172,173,1,0,0,0,173,175,1,0,0,0,174,168,
        1,0,0,0,174,170,1,0,0,0,175,27,1,0,0,0,176,178,5,34,0,0,177,176,
        1,0,0,0,177,178,1,0,0,0,178,180,1,0,0,0,179,181,7,12,0,0,180,179,
        1,0,0,0,180,181,1,0,0,0,181,240,1,0,0,0,182,183,3,12,6,0,183,184,
        3,30,15,0,184,185,3,32,16,0,185,241,1,0,0,0,186,187,3,30,15,0,187,
        188,3,32,16,0,188,189,3,10,5,0,189,241,1,0,0,0,190,191,3,12,6,0,
        191,192,5,48,0,0,192,193,3,32,16,0,193,194,5,32,0,0,194,195,3,32,
        16,0,195,241,1,0,0,0,196,197,5,48,0,0,197,198,3,32,16,0,198,199,
        5,32,0,0,199,200,3,32,16,0,200,201,3,10,5,0,201,241,1,0,0,0,202,
        203,3,12,6,0,203,204,7,13,0,0,204,205,3,32,16,0,205,206,7,14,0,0,
        206,207,3,32,16,0,207,241,1,0,0,0,208,210,3,10,5,0,209,211,5,25,
        0,0,210,209,1,0,0,0,210,211,1,0,0,0,211,212,1,0,0,0,212,213,5,45,
        0,0,213,214,5,86,0,0,214,241,1,0,0,0,215,217,3,10,5,0,216,218,5,
        25,0,0,217,216,1,0,0,0,217,218,1,0,0,0,218,219,1,0,0,0,219,220,5,
        46,0,0,220,221,5,27,0,0,221,222,5,86,0,0,222,241,1,0,0,0,223,225,
        3,10,5,0,224,226,5,25,0,0,225,224,1,0,0,0,225,226,1,0,0,0,226,227,
        1,0,0,0,227,228,5,47,0,0,228,229,5,27,0,0,229,230,5,86,0,0,230,241,
        1,0,0,0,231,232,3,10,5,0,232,233,5,44,0,0,233,234,5,86,0,0,234,241,
        1,0,0,0,235,236,5,85,0,0,236,241,3,10,5,0,237,238,3,10,5,0,238,239,
        5,85,0,0,239,241,1,0,0,0,240,182,1,0,0,0,240,186,1,0,0,0,240,190,
        1,0,0,0,240,196,1,0,0,0,240,202,1,0,0,0,240,208,1,0,0,0,240,215,
        1,0,0,0,240,223,1,0,0,0,240,231,1,0,0,0,240,235,1,0,0,0,240,237,
        1,0,0,0,241,29,1,0,0,0,242,243,7,15,0,0,243,244,5,33,0,0,244,246,
        5,39,0,0,245,247,7,16,0,0,246,245,1,0,0,0,246,247,1,0,0,0,247,286,
        1,0,0,0,248,250,5,37,0,0,249,251,7,16,0,0,250,249,1,0,0,0,250,251,
        1,0,0,0,251,286,1,0,0,0,252,254,5,38,0,0,253,255,7,16,0,0,254,253,
        1,0,0,0,254,255,1,0,0,0,255,286,1,0,0,0,256,258,5,42,0,0,257,259,
        7,17,0,0,258,257,1,0,0,0,258,259,1,0,0,0,259,286,1,0,0,0,260,262,
        5,43,0,0,261,263,7,17,0,0,262,261,1,0,0,0,262,263,1,0,0,0,263,286,
        1,0,0,0,264,266,5,39,0,0,265,267,5,23,0,0,266,265,1,0,0,0,266,267,
        1,0,0,0,267,286,1,0,0,0,268,270,7,18,0,0,269,271,7,19,0,0,270,269,
        1,0,0,0,270,271,1,0,0,0,271,286,1,0,0,0,272,274,7,20,0,0,273,275,
        5,20,0,0,274,273,1,0,0,0,274,275,1,0,0,0,275,286,1,0,0,0,276,286,
        5,51,0,0,277,286,5,52,0,0,278,286,5,24,0,0,279,286,5,75,0,0,280,
        286,5,76,0,0,281,286,5,77,0,0,282,286,5,78,0,0,283,286,5,79,0,0,
        284,286,5,80,0,0,285,242,1,0,0,0,285,248,1,0,0,0,285,252,1,0,0,0,
        285,256,1,0,0,0,285,260,1,0,0,0,285,264,1,0,0,0,285,268,1,0,0,0,
        285,272,1,0,0,0,285,276,1,0,0,0,285,277,1,0,0,0,285,278,1,0,0,0,
        285,279,1,0,0,0,285,280,1,0,0,0,285,281,1,0,0,0,285,282,1,0,0,0,
        285,283,1,0,0,0,285,284,1,0,0,0,286,31,1,0,0,0,287,291,5,85,0,0,
        288,291,5,86,0,0,289,291,3,6,3,0,290,287,1,0,0,0,290,288,1,0,0,0,
        290,289,1,0,0,0,291,33,1,0,0,0,292,294,5,29,0,0,293,295,3,4,2,0,
        294,293,1,0,0,0,294,295,1,0,0,0,295,296,1,0,0,0,296,297,3,12,6,0,
        297,35,1,0,0,0,298,300,7,21,0,0,299,301,5,29,0,0,300,299,1,0,0,0,
        300,301,1,0,0,0,301,302,1,0,0,0,302,304,3,12,6,0,303,305,7,22,0,
        0,304,303,1,0,0,0,304,305,1,0,0,0,305,37,1,0,0,0,306,307,7,4,0,0,
        307,308,5,85,0,0,308,39,1,0,0,0,48,42,46,49,54,58,61,64,77,82,86,
        89,92,97,100,107,114,127,132,135,140,144,148,151,155,160,164,166,
        172,174,177,180,210,217,225,240,246,250,254,258,262,266,270,274,
        285,290,294,300,304
    ]

class SpanishSQLParser ( Parser ):

    grammarFileName = "SpanishSQLParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'>='", "'<='", 
                     "<INVALID>", "'='", "'>'", "'<'", "'('", "')'", "'.'" ]

    symbolicNames = [ "<INVALID>", "MUESTRAME", "MOSTRAR", "LISTA", "LISTAR", 
                      "DAME", "CONSULTA", "CALCULA", "CUENTA", "CUANTOS", 
                      "CUANTAS", "EXPONGA", "TODOS", "TODAS", "EL", "LA", 
                      "LOS", "LAS", "UN", "UNA", "DE", "DEL", "AL", "A", 
                      "EN", "QUE", "DONDE", "CON", "SIN", "POR", "PARA", 
                      "CADA", "Y", "O", "NO", "HAY", "SUS", "MAYOR", "MENOR", 
                      "IGUAL", "DISTINTO", "DIFERENTE", "MAS", "MENOS", 
                      "COMO", "CONTIENE", "EMPIEZA", "TERMINA", "ENTRE", 
                      "ANTES", "DESPUES", "DESDE", "HASTA", "CUYO", "CUYA", 
                      "TIENE", "TIENEN", "TENGAN", "ESTA", "ESTAN", "PERTENECE", 
                      "PERTENECEN", "PROMEDIO", "SUMA", "MINIMO", "MAXIMO", 
                      "CANTIDAD", "ORDEN", "ORDENADO", "ORDENADOS", "ASCENDENTE", 
                      "DESCENDENTE", "PRIMER", "PRIMEROS", "LIMITE", "GE", 
                      "LE", "NE", "EQ", "GT", "LT", "LPAREN", "RPAREN", 
                      "PUNTO", "FECHA", "NUMERO", "CADENA", "ID", "WS", 
                      "PUNTUACION", "ASOCIADO", "ASOCIADOS" ]

    RULE_consulta = 0
    RULE_verboConsulta = 1
    RULE_determinante = 2
    RULE_identificador = 3
    RULE_entidad = 4
    RULE_atributoSimple = 5
    RULE_atributo = 6
    RULE_seleccion = 7
    RULE_limiteInicial = 8
    RULE_proyeccion = 9
    RULE_agregado = 10
    RULE_clausulaDonde = 11
    RULE_clausulaJoin = 12
    RULE_valorNombre = 13
    RULE_condicion = 14
    RULE_operador = 15
    RULE_valor = 16
    RULE_clausulaAgrupacion = 17
    RULE_clausulaOrden = 18
    RULE_clausulaLimite = 19

    ruleNames =  [ "consulta", "verboConsulta", "determinante", "identificador", 
                   "entidad", "atributoSimple", "atributo", "seleccion", 
                   "limiteInicial", "proyeccion", "agregado", "clausulaDonde", 
                   "clausulaJoin", "valorNombre", "condicion", "operador", 
                   "valor", "clausulaAgrupacion", "clausulaOrden", "clausulaLimite" ]

    EOF = Token.EOF
    MUESTRAME=1
    MOSTRAR=2
    LISTA=3
    LISTAR=4
    DAME=5
    CONSULTA=6
    CALCULA=7
    CUENTA=8
    CUANTOS=9
    CUANTAS=10
    EXPONGA=11
    TODOS=12
    TODAS=13
    EL=14
    LA=15
    LOS=16
    LAS=17
    UN=18
    UNA=19
    DE=20
    DEL=21
    AL=22
    A=23
    EN=24
    QUE=25
    DONDE=26
    CON=27
    SIN=28
    POR=29
    PARA=30
    CADA=31
    Y=32
    O=33
    NO=34
    HAY=35
    SUS=36
    MAYOR=37
    MENOR=38
    IGUAL=39
    DISTINTO=40
    DIFERENTE=41
    MAS=42
    MENOS=43
    COMO=44
    CONTIENE=45
    EMPIEZA=46
    TERMINA=47
    ENTRE=48
    ANTES=49
    DESPUES=50
    DESDE=51
    HASTA=52
    CUYO=53
    CUYA=54
    TIENE=55
    TIENEN=56
    TENGAN=57
    ESTA=58
    ESTAN=59
    PERTENECE=60
    PERTENECEN=61
    PROMEDIO=62
    SUMA=63
    MINIMO=64
    MAXIMO=65
    CANTIDAD=66
    ORDEN=67
    ORDENADO=68
    ORDENADOS=69
    ASCENDENTE=70
    DESCENDENTE=71
    PRIMER=72
    PRIMEROS=73
    LIMITE=74
    GE=75
    LE=76
    NE=77
    EQ=78
    GT=79
    LT=80
    LPAREN=81
    RPAREN=82
    PUNTO=83
    FECHA=84
    NUMERO=85
    CADENA=86
    ID=87
    WS=88
    PUNTUACION=89
    ASOCIADO=90
    ASOCIADOS=91

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ConsultaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def verboConsulta(self):
            return self.getTypedRuleContext(SpanishSQLParser.VerboConsultaContext,0)


        def seleccion(self):
            return self.getTypedRuleContext(SpanishSQLParser.SeleccionContext,0)


        def EOF(self):
            return self.getToken(SpanishSQLParser.EOF, 0)

        def HAY(self):
            return self.getToken(SpanishSQLParser.HAY, 0)

        def clausulaDonde(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaDondeContext,0)


        def clausulaJoin(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.ClausulaJoinContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.ClausulaJoinContext,i)


        def clausulaAgrupacion(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaAgrupacionContext,0)


        def clausulaOrden(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaOrdenContext,0)


        def clausulaLimite(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaLimiteContext,0)


        def TODOS(self):
            return self.getToken(SpanishSQLParser.TODOS, 0)

        def TODAS(self):
            return self.getToken(SpanishSQLParser.TODAS, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_consulta

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConsulta" ):
                listener.enterConsulta(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConsulta" ):
                listener.exitConsulta(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConsulta" ):
                return visitor.visitConsulta(self)
            else:
                return visitor.visitChildren(self)




    def consulta(self):

        localctx = SpanishSQLParser.ConsultaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_consulta)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 40
            self.verboConsulta()
            self.state = 42
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==12 or _la==13:
                self.state = 41
                _la = self._input.LA(1)
                if not(_la==12 or _la==13):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 44
            self.seleccion()
            self.state = 46
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==35:
                self.state = 45
                self.match(SpanishSQLParser.HAY)


            self.state = 49
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                self.state = 48
                self.clausulaDonde()


            self.state = 54
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 3458764518252871680) != 0) or ((((_la - 87)) & ~0x3f) == 0 and ((1 << (_la - 87)) & 25) != 0):
                self.state = 51
                self.clausulaJoin()
                self.state = 56
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 58
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 57
                self.clausulaAgrupacion()


            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 67)) & ~0x3f) == 0 and ((1 << (_la - 67)) & 7) != 0):
                self.state = 60
                self.clausulaOrden()


            self.state = 64
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 72)) & ~0x3f) == 0 and ((1 << (_la - 72)) & 7) != 0):
                self.state = 63
                self.clausulaLimite()


            self.state = 66
            self.match(SpanishSQLParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VerboConsultaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MUESTRAME(self):
            return self.getToken(SpanishSQLParser.MUESTRAME, 0)

        def MOSTRAR(self):
            return self.getToken(SpanishSQLParser.MOSTRAR, 0)

        def LISTA(self):
            return self.getToken(SpanishSQLParser.LISTA, 0)

        def LISTAR(self):
            return self.getToken(SpanishSQLParser.LISTAR, 0)

        def DAME(self):
            return self.getToken(SpanishSQLParser.DAME, 0)

        def CONSULTA(self):
            return self.getToken(SpanishSQLParser.CONSULTA, 0)

        def EXPONGA(self):
            return self.getToken(SpanishSQLParser.EXPONGA, 0)

        def CALCULA(self):
            return self.getToken(SpanishSQLParser.CALCULA, 0)

        def CUENTA(self):
            return self.getToken(SpanishSQLParser.CUENTA, 0)

        def CUANTOS(self):
            return self.getToken(SpanishSQLParser.CUANTOS, 0)

        def CUANTAS(self):
            return self.getToken(SpanishSQLParser.CUANTAS, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_verboConsulta

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVerboConsulta" ):
                listener.enterVerboConsulta(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVerboConsulta" ):
                listener.exitVerboConsulta(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerboConsulta" ):
                return visitor.visitVerboConsulta(self)
            else:
                return visitor.visitChildren(self)




    def verboConsulta(self):

        localctx = SpanishSQLParser.VerboConsultaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_verboConsulta)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 4094) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeterminanteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EL(self):
            return self.getToken(SpanishSQLParser.EL, 0)

        def LA(self):
            return self.getToken(SpanishSQLParser.LA, 0)

        def LOS(self):
            return self.getToken(SpanishSQLParser.LOS, 0)

        def LAS(self):
            return self.getToken(SpanishSQLParser.LAS, 0)

        def UN(self):
            return self.getToken(SpanishSQLParser.UN, 0)

        def UNA(self):
            return self.getToken(SpanishSQLParser.UNA, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_determinante

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeterminante" ):
                listener.enterDeterminante(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeterminante" ):
                listener.exitDeterminante(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeterminante" ):
                return visitor.visitDeterminante(self)
            else:
                return visitor.visitChildren(self)




    def determinante(self):

        localctx = SpanishSQLParser.DeterminanteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_determinante)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 70
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1032192) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdentificadorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(SpanishSQLParser.ID, 0)

        def ORDEN(self):
            return self.getToken(SpanishSQLParser.ORDEN, 0)

        def PROMEDIO(self):
            return self.getToken(SpanishSQLParser.PROMEDIO, 0)

        def SUMA(self):
            return self.getToken(SpanishSQLParser.SUMA, 0)

        def MINIMO(self):
            return self.getToken(SpanishSQLParser.MINIMO, 0)

        def MAXIMO(self):
            return self.getToken(SpanishSQLParser.MAXIMO, 0)

        def CANTIDAD(self):
            return self.getToken(SpanishSQLParser.CANTIDAD, 0)

        def LIMITE(self):
            return self.getToken(SpanishSQLParser.LIMITE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_identificador

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentificador" ):
                listener.enterIdentificador(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentificador" ):
                listener.exitIdentificador(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentificador" ):
                return visitor.visitIdentificador(self)
            else:
                return visitor.visitChildren(self)




    def identificador(self):

        localctx = SpanishSQLParser.IdentificadorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_identificador)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 72
            _la = self._input.LA(1)
            if not(((((_la - 62)) & ~0x3f) == 0 and ((1 << (_la - 62)) & 33558591) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntidadContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.IdentificadorContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.IdentificadorContext,i)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_entidad

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntidad" ):
                listener.enterEntidad(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntidad" ):
                listener.exitEntidad(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntidad" ):
                return visitor.visitEntidad(self)
            else:
                return visitor.visitChildren(self)




    def entidad(self):

        localctx = SpanishSQLParser.EntidadContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_entidad)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 74
            self.identificador()
            self.state = 77
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                self.state = 75
                self.match(SpanishSQLParser.DE)
                self.state = 76
                self.identificador()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtributoSimpleContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.IdentificadorContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.IdentificadorContext,i)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_atributoSimple

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtributoSimple" ):
                listener.enterAtributoSimple(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtributoSimple" ):
                listener.exitAtributoSimple(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtributoSimple" ):
                return visitor.visitAtributoSimple(self)
            else:
                return visitor.visitChildren(self)




    def atributoSimple(self):

        localctx = SpanishSQLParser.AtributoSimpleContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_atributoSimple)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self.identificador()
            self.state = 82
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                self.state = 80
                self.match(SpanishSQLParser.DE)
                self.state = 81
                self.identificador()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtributoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def agregado(self):
            return self.getTypedRuleContext(SpanishSQLParser.AgregadoContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_atributo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtributo" ):
                listener.enterAtributo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtributo" ):
                listener.exitAtributo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtributo" ):
                return visitor.visitAtributo(self)
            else:
                return visitor.visitChildren(self)




    def atributo(self):

        localctx = SpanishSQLParser.AtributoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_atributo)
        try:
            self.state = 86
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 84
                self.atributoSimple()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 85
                self.agregado()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SeleccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entidad(self):
            return self.getTypedRuleContext(SpanishSQLParser.EntidadContext,0)


        def determinante(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.DeterminanteContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,i)


        def limiteInicial(self):
            return self.getTypedRuleContext(SpanishSQLParser.LimiteInicialContext,0)


        def proyeccion(self):
            return self.getTypedRuleContext(SpanishSQLParser.ProyeccionContext,0)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_seleccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSeleccion" ):
                listener.enterSeleccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSeleccion" ):
                listener.exitSeleccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSeleccion" ):
                return visitor.visitSeleccion(self)
            else:
                return visitor.visitChildren(self)




    def seleccion(self):

        localctx = SpanishSQLParser.SeleccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_seleccion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 89
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
            if la_ == 1:
                self.state = 88
                self.determinante()


            self.state = 92
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                self.state = 91
                self.limiteInicial()


            self.state = 97
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,12,self._ctx)
            if la_ == 1:
                self.state = 94
                self.proyeccion()
                self.state = 95
                self.match(SpanishSQLParser.DE)


            self.state = 100
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1032192) != 0):
                self.state = 99
                self.determinante()


            self.state = 102
            self.entidad()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LimiteInicialContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def PRIMER(self):
            return self.getToken(SpanishSQLParser.PRIMER, 0)

        def PRIMEROS(self):
            return self.getToken(SpanishSQLParser.PRIMEROS, 0)

        def LIMITE(self):
            return self.getToken(SpanishSQLParser.LIMITE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_limiteInicial

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLimiteInicial" ):
                listener.enterLimiteInicial(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLimiteInicial" ):
                listener.exitLimiteInicial(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLimiteInicial" ):
                return visitor.visitLimiteInicial(self)
            else:
                return visitor.visitChildren(self)




    def limiteInicial(self):

        localctx = SpanishSQLParser.LimiteInicialContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_limiteInicial)
        self._la = 0 # Token type
        try:
            self.state = 107
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [72, 73, 74]:
                self.enterOuterAlt(localctx, 1)
                self.state = 104
                _la = self._input.LA(1)
                if not(((((_la - 72)) & ~0x3f) == 0 and ((1 << (_la - 72)) & 7) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 105
                self.match(SpanishSQLParser.NUMERO)
                pass
            elif token in [85]:
                self.enterOuterAlt(localctx, 2)
                self.state = 106
                self.match(SpanishSQLParser.NUMERO)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProyeccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.AtributoContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,i)


        def Y(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.Y)
            else:
                return self.getToken(SpanishSQLParser.Y, i)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_proyeccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProyeccion" ):
                listener.enterProyeccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProyeccion" ):
                listener.exitProyeccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProyeccion" ):
                return visitor.visitProyeccion(self)
            else:
                return visitor.visitChildren(self)




    def proyeccion(self):

        localctx = SpanishSQLParser.ProyeccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_proyeccion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 109
            self.atributo()
            self.state = 114
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==32:
                self.state = 110
                self.match(SpanishSQLParser.Y)
                self.state = 111
                self.atributo()
                self.state = 116
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AgregadoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def PROMEDIO(self):
            return self.getToken(SpanishSQLParser.PROMEDIO, 0)

        def SUMA(self):
            return self.getToken(SpanishSQLParser.SUMA, 0)

        def MINIMO(self):
            return self.getToken(SpanishSQLParser.MINIMO, 0)

        def MAXIMO(self):
            return self.getToken(SpanishSQLParser.MAXIMO, 0)

        def CANTIDAD(self):
            return self.getToken(SpanishSQLParser.CANTIDAD, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_agregado

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAgregado" ):
                listener.enterAgregado(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAgregado" ):
                listener.exitAgregado(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAgregado" ):
                return visitor.visitAgregado(self)
            else:
                return visitor.visitChildren(self)




    def agregado(self):

        localctx = SpanishSQLParser.AgregadoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_agregado)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 117
            _la = self._input.LA(1)
            if not(((((_la - 62)) & ~0x3f) == 0 and ((1 << (_la - 62)) & 31) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 118
            self.match(SpanishSQLParser.DE)
            self.state = 119
            self.atributoSimple()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaDondeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def condicion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.CondicionContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.CondicionContext,i)


        def DONDE(self):
            return self.getToken(SpanishSQLParser.DONDE, 0)

        def QUE(self):
            return self.getToken(SpanishSQLParser.QUE, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def CUYO(self):
            return self.getToken(SpanishSQLParser.CUYO, 0)

        def CUYA(self):
            return self.getToken(SpanishSQLParser.CUYA, 0)

        def Y(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.Y)
            else:
                return self.getToken(SpanishSQLParser.Y, i)

        def O(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.O)
            else:
                return self.getToken(SpanishSQLParser.O, i)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaDonde

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaDonde" ):
                listener.enterClausulaDonde(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaDonde" ):
                listener.exitClausulaDonde(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaDonde" ):
                return visitor.visitClausulaDonde(self)
            else:
                return visitor.visitChildren(self)




    def clausulaDonde(self):

        localctx = SpanishSQLParser.ClausulaDondeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_clausulaDonde)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 121
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 27021597999104000) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 122
            self.condicion()
            self.state = 127
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,16,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 123
                    _la = self._input.LA(1)
                    if not(_la==32 or _la==33):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 124
                    self.condicion() 
                self.state = 129
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,16,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaJoinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entidad(self):
            return self.getTypedRuleContext(SpanishSQLParser.EntidadContext,0)


        def Y(self):
            return self.getToken(SpanishSQLParser.Y, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def SUS(self):
            return self.getToken(SpanishSQLParser.SUS, 0)

        def determinante(self):
            return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,0)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def DEL(self):
            return self.getToken(SpanishSQLParser.DEL, 0)

        def valorNombre(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorNombreContext,0)


        def PERTENECE(self):
            return self.getToken(SpanishSQLParser.PERTENECE, 0)

        def PERTENECEN(self):
            return self.getToken(SpanishSQLParser.PERTENECEN, 0)

        def ASOCIADO(self):
            return self.getToken(SpanishSQLParser.ASOCIADO, 0)

        def ASOCIADOS(self):
            return self.getToken(SpanishSQLParser.ASOCIADOS, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def ID(self):
            return self.getToken(SpanishSQLParser.ID, 0)

        def POR(self):
            return self.getToken(SpanishSQLParser.POR, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaJoin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaJoin" ):
                listener.enterClausulaJoin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaJoin" ):
                listener.exitClausulaJoin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaJoin" ):
                return visitor.visitClausulaJoin(self)
            else:
                return visitor.visitChildren(self)




    def clausulaJoin(self):

        localctx = SpanishSQLParser.ClausulaJoinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_clausulaJoin)
        self._la = 0 # Token type
        try:
            self.state = 166
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [27, 32]:
                self.enterOuterAlt(localctx, 1)
                self.state = 130
                _la = self._input.LA(1)
                if not(_la==27 or _la==32):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 132
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==36:
                    self.state = 131
                    self.match(SpanishSQLParser.SUS)


                self.state = 135
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1032192) != 0):
                    self.state = 134
                    self.determinante()


                self.state = 137
                self.entidad()
                pass
            elif token in [20, 21]:
                self.enterOuterAlt(localctx, 2)
                self.state = 138
                _la = self._input.LA(1)
                if not(_la==20 or _la==21):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 140
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1032192) != 0):
                    self.state = 139
                    self.determinante()


                self.state = 142
                self.entidad()
                self.state = 144
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,20,self._ctx)
                if la_ == 1:
                    self.state = 143
                    self.valorNombre()


                pass
            elif token in [60, 61, 90, 91]:
                self.enterOuterAlt(localctx, 3)
                self.state = 146
                _la = self._input.LA(1)
                if not(((((_la - 60)) & ~0x3f) == 0 and ((1 << (_la - 60)) & 3221225475) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 148
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==23 or _la==27:
                    self.state = 147
                    _la = self._input.LA(1)
                    if not(_la==23 or _la==27):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                self.state = 151
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1032192) != 0):
                    self.state = 150
                    self.determinante()


                self.state = 153
                self.entidad()
                self.state = 155
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,23,self._ctx)
                if la_ == 1:
                    self.state = 154
                    self.valorNombre()


                pass
            elif token in [87]:
                self.enterOuterAlt(localctx, 4)
                self.state = 157
                self.match(SpanishSQLParser.ID)
                self.state = 158
                self.match(SpanishSQLParser.POR)
                self.state = 160
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1032192) != 0):
                    self.state = 159
                    self.determinante()


                self.state = 162
                self.entidad()
                self.state = 164
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,25,self._ctx)
                if la_ == 1:
                    self.state = 163
                    self.valorNombre()


                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValorNombreContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CADENA(self):
            return self.getToken(SpanishSQLParser.CADENA, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.ID)
            else:
                return self.getToken(SpanishSQLParser.ID, i)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_valorNombre

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValorNombre" ):
                listener.enterValorNombre(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValorNombre" ):
                listener.exitValorNombre(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValorNombre" ):
                return visitor.visitValorNombre(self)
            else:
                return visitor.visitChildren(self)




    def valorNombre(self):

        localctx = SpanishSQLParser.ValorNombreContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_valorNombre)
        try:
            self.state = 174
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [86]:
                self.enterOuterAlt(localctx, 1)
                self.state = 168
                self.match(SpanishSQLParser.CADENA)
                pass
            elif token in [87]:
                self.enterOuterAlt(localctx, 2)
                self.state = 170 
                self._errHandler.sync(self)
                _alt = 1
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt == 1:
                        self.state = 169
                        self.match(SpanishSQLParser.ID)

                    else:
                        raise NoViableAltException(self)
                    self.state = 172 
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,27,self._ctx)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CondicionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributo(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,0)


        def operador(self):
            return self.getTypedRuleContext(SpanishSQLParser.OperadorContext,0)


        def valor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.ValorContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.ValorContext,i)


        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def ENTRE(self):
            return self.getToken(SpanishSQLParser.ENTRE, 0)

        def Y(self):
            return self.getToken(SpanishSQLParser.Y, 0)

        def CONTIENE(self):
            return self.getToken(SpanishSQLParser.CONTIENE, 0)

        def CADENA(self):
            return self.getToken(SpanishSQLParser.CADENA, 0)

        def EMPIEZA(self):
            return self.getToken(SpanishSQLParser.EMPIEZA, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def TERMINA(self):
            return self.getToken(SpanishSQLParser.TERMINA, 0)

        def COMO(self):
            return self.getToken(SpanishSQLParser.COMO, 0)

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def NO(self):
            return self.getToken(SpanishSQLParser.NO, 0)

        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def DESDE(self):
            return self.getToken(SpanishSQLParser.DESDE, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def HASTA(self):
            return self.getToken(SpanishSQLParser.HASTA, 0)

        def TIENE(self):
            return self.getToken(SpanishSQLParser.TIENE, 0)

        def TIENEN(self):
            return self.getToken(SpanishSQLParser.TIENEN, 0)

        def TENGAN(self):
            return self.getToken(SpanishSQLParser.TENGAN, 0)

        def HAY(self):
            return self.getToken(SpanishSQLParser.HAY, 0)

        def ID(self):
            return self.getToken(SpanishSQLParser.ID, 0)

        def QUE(self):
            return self.getToken(SpanishSQLParser.QUE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_condicion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondicion" ):
                listener.enterCondicion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondicion" ):
                listener.exitCondicion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicion" ):
                return visitor.visitCondicion(self)
            else:
                return visitor.visitChildren(self)




    def condicion(self):

        localctx = SpanishSQLParser.CondicionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_condicion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 177
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==34:
                self.state = 176
                self.match(SpanishSQLParser.NO)


            self.state = 180
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,30,self._ctx)
            if la_ == 1:
                self.state = 179
                _la = self._input.LA(1)
                if not(((((_la - 35)) & ~0x3f) == 0 and ((1 << (_la - 35)) & 4503599634710529) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 240
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,34,self._ctx)
            if la_ == 1:
                self.state = 182
                self.atributo()
                self.state = 183
                self.operador()
                self.state = 184
                self.valor()
                pass

            elif la_ == 2:
                self.state = 186
                self.operador()
                self.state = 187
                self.valor()
                self.state = 188
                self.atributoSimple()
                pass

            elif la_ == 3:
                self.state = 190
                self.atributo()
                self.state = 191
                self.match(SpanishSQLParser.ENTRE)
                self.state = 192
                self.valor()
                self.state = 193
                self.match(SpanishSQLParser.Y)
                self.state = 194
                self.valor()
                pass

            elif la_ == 4:
                self.state = 196
                self.match(SpanishSQLParser.ENTRE)
                self.state = 197
                self.valor()
                self.state = 198
                self.match(SpanishSQLParser.Y)
                self.state = 199
                self.valor()
                self.state = 200
                self.atributoSimple()
                pass

            elif la_ == 5:
                self.state = 202
                self.atributo()
                self.state = 203
                _la = self._input.LA(1)
                if not(_la==20 or _la==51):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 204
                self.valor()
                self.state = 205
                _la = self._input.LA(1)
                if not(_la==23 or _la==52):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 206
                self.valor()
                pass

            elif la_ == 6:
                self.state = 208
                self.atributoSimple()
                self.state = 210
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==25:
                    self.state = 209
                    self.match(SpanishSQLParser.QUE)


                self.state = 212
                self.match(SpanishSQLParser.CONTIENE)
                self.state = 213
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 7:
                self.state = 215
                self.atributoSimple()
                self.state = 217
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==25:
                    self.state = 216
                    self.match(SpanishSQLParser.QUE)


                self.state = 219
                self.match(SpanishSQLParser.EMPIEZA)
                self.state = 220
                self.match(SpanishSQLParser.CON)
                self.state = 221
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 8:
                self.state = 223
                self.atributoSimple()
                self.state = 225
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==25:
                    self.state = 224
                    self.match(SpanishSQLParser.QUE)


                self.state = 227
                self.match(SpanishSQLParser.TERMINA)
                self.state = 228
                self.match(SpanishSQLParser.CON)
                self.state = 229
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 9:
                self.state = 231
                self.atributoSimple()
                self.state = 232
                self.match(SpanishSQLParser.COMO)
                self.state = 233
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 10:
                self.state = 235
                self.match(SpanishSQLParser.NUMERO)
                self.state = 236
                self.atributoSimple()
                pass

            elif la_ == 11:
                self.state = 237
                self.atributoSimple()
                self.state = 238
                self.match(SpanishSQLParser.NUMERO)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperadorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def O(self):
            return self.getToken(SpanishSQLParser.O, 0)

        def IGUAL(self):
            return self.getToken(SpanishSQLParser.IGUAL, 0)

        def MAYOR(self):
            return self.getToken(SpanishSQLParser.MAYOR, 0)

        def MENOR(self):
            return self.getToken(SpanishSQLParser.MENOR, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def QUE(self):
            return self.getToken(SpanishSQLParser.QUE, 0)

        def MAS(self):
            return self.getToken(SpanishSQLParser.MAS, 0)

        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def MENOS(self):
            return self.getToken(SpanishSQLParser.MENOS, 0)

        def DISTINTO(self):
            return self.getToken(SpanishSQLParser.DISTINTO, 0)

        def DIFERENTE(self):
            return self.getToken(SpanishSQLParser.DIFERENTE, 0)

        def ANTES(self):
            return self.getToken(SpanishSQLParser.ANTES, 0)

        def DESPUES(self):
            return self.getToken(SpanishSQLParser.DESPUES, 0)

        def DESDE(self):
            return self.getToken(SpanishSQLParser.DESDE, 0)

        def HASTA(self):
            return self.getToken(SpanishSQLParser.HASTA, 0)

        def EN(self):
            return self.getToken(SpanishSQLParser.EN, 0)

        def GE(self):
            return self.getToken(SpanishSQLParser.GE, 0)

        def LE(self):
            return self.getToken(SpanishSQLParser.LE, 0)

        def NE(self):
            return self.getToken(SpanishSQLParser.NE, 0)

        def EQ(self):
            return self.getToken(SpanishSQLParser.EQ, 0)

        def GT(self):
            return self.getToken(SpanishSQLParser.GT, 0)

        def LT(self):
            return self.getToken(SpanishSQLParser.LT, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_operador

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOperador" ):
                listener.enterOperador(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOperador" ):
                listener.exitOperador(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperador" ):
                return visitor.visitOperador(self)
            else:
                return visitor.visitChildren(self)




    def operador(self):

        localctx = SpanishSQLParser.OperadorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_operador)
        self._la = 0 # Token type
        try:
            self.state = 285
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,43,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 242
                _la = self._input.LA(1)
                if not(_la==37 or _la==38):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 243
                self.match(SpanishSQLParser.O)
                self.state = 244
                self.match(SpanishSQLParser.IGUAL)
                self.state = 246
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==23 or _la==25:
                    self.state = 245
                    _la = self._input.LA(1)
                    if not(_la==23 or _la==25):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 248
                self.match(SpanishSQLParser.MAYOR)
                self.state = 250
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==23 or _la==25:
                    self.state = 249
                    _la = self._input.LA(1)
                    if not(_la==23 or _la==25):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 252
                self.match(SpanishSQLParser.MENOR)
                self.state = 254
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==23 or _la==25:
                    self.state = 253
                    _la = self._input.LA(1)
                    if not(_la==23 or _la==25):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 256
                self.match(SpanishSQLParser.MAS)
                self.state = 258
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==20 or _la==25:
                    self.state = 257
                    _la = self._input.LA(1)
                    if not(_la==20 or _la==25):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 260
                self.match(SpanishSQLParser.MENOS)
                self.state = 262
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==20 or _la==25:
                    self.state = 261
                    _la = self._input.LA(1)
                    if not(_la==20 or _la==25):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 264
                self.match(SpanishSQLParser.IGUAL)
                self.state = 266
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==23:
                    self.state = 265
                    self.match(SpanishSQLParser.A)


                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 268
                _la = self._input.LA(1)
                if not(_la==40 or _la==41):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 270
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==20 or _la==23:
                    self.state = 269
                    _la = self._input.LA(1)
                    if not(_la==20 or _la==23):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 272
                _la = self._input.LA(1)
                if not(_la==49 or _la==50):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 274
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==20:
                    self.state = 273
                    self.match(SpanishSQLParser.DE)


                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 276
                self.match(SpanishSQLParser.DESDE)
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 277
                self.match(SpanishSQLParser.HASTA)
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 278
                self.match(SpanishSQLParser.EN)
                pass

            elif la_ == 12:
                self.enterOuterAlt(localctx, 12)
                self.state = 279
                self.match(SpanishSQLParser.GE)
                pass

            elif la_ == 13:
                self.enterOuterAlt(localctx, 13)
                self.state = 280
                self.match(SpanishSQLParser.LE)
                pass

            elif la_ == 14:
                self.enterOuterAlt(localctx, 14)
                self.state = 281
                self.match(SpanishSQLParser.NE)
                pass

            elif la_ == 15:
                self.enterOuterAlt(localctx, 15)
                self.state = 282
                self.match(SpanishSQLParser.EQ)
                pass

            elif la_ == 16:
                self.enterOuterAlt(localctx, 16)
                self.state = 283
                self.match(SpanishSQLParser.GT)
                pass

            elif la_ == 17:
                self.enterOuterAlt(localctx, 17)
                self.state = 284
                self.match(SpanishSQLParser.LT)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def CADENA(self):
            return self.getToken(SpanishSQLParser.CADENA, 0)

        def identificador(self):
            return self.getTypedRuleContext(SpanishSQLParser.IdentificadorContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_valor

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValor" ):
                listener.enterValor(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValor" ):
                listener.exitValor(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValor" ):
                return visitor.visitValor(self)
            else:
                return visitor.visitChildren(self)




    def valor(self):

        localctx = SpanishSQLParser.ValorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_valor)
        try:
            self.state = 290
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [85]:
                self.enterOuterAlt(localctx, 1)
                self.state = 287
                self.match(SpanishSQLParser.NUMERO)
                pass
            elif token in [86]:
                self.enterOuterAlt(localctx, 2)
                self.state = 288
                self.match(SpanishSQLParser.CADENA)
                pass
            elif token in [62, 63, 64, 65, 66, 67, 74, 87]:
                self.enterOuterAlt(localctx, 3)
                self.state = 289
                self.identificador()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaAgrupacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def POR(self):
            return self.getToken(SpanishSQLParser.POR, 0)

        def atributo(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,0)


        def determinante(self):
            return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaAgrupacion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaAgrupacion" ):
                listener.enterClausulaAgrupacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaAgrupacion" ):
                listener.exitClausulaAgrupacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaAgrupacion" ):
                return visitor.visitClausulaAgrupacion(self)
            else:
                return visitor.visitChildren(self)




    def clausulaAgrupacion(self):

        localctx = SpanishSQLParser.ClausulaAgrupacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_clausulaAgrupacion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 292
            self.match(SpanishSQLParser.POR)
            self.state = 294
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1032192) != 0):
                self.state = 293
                self.determinante()


            self.state = 296
            self.atributo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaOrdenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributo(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,0)


        def ORDEN(self):
            return self.getToken(SpanishSQLParser.ORDEN, 0)

        def ORDENADO(self):
            return self.getToken(SpanishSQLParser.ORDENADO, 0)

        def ORDENADOS(self):
            return self.getToken(SpanishSQLParser.ORDENADOS, 0)

        def POR(self):
            return self.getToken(SpanishSQLParser.POR, 0)

        def ASCENDENTE(self):
            return self.getToken(SpanishSQLParser.ASCENDENTE, 0)

        def DESCENDENTE(self):
            return self.getToken(SpanishSQLParser.DESCENDENTE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaOrden

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaOrden" ):
                listener.enterClausulaOrden(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaOrden" ):
                listener.exitClausulaOrden(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaOrden" ):
                return visitor.visitClausulaOrden(self)
            else:
                return visitor.visitChildren(self)




    def clausulaOrden(self):

        localctx = SpanishSQLParser.ClausulaOrdenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_clausulaOrden)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 298
            _la = self._input.LA(1)
            if not(((((_la - 67)) & ~0x3f) == 0 and ((1 << (_la - 67)) & 7) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 300
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==29:
                self.state = 299
                self.match(SpanishSQLParser.POR)


            self.state = 302
            self.atributo()
            self.state = 304
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==70 or _la==71:
                self.state = 303
                _la = self._input.LA(1)
                if not(_la==70 or _la==71):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaLimiteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def LIMITE(self):
            return self.getToken(SpanishSQLParser.LIMITE, 0)

        def PRIMER(self):
            return self.getToken(SpanishSQLParser.PRIMER, 0)

        def PRIMEROS(self):
            return self.getToken(SpanishSQLParser.PRIMEROS, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaLimite

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaLimite" ):
                listener.enterClausulaLimite(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaLimite" ):
                listener.exitClausulaLimite(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaLimite" ):
                return visitor.visitClausulaLimite(self)
            else:
                return visitor.visitChildren(self)




    def clausulaLimite(self):

        localctx = SpanishSQLParser.ClausulaLimiteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_clausulaLimite)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 306
            _la = self._input.LA(1)
            if not(((((_la - 72)) & ~0x3f) == 0 and ((1 << (_la - 72)) & 7) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 307
            self.match(SpanishSQLParser.NUMERO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx






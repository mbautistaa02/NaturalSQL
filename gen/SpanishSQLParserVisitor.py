# Generated from /Users/luisa/Documents/UNAL/lenguajes/11/NaturalSQL/grammar/SpanishSQLParser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .SpanishSQLParser import SpanishSQLParser
else:
    from SpanishSQLParser import SpanishSQLParser

# This class defines a complete generic visitor for a parse tree produced by SpanishSQLParser.

class SpanishSQLParserVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by SpanishSQLParser#consulta.
    def visitConsulta(self, ctx:SpanishSQLParser.ConsultaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#consultaSelect.
    def visitConsultaSelect(self, ctx:SpanishSQLParser.ConsultaSelectContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#consultaInsert.
    def visitConsultaInsert(self, ctx:SpanishSQLParser.ConsultaInsertContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#consultaUpdate.
    def visitConsultaUpdate(self, ctx:SpanishSQLParser.ConsultaUpdateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#consultaDelete.
    def visitConsultaDelete(self, ctx:SpanishSQLParser.ConsultaDeleteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#asignacionNatural.
    def visitAsignacionNatural(self, ctx:SpanishSQLParser.AsignacionNaturalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#datoNatural.
    def visitDatoNatural(self, ctx:SpanishSQLParser.DatoNaturalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#asignacion.
    def visitAsignacion(self, ctx:SpanishSQLParser.AsignacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#verboConsulta.
    def visitVerboConsulta(self, ctx:SpanishSQLParser.VerboConsultaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#determinante.
    def visitDeterminante(self, ctx:SpanishSQLParser.DeterminanteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#identificador.
    def visitIdentificador(self, ctx:SpanishSQLParser.IdentificadorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#entidad.
    def visitEntidad(self, ctx:SpanishSQLParser.EntidadContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#atributoSimple.
    def visitAtributoSimple(self, ctx:SpanishSQLParser.AtributoSimpleContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#atributo.
    def visitAtributo(self, ctx:SpanishSQLParser.AtributoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#seleccion.
    def visitSeleccion(self, ctx:SpanishSQLParser.SeleccionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#limiteInicial.
    def visitLimiteInicial(self, ctx:SpanishSQLParser.LimiteInicialContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#proyeccion.
    def visitProyeccion(self, ctx:SpanishSQLParser.ProyeccionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#agregado.
    def visitAgregado(self, ctx:SpanishSQLParser.AgregadoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#clausulaDonde.
    def visitClausulaDonde(self, ctx:SpanishSQLParser.ClausulaDondeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#clausulaJoin.
    def visitClausulaJoin(self, ctx:SpanishSQLParser.ClausulaJoinContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#valorNombre.
    def visitValorNombre(self, ctx:SpanishSQLParser.ValorNombreContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#condicion.
    def visitCondicion(self, ctx:SpanishSQLParser.CondicionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#operador.
    def visitOperador(self, ctx:SpanishSQLParser.OperadorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#valor.
    def visitValor(self, ctx:SpanishSQLParser.ValorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#clausulaAgrupacion.
    def visitClausulaAgrupacion(self, ctx:SpanishSQLParser.ClausulaAgrupacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#clausulaOrden.
    def visitClausulaOrden(self, ctx:SpanishSQLParser.ClausulaOrdenContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SpanishSQLParser#clausulaLimite.
    def visitClausulaLimite(self, ctx:SpanishSQLParser.ClausulaLimiteContext):
        return self.visitChildren(ctx)



del SpanishSQLParser
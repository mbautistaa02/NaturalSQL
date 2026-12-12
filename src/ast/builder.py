import unicodedata
from typing import Any

from gen.SpanishSQLParserVisitor import SpanishSQLParserVisitor
from gen.SpanishSQLParser import SpanishSQLParser
from src.ast.nodes import (
    Attribute,
    Aggregate,
    Condition,
    OrderBy,
    Relation,
    Selection,
    Query,
)

AGGREGATE_FUNCTIONS = {
    "promedio": "AVG",
    "suma": "SUM",
    "minimo": "MIN",
    "maximo": "MAX",
    "cantidad": "COUNT",
}

COUNT_VERBS = {"cuenta", "cuantos", "cuantas"}


class ASTBuilder(SpanishSQLParserVisitor):
    def visitConsulta(self, ctx: SpanishSQLParser.ConsultaContext) -> Query:
        verb = ctx.verboConsulta().getText().upper()
        selection : Selection = self.visit(ctx.seleccion())

        is_count = self._normalize(verb) in COUNT_VERBS
        is_distinct = False
        query = Query(
            verb=verb,
            entity=selection.entity,
            projection=selection.projection,
            limit=selection.limit,
            count=is_count,
            distinct=is_distinct,
        )

        if ctx.clausulaDonde():
            query.conditions = self.visit(ctx.clausulaDonde())

        for rel_ctx in ctx.clausulaJoin():
            rel: Relation = self.visit(rel_ctx)
            if rel.kind == "JOIN":
                query.joins.append(rel)
            elif (
                rel.kind == "OF"
                and query.relations
                and query.relations[-1].kind == "TAUGHT_BY"
            ):
                query.relations[-1].qualifier_entity = rel.entity
                query.relations[-1].qualifier_value = rel.qualifier_value
            else:
                query.relations.append(rel)

        if ctx.clausulaAgrupacion():
            query.group_by = self.visit(ctx.clausulaAgrupacion())

        if ctx.clausulaOrden():
            query.order = self.visit(ctx.clausulaOrden())

        if ctx.clausulaLimite():
            query.limit = int(ctx.clausulaLimite().NUMERO().getText())

        return query

    def visitSeleccion(self, ctx: SpanishSQLParser.SeleccionContext) -> Selection:
        entity = self._entity_name(ctx.entidad())
        limit = None
        if ctx.limiteInicial():
            limit = int(ctx.limiteInicial().NUMERO().getText())

        projection = []
        if ctx.proyeccion():
            projection = self.visit(ctx.proyeccion())

        return Selection(entity=entity, limit=limit, projection=projection)

    def visitProyeccion(self, ctx: SpanishSQLParser.ProyeccionContext) -> list:
        return [self.visit(attr_ctx) for attr_ctx in ctx.atributo()]

    def visitAtributo(self, ctx: SpanishSQLParser.AtributoContext):
        if ctx.agregado():
            return self.visit(ctx.agregado())

        simple = ctx.atributoSimple()
        identifiers = simple.identificador()
        if len(identifiers) > 1:
            function = AGGREGATE_FUNCTIONS.get(self._normalize(identifiers[0].getText()))
            if function:
                return Aggregate(
                    function=function,
                    attribute=Attribute(name=identifiers[1].getText()),
                )

        return Attribute(name=self._simple_name(simple))

    def visitAgregado(self, ctx: SpanishSQLParser.AgregadoContext) -> Aggregate:
        function = AGGREGATE_FUNCTIONS[self._normalize(ctx.getChild(0).getText())]
        attr = Attribute(name=self._simple_name(ctx.atributoSimple()))
        return Aggregate(function=function, attribute=attr)

    def visitClausulaDonde(self, ctx: SpanishSQLParser.ClausulaDondeContext) -> list[Condition]:
        return [self.visit(cond) for cond in ctx.condicion()]

    def visitCondicion(self, ctx: SpanishSQLParser.CondicionContext) -> Condition:
        negated = bool(ctx.NO())

        if ctx.operador() and ctx.atributo() and ctx.valor():
            attr = self._extract_attribute(ctx.atributo())
            op = self._operator(ctx.operador())
            val = self._parse_valor(ctx.valor(0))
            return Condition(attribute=attr, operator=op, value=val, negated=negated)

        if ctx.operador() and ctx.valor() and ctx.atributoSimple():
            attr = Attribute(name=self._simple_name(ctx.atributoSimple()))
            op = self._operator(ctx.operador())
            val = self._parse_valor(ctx.valor(0))
            return Condition(attribute=attr, operator=op, value=val, negated=negated)

        if ctx.ENTRE() or ctx.DESDE() or (ctx.DE() and ctx.A()):
            valores = ctx.valor()
            if len(valores) >= 2:
                val1 = self._parse_valor(valores[0])
                val2 = self._parse_valor(valores[1])
                if ctx.atributo():
                    attr = self._extract_attribute(ctx.atributo())
                else:
                    attr = Attribute(name=self._simple_name(ctx.atributoSimple()))
                return Condition(
                    attribute=attr,
                    operator="BETWEEN",
                    value=val1,
                    value2=val2,
                    negated=negated,
                )

        if ctx.CADENA():
            attr = Attribute(name=self._simple_name(ctx.atributoSimple()))
            raw_str = ctx.CADENA().getText().strip("'\"")
            if ctx.CONTIENE():
                op, val = "LIKE", f"%{raw_str}%"
            elif ctx.EMPIEZA():
                op, val = "LIKE", f"{raw_str}%"
            elif ctx.TERMINA():
                op, val = "LIKE", f"%{raw_str}"
            else:
                op, val = "LIKE", raw_str
            return Condition(attribute=attr, operator=op, value=val, negated=negated)

        if ctx.NUMERO() and ctx.atributoSimple():
            attr = Attribute(name=self._simple_name(ctx.atributoSimple()))
            val = self._parse_number(ctx.NUMERO().getText())
            return Condition(attribute=attr, operator="=", value=val, negated=negated)

        raise ValueError(f"Condición no soportada: {ctx.getText()}")

    def visitClausulaJoin(self, ctx: SpanishSQLParser.ClausulaJoinContext) -> Relation:
        entity, extra = self._entity_parts(ctx.entidad())
        q_val = ctx.valorNombre().getText().strip("'\"") if ctx.valorNombre() else None
        if extra and q_val:
            q_val = f"{extra} {q_val}"
        elif extra:
            q_val = extra

        if ctx.CON() or ctx.Y():
            return Relation(kind="JOIN", entity=entity)
        if ctx.POR() and ctx.ID():
            return Relation(kind="TAUGHT_BY", entity=entity, qualifier_value=q_val)
        if ctx.PERTENECE() or ctx.PERTENECEN() or ctx.ASOCIADO() or ctx.ASOCIADOS():
            return Relation(kind="BELONGS_TO", entity=entity, qualifier_value=q_val)
        return Relation(kind="OF", entity=entity, qualifier_value=q_val)

    def visitClausulaAgrupacion(self, ctx: SpanishSQLParser.ClausulaAgrupacionContext) -> Attribute:
        return self._extract_attribute(ctx.atributo())

    def visitClausulaOrden(self, ctx: SpanishSQLParser.ClausulaOrdenContext) -> OrderBy:
        attr = self._extract_attribute(ctx.atributo())
        direction = "DESC" if ctx.DESCENDENTE() else "ASC"
        return OrderBy(attribute=attr, direction=direction)

    # helpers
    def _extract_attribute(self, attr_ctx: SpanishSQLParser.AtributoContext) -> Attribute:
        if attr_ctx.agregado():
            aggregate = self.visit(attr_ctx.agregado())
            return Attribute(name=aggregate.attribute.name)
        return Attribute(name=self._simple_name(attr_ctx.atributoSimple()))

    def _entity_name(self, ctx: SpanishSQLParser.EntidadContext) -> str:
        return self._entity_parts(ctx)[0]

    def _entity_parts(self, ctx: SpanishSQLParser.EntidadContext):
        identifiers = ctx.identificador()
        if not identifiers:
            return ctx.getText(), None
        entity = identifiers[0].getText()
        extra = " ".join(identifier.getText() for identifier in identifiers[1:]) or None
        return entity, extra

    def _simple_name(self, ctx: SpanishSQLParser.AtributoSimpleContext) -> str:
        identifiers = ctx.identificador()
        if not identifiers:
            return ctx.getText()
        return identifiers[0].getText()

    def _normalize(self, text: str) -> str:
        decomposed = unicodedata.normalize("NFKD", text)
        ascii_text = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
        return ascii_text.lower().strip()

    def _operator(self, ctx: SpanishSQLParser.OperadorContext) -> str:
        if ctx.GE() or (ctx.MAYOR() and ctx.IGUAL()) or (ctx.MAS() and ctx.IGUAL()):
            return ">="
        if ctx.LE() or (ctx.MENOR() and ctx.IGUAL()):
            return "<="
        if ctx.NE() or ctx.DISTINTO() or ctx.DIFERENTE():
            return "!="
        if ctx.GT() or ctx.MAYOR() or ctx.MAS() or ctx.DESPUES():
            return ">"
        if ctx.LT() or ctx.MENOR() or ctx.MENOS() or ctx.ANTES():
            return "<"
        if ctx.DESDE():
            return ">="
        if ctx.HASTA():
            return "<="
        if ctx.EQ() or ctx.IGUAL() or ctx.EN():
            return "="
        raise ValueError(f"Operador no soportado: {ctx.getText()}")

    def _parse_valor(self, val_ctx: SpanishSQLParser.ValorContext) -> Any:
        if val_ctx.NUMERO():
            return self._parse_number(val_ctx.NUMERO().getText())
        if val_ctx.CADENA():
            return val_ctx.CADENA().getText().strip("'\"")
        return val_ctx.getText()

    def _parse_number(self, text: str) -> int | float:
        return float(text) if "." in text else int(text)

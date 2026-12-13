from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class Attribute:
    name: str

@dataclass
class Aggregate:
    function: str
    attribute: Attribute

@dataclass
class Condition:
    attribute: Attribute
    operator: str
    value: Any
    value2: Any = None
    negated: bool = False
    logical_operator: str = "AND"

@dataclass
class OrderBy:
    attribute: Attribute
    direction: str = "ASC"


@dataclass
class Relation:
    kind: str
    entity: str
    qualifier_entity: Optional[str] = None
    qualifier_value: Optional[str] = None


@dataclass
class Selection:
    entity: str
    projection: list = field(default_factory=list)
    limit: Optional[int] = None


@dataclass
class Query:
    verb: str
    entity: str
    projection: list = field(default_factory=list)
    conditions: list = field(default_factory=list)
    relations: list = field(default_factory=list)
    joins: list = field(default_factory=list)
    group_by: Optional[Attribute] = None
    order: Optional[OrderBy] = None
    limit: Optional[int] = None
    count: bool = False
    distinct: bool = False


@dataclass
class Mutation:
    operation: str
    entity: str
    assignments: list = field(default_factory=list)
    conditions: list = field(default_factory=list)

"""Exports a domain model to PlantUML."""

import re

from ..domain.model import DomainClass, DomainModel, Relationship, RelationshipType

_ARROWS = {
    RelationshipType.ASSOCIATION: "--",
    RelationshipType.AGGREGATION: "o--",
    RelationshipType.COMPOSITION: "*--",
    RelationshipType.INHERITANCE: "--|>",
    RelationshipType.DEPENDENCY: "..>",
}


def to_plantuml(model: DomainModel) -> str:
    classes = [_class_block(item) for item in model.classes]
    relationships = [_relationship_line(item.name, rel) for item in model.classes for rel in item.relationships]
    return "\n".join(["@startuml", *classes, *relationships, "@enduml"])


def _identifier(name: str) -> str:
    return re.sub(r"\W+", "_", name)


def _class_block(domain_class: DomainClass) -> str:
    attributes = "\n".join(f"  {item.name}: {item.type}" for item in domain_class.attributes)
    return f"class {_identifier(domain_class.name)} {{\n{attributes}\n}}"


def _relationship_line(source: str, relationship: Relationship) -> str:
    left, arrow, right = _identifier(source), _ARROWS[relationship.type], _identifier(relationship.target)
    if relationship.type in {RelationshipType.INHERITANCE, RelationshipType.DEPENDENCY}:
        return f"{left} {arrow} {right}"
    return f'{left} "{relationship.source_multiplicity}" {arrow} "{relationship.target_multiplicity}" {right}'

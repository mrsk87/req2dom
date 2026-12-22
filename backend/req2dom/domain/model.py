"""The domain model: the only format shared by extractors, exporters and the API."""

from enum import StrEnum

from pydantic import BaseModel, Field


class RelationshipType(StrEnum):
    ASSOCIATION = "association"
    AGGREGATION = "aggregation"
    COMPOSITION = "composition"
    INHERITANCE = "inheritance"
    DEPENDENCY = "dependency"


class Attribute(BaseModel):
    name: str = Field(min_length=1)
    type: str = "String"


class Relationship(BaseModel):
    target: str = Field(min_length=1)
    type: RelationshipType = RelationshipType.ASSOCIATION
    source_multiplicity: str = "1"
    target_multiplicity: str = "*"


class DomainClass(BaseModel):
    name: str = Field(min_length=1)
    attributes: list[Attribute] = []
    relationships: list[Relationship] = []


class DomainModel(BaseModel):
    classes: list[DomainClass] = []

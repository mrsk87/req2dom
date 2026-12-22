from ...domain.model import Attribute, DomainClass, DomainModel
from ..text import remove_requirement_codes
from .attributes import find_attributes
from .classes import find_class_names
from .document import Parser
from .relationships import find_relationships

_FALLBACK_ATTRIBUTES = [Attribute(name="nome")]


class NlpExtractor:
    """The same rules for every NLP library: only the parser changes."""

    def __init__(self, parser: Parser) -> None:
        self._parser = parser

    def extract(self, requirements: str) -> DomainModel:
        document = self._parser.parse(remove_requirement_codes(requirements))
        class_names = find_class_names(document)
        attributes = find_attributes(document, set(class_names))
        relationships = find_relationships(document, class_names)
        return DomainModel(
            classes=[
                DomainClass(
                    name=name,
                    attributes=attributes.get(key, _FALLBACK_ATTRIBUTES),
                    relationships=relationships.get(key, []),
                )
                for key, name in class_names.items()
            ]
        )

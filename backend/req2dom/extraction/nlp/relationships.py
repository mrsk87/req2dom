"""Finds relationships: "O cliente faz encomendas" -> cliente -> encomenda."""

from collections import defaultdict
from collections.abc import Iterator

from ...domain.model import Relationship, RelationshipType
from .document import Document, Sentence, Token
from .vocabulary import VERB_RELATIONSHIPS

_SUBJECT = ("nsubj", "nsubj:pass")
_OBJECT = ("obj", "iobj", "obl", "obl:agent", "nmod")
_LINKED_VERB = {"xcomp", "conj", "ccomp"}


def find_relationships(document: Document, class_names: dict[str, str]) -> dict[str, list[Relationship]]:
    relationships: defaultdict[str, list[Relationship]] = defaultdict(list)
    for sentence in document:
        for source, target, kind in _find_in_sentence(sentence, set(class_names)):
            relationships[source].append(Relationship(target=class_names[target], type=kind))
    return dict(relationships)


def _find_in_sentence(sentence: Sentence, class_keys: set[str]) -> Iterator[tuple[str, str, RelationshipType]]:
    for verb in (token for token in sentence.tokens if token.pos == "VERB"):
        kind = _relationship_type(verb)
        sources = [token.key for token in find_subjects(sentence, verb) if token.key in class_keys]
        targets = [token.key for token in _objects(sentence, verb) if token.key in class_keys]
        yield from ((source, target, kind) for source in sources for target in targets if source != target)


def _relationship_type(verb: Token) -> RelationshipType:
    known = (VERB_RELATIONSHIPS.get(word) for word in (verb.key, verb.form))
    return next((kind for kind in known if kind), RelationshipType.ASSOCIATION)


def find_subjects(sentence: Sentence, verb: Token) -> list[Token]:
    """In "o cliente pode criar e apagar listas", the second verb shares the subject of the first."""
    for current in [verb, *sentence.ancestors(verb)]:
        subjects = _with_conjunctions(sentence, list(sentence.children(current, *_SUBJECT)))
        if subjects or current.dep not in _LINKED_VERB:
            return subjects
    return []


def _objects(sentence: Sentence, verb: Token) -> list[Token]:
    direct = list(sentence.children(verb, *_OBJECT))
    nested = [child for token in direct for child in sentence.children(token, "nmod")]
    return _with_conjunctions(sentence, [*direct, *nested])


def _with_conjunctions(sentence: Sentence, tokens: list[Token]) -> list[Token]:
    """Add the "encomendas" of "produtos e encomendas"."""
    return [*tokens, *(child for token in tokens for child in sentence.children(token, "conj"))]

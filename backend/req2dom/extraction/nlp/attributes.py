"""Finds attributes mentioned in the text and the class they belong to."""

from collections import defaultdict

from ...domain.model import Attribute
from .document import Document, Sentence, Token
from .relationships import find_subjects
from .vocabulary import ATTRIBUTE_TYPES, OWNERSHIP_VERBS


def find_attributes(document: Document, class_keys: set[str]) -> dict[str, list[Attribute]]:
    """ "Cada produto tem um nome e um preço" -> {"produto": [nome, preco]}"""
    attributes: defaultdict[str, list[Attribute]] = defaultdict(list)
    for sentence in document:
        for token in sentence.tokens:
            name = _attribute_name(token)
            owner = _find_owner(sentence, token, class_keys) if name else None
            if name and owner:
                attributes[owner].append(Attribute(name=name, type=ATTRIBUTE_TYPES[name]))
    return dict(attributes)


def _attribute_name(token: Token) -> str | None:
    if token.pos == "VERB":
        return None
    return next((name for name in (token.key, token.form) if name in ATTRIBUTE_TYPES), None)


def _find_owner(sentence: Sentence, attribute: Token, class_keys: set[str]) -> str | None:
    for ancestor in sentence.ancestors(attribute):
        if ancestor.key in class_keys:
            return ancestor.key
        if {ancestor.key, ancestor.form} & OWNERSHIP_VERBS:
            subject = next((item for item in find_subjects(sentence, ancestor) if item.key in class_keys), None)
            return subject.key if subject else _previous_class(sentence, attribute, class_keys)
    return _previous_class(sentence, attribute, class_keys)


def _previous_class(sentence: Sentence, attribute: Token, class_keys: set[str]) -> str | None:
    previous = (item.key for item in reversed(sentence.tokens) if item.index < attribute.index)
    return next((key for key in previous if key in class_keys), None)

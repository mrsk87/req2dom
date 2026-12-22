"""Finds the nouns that are likely to be classes."""

from collections import defaultdict

from .document import Document, Token
from .vocabulary import ATTRIBUTE_TYPES, IGNORED_NOUNS

MAX_CLASSES = 8

_DEFAULT_WEIGHT = 1
_WEIGHT_BY_RELATION = {"nsubj": 4, "nsubj:pass": 4, "obj": 3, "iobj": 3, "ROOT": 3, "root": 3, "obl": 2}


def is_candidate(token: Token) -> bool:
    return (
        token.pos in {"NOUN", "PROPN"}
        and len(token.text) > 2
        and token.text.isalpha()
        and token.key not in IGNORED_NOUNS
        and token.key not in ATTRIBUTE_TYPES
        and token.form not in ATTRIBUTE_TYPES
    )


def find_class_names(document: Document) -> dict[str, str]:
    """Return {normalized lemma: class name}, the most relevant first."""
    scores: defaultdict[str, int] = defaultdict(int)
    names: dict[str, str] = {}
    for sentence in document:
        for token in filter(is_candidate, sentence.tokens):
            scores[token.key] += _WEIGHT_BY_RELATION.get(token.dep, _DEFAULT_WEIGHT)
            names.setdefault(token.key, token.lemma.capitalize())

    most_relevant = sorted(scores, key=lambda key: scores[key], reverse=True)[:MAX_CLASSES]
    return {key: names[key] for key in most_relevant}

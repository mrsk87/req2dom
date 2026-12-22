"""A parsed text that does not depend on the NLP library that produced it."""

import unicodedata
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Protocol


def normalize(word: str) -> str:
    """Lowercase and without accents: "Preço" -> "preco"."""
    decomposed = unicodedata.normalize("NFD", word.lower())
    return "".join(char for char in decomposed if unicodedata.category(char) != "Mn")


@dataclass(frozen=True)
class Token:
    index: int
    text: str
    lemma: str
    pos: str  # Universal Dependencies part of speech, such as NOUN or VERB
    dep: str  # Universal Dependencies relation, such as nsubj or obj
    head: int  # index of the token it depends on

    @property
    def key(self) -> str:
        return normalize(self.lemma)

    @property
    def form(self) -> str:
        """The word as written. Useful when the language model gets the lemma wrong."""
        return normalize(self.text)


@dataclass(frozen=True)
class Sentence:
    tokens: tuple[Token, ...]

    def ancestors(self, token: Token) -> Iterator[Token]:
        """The words above this one in the dependency tree, nearest first."""
        by_index = {item.index: item for item in self.tokens}
        visited = {token.index}
        while (parent := by_index.get(token.head)) and parent.index not in visited:
            visited.add(parent.index)
            yield parent
            token = parent

    def children(self, token: Token, *relations: str) -> Iterator[Token]:
        return (item for item in self.tokens if item.head == token.index and item.dep in relations)


Document = list[Sentence]


class Parser(Protocol):
    def parse(self, text: str) -> Document: ...

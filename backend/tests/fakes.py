"""Test doubles, so the tests need neither language models nor network."""

from req2dom.extraction.nlp.document import Document, Sentence, Token


def sentence(*words: tuple[str, str, str, int]) -> Sentence:
    """Each word is (text, part of speech, dependency, index of its head)."""
    return Sentence(
        tuple(Token(index, text, text.lower(), pos, dep, head) for index, (text, pos, dep, head) in enumerate(words))
    )


class FakeParser:
    def __init__(self, document: Document) -> None:
        self._document = document

    def parse(self, text: str) -> Document:
        return self._document


class FakeLlm:
    def __init__(self, answer: str) -> None:
        self.answer = answer
        self.prompts: list[str] = []

    def ask(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return self.answer


# "Cliente adicionar produto. Produto ter preço."
SHOP_DOCUMENT = [
    sentence(("Cliente", "NOUN", "nsubj", 1), ("adicionar", "VERB", "ROOT", 1), ("Produto", "NOUN", "obj", 1)),
    sentence(("Produto", "NOUN", "nsubj", 1), ("ter", "VERB", "ROOT", 1), ("Preço", "NOUN", "obj", 1)),
]

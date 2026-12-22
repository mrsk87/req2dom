from functools import cached_property

from ...errors import ServiceUnavailableError
from .document import Document, Sentence, Token


class SpacyParser:
    """The model is loaded on first use, so the server starts quickly."""

    def __init__(self, model_name: str) -> None:
        self._model_name = model_name

    @cached_property
    def _pipeline(self):
        import spacy

        try:
            return spacy.load(self._model_name)
        except OSError as error:
            raise ServiceUnavailableError(
                f"Falta o modelo do spaCy. Instala-o com: python -m spacy download {self._model_name}"
            ) from error

    def parse(self, text: str) -> Document:
        return [
            Sentence(tuple(_to_token(token, sentence.start) for token in sentence))
            for sentence in self._pipeline(text).sents
        ]


def _to_token(token, sentence_start: int) -> Token:
    return Token(
        index=token.i - sentence_start,
        text=token.text,
        lemma=token.lemma_,
        pos=token.pos_,
        dep=token.dep_,
        head=token.head.i - sentence_start,
    )

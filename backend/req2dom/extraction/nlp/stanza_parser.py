from functools import cached_property

from ...errors import ServiceUnavailableError
from .document import Document, Sentence, Token

_PROCESSORS = "tokenize,mwt,pos,lemma,depparse"


class StanzaParser:
    """The model is downloaded and loaded on first use."""

    @cached_property
    def _pipeline(self):
        try:
            import stanza
        except ImportError as error:
            raise ServiceUnavailableError(
                "O Stanza não está instalado. Usa: pip install -r requirements-stanza.txt"
            ) from error
        try:
            return stanza.Pipeline("pt", processors=_PROCESSORS, use_gpu=False, verbose=False)
        except Exception as error:  # Stanza raises different errors for network and file problems
            raise ServiceUnavailableError("Não foi possível carregar o modelo português do Stanza.") from error

    def parse(self, text: str) -> Document:
        return [
            Sentence(tuple(_to_token(word) for word in sentence.words)) for sentence in self._pipeline(text).sentences
        ]


def _to_token(word) -> Token:
    return Token(
        index=word.id,
        text=word.text,
        lemma=word.lemma or word.text,
        pos=word.upos,
        dep=word.deprel,
        head=word.head,
    )

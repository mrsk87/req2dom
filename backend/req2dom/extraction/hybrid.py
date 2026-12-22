from ..domain.model import DomainModel
from ..domain.operations import merge
from .base import Extractor
from .llm.extractor import LlmExtractor


class HybridExtractor:
    """An NLP draft that the LLM reviews. The LLM wins when both disagree."""

    def __init__(self, nlp: Extractor, llm: LlmExtractor) -> None:
        self._nlp = nlp
        self._llm = llm

    def extract(self, requirements: str) -> DomainModel:
        draft = self._nlp.extract(requirements)
        return merge(self._llm.refine(requirements, draft), draft)

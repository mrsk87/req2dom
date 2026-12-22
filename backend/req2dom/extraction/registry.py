"""The available methods. To add one, write an extractor and register it here."""

from enum import StrEnum

from ..config import Settings
from .base import Extractor
from .hybrid import HybridExtractor
from .llm.clients import OllamaClient, OpenRouterClient
from .llm.extractor import LlmExtractor
from .nlp.extractor import NlpExtractor
from .nlp.spacy_parser import SpacyParser
from .nlp.stanza_parser import StanzaParser


class Method(StrEnum):
    SPACY = "spacy"
    STANZA = "stanza"
    OLLAMA = "ollama"
    OPENROUTER = "openrouter"
    HYBRID = "hybrid"


class ExtractorRegistry:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        spacy = NlpExtractor(SpacyParser(settings.spacy_model))
        ollama = LlmExtractor(OllamaClient(settings.ollama_url, settings.ollama_model))
        self._extractors: dict[Method, Extractor] = {
            Method.SPACY: spacy,
            Method.STANZA: NlpExtractor(StanzaParser()),
            Method.OLLAMA: ollama,
            Method.HYBRID: HybridExtractor(spacy, ollama),
        }

    def get(self, method: Method, api_key: str | None = None, model: str | None = None) -> Extractor:
        if method is Method.OPENROUTER:
            return self._create_openrouter(api_key, model)
        return self._extractors[method]

    def _create_openrouter(self, api_key: str | None, model: str | None) -> Extractor:
        client = OpenRouterClient(
            api_key=api_key or self._settings.openrouter_api_key,
            model=model or self._settings.openrouter_model,
        )
        return LlmExtractor(client)

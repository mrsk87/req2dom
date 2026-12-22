from typing import Annotated

from pydantic import BaseModel, SecretStr, StringConstraints

from ..domain.model import DomainClass
from ..export.layout import Layout
from ..extraction.registry import Method

MAX_TEXT_LENGTH = 20_000

RequirementsText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=10, max_length=MAX_TEXT_LENGTH)]


class DiagramRequest(BaseModel):
    text: RequirementsText
    method: Method = Method.SPACY
    api_key: SecretStr | None = None  # only used by OpenRouter and never stored
    model: str | None = None


class DiagramResponse(BaseModel):
    classes: list[DomainClass]
    layout: Layout
    drawio: str
    plantuml: str


class StatusResponse(BaseModel):
    openrouter_key_configured: bool

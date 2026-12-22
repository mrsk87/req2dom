from pydantic import ValidationError

from ...domain.model import DomainModel
from ...errors import ExtractionError


def parse_domain_model(answer: str) -> DomainModel:
    """Read the JSON object of an LLM answer, ignoring any text around it."""
    start, end = answer.find("{"), answer.rfind("}")
    if start == -1 or end < start:
        raise ExtractionError("O modelo de linguagem não devolveu JSON. Tenta novamente.")
    try:
        return DomainModel.model_validate_json(answer[start : end + 1])
    except ValidationError as error:
        raise ExtractionError("O modelo de linguagem devolveu um formato inválido. Tenta novamente.") from error

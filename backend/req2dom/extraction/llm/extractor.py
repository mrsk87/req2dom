from ...domain.model import DomainModel
from .clients import LlmClient
from .parsing import parse_domain_model
from .prompts import build_extraction_prompt, build_refinement_prompt


class LlmExtractor:
    def __init__(self, client: LlmClient) -> None:
        self._client = client

    def extract(self, requirements: str) -> DomainModel:
        return parse_domain_model(self._client.ask(build_extraction_prompt(requirements)))

    def refine(self, requirements: str, draft: DomainModel) -> DomainModel:
        return parse_domain_model(self._client.ask(build_refinement_prompt(requirements, draft)))

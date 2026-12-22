from typing import Protocol

from ..domain.model import DomainModel


class Extractor(Protocol):
    """Anything that turns requirements into a domain model."""

    def extract(self, requirements: str) -> DomainModel: ...

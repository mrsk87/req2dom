import pytest
from fakes import SHOP_DOCUMENT, FakeParser
from fastapi.testclient import TestClient

from req2dom.api.routes import get_registry
from req2dom.config import Settings
from req2dom.errors import ServiceUnavailableError
from req2dom.extraction.nlp.extractor import NlpExtractor
from req2dom.main import create_app

TEXT = "O cliente adiciona produtos ao carrinho."


class FakeRegistry:
    def __init__(self, extractor=None, error=None) -> None:
        self._extractor = extractor
        self._error = error

    def get(self, method, api_key=None, model=None):
        if self._error:
            raise self._error
        return self._extractor


@pytest.fixture
def client_with():
    def create(registry: FakeRegistry) -> TestClient:
        app = create_app(Settings(_env_file=None, openrouter_api_key=""))
        app.dependency_overrides[get_registry] = lambda: registry
        return TestClient(app)

    return create


def test_creates_a_diagram(client_with):
    client = client_with(FakeRegistry(NlpExtractor(FakeParser(SHOP_DOCUMENT))))
    response = client.post("/api/diagrams", json={"text": TEXT})
    assert response.status_code == 200
    body = response.json()
    assert [item["name"] for item in body["classes"]] == ["Produto", "Cliente"]
    assert body["drawio"].startswith("<mxfile")
    assert body["plantuml"].startswith("@startuml")


@pytest.mark.parametrize("body", [{}, {"text": "   curto   "}, {"text": "x" * 20_001}, {"text": TEXT, "method": "?"}])
def test_rejects_invalid_requests(client_with, body):
    assert client_with(FakeRegistry()).post("/api/diagrams", json=body).status_code == 422


def test_explains_when_nothing_was_found(client_with):
    response = client_with(FakeRegistry(NlpExtractor(FakeParser([])))).post("/api/diagrams", json={"text": TEXT})
    assert response.status_code == 422
    assert "Não encontrei classes" in response.json()["detail"]


def test_reports_unavailable_services(client_with):
    client = client_with(FakeRegistry(error=ServiceUnavailableError("Sem Ollama")))
    response = client.post("/api/diagrams", json={"text": TEXT})
    assert (response.status_code, response.json()) == (503, {"detail": "Sem Ollama"})


def test_status_does_not_reveal_the_key(client_with):
    assert client_with(FakeRegistry()).get("/api/status").json() == {"openrouter_key_configured": False}

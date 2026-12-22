import httpx
import pytest
from fakes import SHOP_DOCUMENT, FakeLlm, FakeParser

from req2dom.errors import ExtractionError, ServiceUnavailableError
from req2dom.extraction.hybrid import HybridExtractor
from req2dom.extraction.llm.clients import OllamaClient, OpenRouterClient
from req2dom.extraction.llm.extractor import LlmExtractor
from req2dom.extraction.llm.parsing import parse_domain_model
from req2dom.extraction.nlp.extractor import NlpExtractor

ANSWER = '{"classes": [{"name": "Produto", "attributes": [{"name": "preco", "type": "Integer"}]}]}'


def http_client(handler) -> httpx.Client:
    return httpx.Client(transport=httpx.MockTransport(handler))


def test_reads_json_surrounded_by_text():
    assert parse_domain_model(f"Aqui está:\n```json\n{ANSWER}\n```").classes[0].name == "Produto"


@pytest.mark.parametrize("answer", ["", "sem json", "{invalid}", '{"classes": [{"nome": "x"}]}'])
def test_rejects_invalid_answers(answer):
    with pytest.raises(ExtractionError):
        parse_domain_model(answer)


def test_hybrid_sends_the_draft_to_the_llm_and_prefers_its_answer():
    llm = FakeLlm(ANSWER)
    model = HybridExtractor(NlpExtractor(FakeParser(SHOP_DOCUMENT)), LlmExtractor(llm)).extract("texto")

    assert '"Cliente"' in llm.prompts[0]
    assert [item.name for item in model.classes] == ["Produto", "Cliente"]
    assert model.classes[0].attributes[0].type == "Integer"


def test_clients_return_the_text_of_the_answer():
    ollama = OllamaClient("http://ollama", "llama", http_client(lambda _: httpx.Response(200, json={"response": "a"})))
    body = {"choices": [{"message": {"content": "b"}}]}
    openrouter = OpenRouterClient("key", "model", http_client(lambda _: httpx.Response(200, json=body)))
    assert (ollama.ask("?"), openrouter.ask("?")) == ("a", "b")


def test_client_errors_do_not_expose_the_answer_of_the_provider():
    client = OpenRouterClient("key", "model", http_client(lambda _: httpx.Response(401, text="secret")))
    with pytest.raises(ServiceUnavailableError, match="401") as error:
        client.ask("?")
    assert "secret" not in str(error.value)


def test_openrouter_needs_a_key():
    with pytest.raises(ServiceUnavailableError, match="chave"):
        OpenRouterClient("", "model").ask("?")

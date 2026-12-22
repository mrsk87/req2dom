"""HTTP clients for the supported LLM providers. Each one only knows how to answer a prompt."""

from typing import Protocol

import httpx

from ...errors import ServiceUnavailableError

_TEMPERATURE = 0.1


class LlmClient(Protocol):
    def ask(self, prompt: str) -> str: ...


def _post(http: httpx.Client, url: str, service: str, **request) -> dict:
    try:
        response = http.post(url, **request)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as error:
        raise ServiceUnavailableError(f"O {service} respondeu com o erro {error.response.status_code}.") from error
    except (httpx.HTTPError, ValueError) as error:
        raise ServiceUnavailableError(f"Não foi possível contactar o {service}.") from error


class OllamaClient:
    def __init__(self, base_url: str, model: str, http: httpx.Client | None = None) -> None:
        self._url = f"{base_url}/api/generate"
        self._model = model
        self._http = http or httpx.Client(timeout=600)  # local models can be slow

    def ask(self, prompt: str) -> str:
        body = {
            "model": self._model,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {"temperature": _TEMPERATURE},
        }
        return _post(self._http, self._url, "Ollama", json=body).get("response", "")


class OpenRouterClient:
    _URL = "https://openrouter.ai/api/v1/chat/completions"

    def __init__(self, api_key: str, model: str, http: httpx.Client | None = None) -> None:
        self._api_key = api_key
        self._model = model
        self._http = http or httpx.Client(timeout=90)

    def ask(self, prompt: str) -> str:
        if not self._api_key:
            raise ServiceUnavailableError("Falta a chave do OpenRouter. Indica-a no formulário ou no ficheiro .env.")
        body = {
            "model": self._model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": _TEMPERATURE,
        }
        headers = {"Authorization": f"Bearer {self._api_key}", "X-Title": "req2dom"}
        answer = _post(self._http, self._URL, "OpenRouter", json=body, headers=headers)
        choices = answer.get("choices") or [{}]
        return choices[0].get("message", {}).get("content") or ""

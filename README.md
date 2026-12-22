# req2dom

[![CI](https://github.com/mrsk87/req2dom/actions/workflows/ci.yml/badge.svg)](https://github.com/mrsk87/req2dom/actions/workflows/ci.yml)

Converts software requirements written in Portuguese into domain class diagrams, with a preview and export to [draw.io](https://www.drawio.com/) and [PlantUML](https://plantuml.com/).

![req2dom interface](docs/screenshot.png)

## Methods

| Method | How it works | Needs |
| --- | --- | --- |
| spaCy | Linguistic rules over the sentence structure | spaCy model |
| Stanza | The same rules with another parser | `requirements-stanza.txt` |
| Local LLM | Llama 3.1 through Ollama | [Ollama](https://ollama.com/) |
| Hybrid | spaCy writes a draft and the local LLM reviews it | spaCy model and Ollama |
| External LLM | Any model on OpenRouter | API key |

The result is a starting point: automatic extraction makes mistakes, so review the diagram.

## Tech stack

- **Backend:** Python, FastAPI, Pydantic, spaCy, Stanza
- **Frontend:** Vue 3, Vite

## Getting started

Requirements: Python 3.11 or 3.12 and Node.js 20.19+.

```bash
git clone https://github.com/mrsk87/req2dom.git
cd req2dom/backend
python3.11 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download pt_core_news_lg
uvicorn req2dom.main:app --reload     # API docs: http://localhost:8000/docs
```

In another terminal:

```bash
cd req2dom/frontend
npm install
npm run dev                    # http://localhost:3000
```

Settings such as the OpenRouter key and the Ollama model are listed in `backend/.env.example`. Copy it to `.env` to change them.

## How the code is organised

```
backend/req2dom/
  api/                 routes and request formats
  domain/              the domain model and its operations (merge, clean)
  extraction/
    nlp/               parser -> classes -> attributes -> relationships
    llm/               prompts, clients, and answer parsing
    hybrid.py          NLP draft reviewed by an LLM
    registry.py        list of available methods
  export/              layout, draw.io, and PlantUML
frontend/src/
  components/          form, preview, and export
  composables/         request state
  services/api.js      the only file that talks to the backend
```

To add a method, write a class with an `extract(requirements)` method that returns a `DomainModel`, and add it to `registry.py`.

## Tests

```bash
cd backend && pip install -r requirements-dev.txt && pytest
cd frontend && npm test
```

The tests use fake parsers and clients. One extra test runs with real Portuguese text when `pt_core_news_sm` is installed.

## License

[MIT](LICENSE)

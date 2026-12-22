# req2dom

Converts software requirements written in natural language into domain class diagrams, exported as XML for [draw.io](https://www.drawio.com/).

![req2dom interface](docs/screenshot.png)

## How it works

1. Paste the requirements (free text or numbered, such as `RF1. ...`).
2. Choose a processing method.
3. Copy or download the generated XML, or open it in draw.io.

| Method | Approach |
| --- | --- |
| Local LLM | Llama 3.1 through Ollama |
| External LLM | Models available through OpenRouter (API key required) |
| spaCy + textacy | Classic NLP pipeline |
| Stanza | NLP pipeline for Portuguese |
| Hybrid | NLP combined with an LLM |

## Tech stack

- **Backend:** Python, FastAPI, spaCy, textacy, Stanza
- **Frontend:** Vue 3, Vite
- **LLMs:** Ollama (local), OpenRouter (external)

## Getting started

Requirements: Python 3.11, Node.js 18+, and [Ollama](https://ollama.com/) for the local LLM and hybrid methods.

**Backend**

```bash
git clone https://github.com/mrsk87/req2dom.git
cd req2dom/backend

python3.11 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download pt_core_news_lg

cp .env.example .env           # optional, only for OpenRouter
uvicorn src.app:app --reload
```

The Stanza model is downloaded the first time the server starts.

**Local LLM (optional)**

```bash
ollama pull llama3.1:8b
```

**Frontend**, in another terminal:

```bash
cd req2dom/frontend
npm install
npm run dev
```

- App: http://localhost:3000
- API docs: http://localhost:8000/docs

## Example

```
RF1. The customer can register with a name, email, and phone number.
RF2. The customer can add products to the shopping cart.
RF3. Each product has a name, description, price, and stock quantity.
```

The NLP methods are tuned for Portuguese, so use Portuguese text with them for the best results.

## Project structure

```
backend/src/api/      API routes
backend/src/model/    processors and XML generator
frontend/src/         Vue application
```

## License

[MIT](LICENSE)

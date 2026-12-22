export const METHODS = [
  { id: 'spacy', name: 'spaCy', description: 'Regras linguísticas. Rápido e corre no teu computador.' },
  { id: 'stanza', name: 'Stanza', description: 'As mesmas regras com o analisador Stanza. Instalação opcional.' },
  { id: 'ollama', name: 'LLM local', description: 'Modelo de linguagem através do Ollama.' },
  { id: 'hybrid', name: 'Híbrido', description: 'O spaCy faz um rascunho e o LLM local revê.' },
  { id: 'openrouter', name: 'LLM externo', description: 'Modelos do OpenRouter. O texto é enviado para um serviço externo.' }
]

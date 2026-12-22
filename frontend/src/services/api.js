const VALIDATION_MESSAGE = 'Verifica o texto: precisa de ter entre 10 e 20 000 caracteres.'
const NETWORK_MESSAGE = 'Não foi possível contactar o servidor. Confirma que o backend está a correr.'

async function readError(response) {
  const body = await response.json().catch(() => null)
  // FastAPI sends a list when the request is invalid and a text in every other case.
  if (Array.isArray(body?.detail)) return VALIDATION_MESSAGE
  return body?.detail ?? NETWORK_MESSAGE
}

async function request(path, options) {
  let response
  try {
    response = await fetch(`/api${path}`, options)
  } catch {
    throw new Error(NETWORK_MESSAGE)
  }
  if (!response.ok) throw new Error(await readError(response))
  return response.json()
}

export const api = {
  getStatus: () => request('/status'),
  createDiagram: ({ text, method, apiKey, model }) =>
    request('/diagrams', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, method, api_key: apiKey || null, model: model || null })
    })
}

import { ref } from 'vue'
import { api } from '../services/api.js'

export function useDiagram(client = api) {
  const diagram = ref(null)
  const error = ref('')
  const isLoading = ref(false)

  async function generate(request) {
    if (isLoading.value) return
    isLoading.value = true
    error.value = ''
    try {
      diagram.value = await client.createDiagram(request)
    } catch (failure) {
      diagram.value = null
      error.value = failure.message
    } finally {
      isLoading.value = false
    }
  }

  return { diagram, error, isLoading, generate }
}

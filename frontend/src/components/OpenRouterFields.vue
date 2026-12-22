<script setup>
import { onMounted, ref } from 'vue'
import { api } from '../services/api.js'

const apiKey = defineModel('apiKey', { type: String, required: true })
const model = defineModel('model', { type: String, required: true })
const hasServerKey = ref(false)

onMounted(async () => {
  try {
    hasServerKey.value = (await api.getStatus()).openrouter_key_configured
  } catch {
    // Without this information the form simply asks for the key.
  }
})
</script>

<template>
  <div class="grid">
    <div>
      <label for="api-key">Chave do OpenRouter</label>
      <input id="api-key" v-model="apiKey" class="field" type="password" autocomplete="off" />
      <p class="hint">
        {{ hasServerKey ? 'Opcional: o servidor já tem uma chave.' : 'Obrigatória. É usada só neste pedido e não fica guardada.' }}
      </p>
    </div>
    <div>
      <label for="model">Modelo (opcional)</label>
      <input id="model" v-model="model" class="field" placeholder="openai/gpt-4o-mini" />
    </div>
  </div>
</template>

<style scoped>
.grid {
  display: grid;
  gap: 1rem;
}
</style>

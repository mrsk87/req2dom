<script setup>
import { reactive } from 'vue'
import { EXAMPLE } from '../data/example.js'
import MethodPicker from './MethodPicker.vue'
import OpenRouterFields from './OpenRouterFields.vue'

defineProps({ loading: { type: Boolean, default: false } })
const emit = defineEmits(['submit'])

const form = reactive({ text: '', method: 'spacy', apiKey: '', model: '' })

function submit() {
  const isExternal = form.method === 'openrouter'
  emit('submit', {
    text: form.text,
    method: form.method,
    apiKey: isExternal ? form.apiKey : '',
    model: isExternal ? form.model : ''
  })
}
</script>

<template>
  <form class="form" @submit.prevent="submit">
    <div>
      <div class="label-row">
        <label for="requirements">Requisitos</label>
        <button type="button" class="link" @click="form.text = EXAMPLE">Usar exemplo</button>
      </div>
      <textarea
        id="requirements"
        v-model="form.text"
        class="field"
        rows="10"
        required
        minlength="10"
        maxlength="20000"
        placeholder="RF1. O cliente pode fazer encomendas..."
        @keydown.ctrl.enter="$event.target.form.requestSubmit()"
      />
    </div>
    <MethodPicker v-model="form.method" />
    <OpenRouterFields v-if="form.method === 'openrouter'" v-model:api-key="form.apiKey" v-model:model="form.model" />
    <button class="btn primary" :disabled="loading">{{ loading ? 'A gerar...' : 'Gerar diagrama' }}</button>
  </form>
</template>

<style scoped>
.form {
  display: grid;
  gap: 1rem;
  align-content: start;
}
.label-row {
  display: flex;
  justify-content: space-between;
}
textarea {
  resize: vertical;
}
</style>

<script setup>
import { computed, ref } from 'vue'
import { downloadText, drawioUrl } from '../utils/files.js'

const props = defineProps({ diagram: { type: Object, required: true } })

const FORMATS = {
  drawio: { name: 'draw.io', fileName: 'domain-model.drawio', type: 'application/xml' },
  plantuml: { name: 'PlantUML', fileName: 'domain-model.puml', type: 'text/plain' }
}

const selected = ref('drawio')
const copyLabel = ref('Copiar')
const format = computed(() => FORMATS[selected.value])
const content = computed(() => props.diagram[selected.value])

async function copy() {
  try {
    await navigator.clipboard.writeText(content.value)
    copyLabel.value = 'Copiado'
  } catch {
    copyLabel.value = 'Não foi possível copiar'
  }
  setTimeout(() => (copyLabel.value = 'Copiar'), 2000)
}
</script>

<template>
  <section class="export">
    <h2>Exportar</h2>
    <div class="actions">
      <label for="format" class="sr-only">Formato</label>
      <select id="format" v-model="selected" class="field">
        <option v-for="({ name }, id) in FORMATS" :key="id" :value="id">{{ name }}</option>
      </select>
      <button type="button" class="btn" @click="downloadText(content, format.fileName, format.type)">Descarregar</button>
      <button type="button" class="btn" @click="copy">{{ copyLabel }}</button>
      <a v-if="selected === 'drawio'" class="btn" :href="drawioUrl(content)" target="_blank" rel="noopener">Abrir no draw.io</a>
    </div>
    <details>
      <summary>Ver código</summary>
      <pre>{{ content }}</pre>
    </details>
  </section>
</template>

<style scoped>
.export {
  display: grid;
  gap: 0.75rem;
}
.actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}
.actions .field {
  width: auto;
}
pre {
  max-height: 18rem;
  margin-top: 0.5rem;
  padding: 0.75rem;
  overflow: auto;
  border-radius: 0.5rem;
  background: var(--grid);
  font-size: 0.8125rem;
}
summary {
  cursor: pointer;
}
</style>

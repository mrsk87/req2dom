<script setup>
import DiagramPreview from './components/DiagramPreview.vue'
import ExportPanel from './components/ExportPanel.vue'
import RequirementsForm from './components/RequirementsForm.vue'
import { useDiagram } from './composables/useDiagram.js'

const { diagram, error, isLoading, generate } = useDiagram()
</script>

<template>
  <header>
    <h1>req2dom</h1>
    <p>Transforma requisitos em diagramas de classes</p>
  </header>
  <main>
    <RequirementsForm class="panel" :loading="isLoading" @submit="generate" />
    <section class="panel result" aria-live="polite">
      <p v-if="isLoading">A analisar os requisitos...</p>
      <p v-else-if="error" class="error" role="alert">{{ error }}</p>
      <template v-else-if="diagram">
        <DiagramPreview :classes="diagram.classes" :layout="diagram.layout" />
        <ExportPanel :diagram="diagram" />
      </template>
      <p v-else class="empty">O diagrama aparece aqui. Escreve os requisitos ou usa o exemplo.</p>
    </section>
  </main>
</template>

<style scoped>
header {
  padding: 1.25rem clamp(1rem, 4vw, 2.5rem);
  background: var(--navy);
  color: #fff;
}
h1 {
  font-size: 1.5rem;
}
main {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 1rem;
  max-width: 90rem;
  margin: 0 auto;
  padding: 1rem;
}
.panel {
  padding: 1.25rem;
  border: 1px solid var(--line);
  border-radius: 0.75rem;
  background: var(--surface);
}
.result {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 1.25rem;
  align-content: start;
}
.empty {
  color: var(--muted);
}
.error {
  padding: 0.875rem 1rem;
  border-radius: 0.5rem;
  background: var(--error-soft);
  color: var(--error);
}
@media (min-width: 60rem) {
  main {
    grid-template-columns: 24rem minmax(0, 1fr);
    padding: 1.5rem;
  }
}
</style>

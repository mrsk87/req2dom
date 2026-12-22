<script setup>
import { computed } from 'vue'
import { connectBoxes, diagramSize, createBoxes } from '../utils/diagramLayout.js'
import ClassBox from './ClassBox.vue'

const props = defineProps({
  classes: { type: Array, required: true },
  layout: { type: Object, required: true }
})

const boxes = computed(() => createBoxes(props.classes, props.layout))
const lines = computed(() => connectBoxes(boxes.value))
const size = computed(() => diagramSize(boxes.value))
</script>

<template>
  <div class="scroll" tabindex="0" role="region" aria-label="Pré-visualização do diagrama">
    <svg :style="{ maxWidth: `${size.width}px` }" :viewBox="`0 0 ${size.width} ${size.height}`" role="img" aria-label="Diagrama de classes">
      <defs>
        <marker id="diamond" viewBox="0 0 14 8" refX="0" refY="4" markerWidth="14" markerHeight="8" orient="auto" markerUnits="userSpaceOnUse">
          <path d="M0 4 7 0 14 4 7 8z" class="solid" />
        </marker>
        <marker id="hollow-diamond" viewBox="0 0 14 8" refX="0" refY="4" markerWidth="14" markerHeight="8" orient="auto" markerUnits="userSpaceOnUse">
          <path d="M.5 4 7 .5 13.5 4 7 7.5z" class="hollow" />
        </marker>
        <marker id="triangle" viewBox="0 0 12 12" refX="12" refY="6" markerWidth="12" markerHeight="12" orient="auto" markerUnits="userSpaceOnUse">
          <path d="M.5.5 11.5 6 .5 11.5z" class="hollow" />
        </marker>
        <marker id="arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="10" markerHeight="10" orient="auto" markerUnits="userSpaceOnUse">
          <path d="M0 0 10 5 0 10" class="open" />
        </marker>
      </defs>
      <line v-for="{ id, type, from, to } in lines" :key="id" class="line" :class="type" :x1="from.x" :y1="from.y" :x2="to.x" :y2="to.y" />
      <ClassBox v-for="box in boxes" :key="box.name" :box="box" />
    </svg>
  </div>
</template>

<style scoped>
.scroll {
  overflow: auto;
  border: 1px solid var(--line);
  border-radius: 0.5rem;
  background: var(--grid);
}
svg {
  display: block;
  width: 100%;
  min-width: 48rem;
  margin: 0 auto;
}
.line,
.open,
.hollow {
  stroke: var(--accent);
  stroke-width: 1.5;
}
.solid {
  fill: var(--accent);
}
.hollow {
  fill: var(--surface);
}
.open {
  fill: none;
}
.composition {
  marker-start: url('#diamond');
}
.aggregation {
  marker-start: url('#hollow-diamond');
}
.inheritance {
  marker-end: url('#triangle');
}
.dependency {
  marker-end: url('#arrow');
  stroke-dasharray: 5 4;
}
</style>

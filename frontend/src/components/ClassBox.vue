<script setup>
import { HEADER_HEIGHT, ROW_HEIGHT } from '../utils/diagramLayout.js'

defineProps({ box: { type: Object, required: true } })

const attributeY = (index) => HEADER_HEIGHT + ROW_HEIGHT * index + 18
</script>

<template>
  <g :transform="`translate(${box.x} ${box.y})`">
    <rect class="body" :width="box.width" :height="box.height" rx="4" />
    <rect class="header" :width="box.width" :height="HEADER_HEIGHT" rx="4" />
    <text class="name" :x="box.width / 2" y="20">{{ box.name }}</text>
    <text v-for="(attribute, index) in box.attributes" :key="attribute.name" x="10" :y="attributeY(index)">
      {{ attribute.name }}: {{ attribute.type }}
    </text>
  </g>
</template>

<style scoped>
.body {
  fill: var(--surface);
  stroke: var(--navy);
}
.header {
  fill: var(--navy);
}
text {
  fill: var(--ink);
  font-size: 15px;
}
.name {
  fill: #fff;
  font-weight: 600;
  text-anchor: middle;
}
</style>

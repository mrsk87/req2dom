<script setup>
import { computed } from 'vue'
import { METHODS } from '../data/methods.js'

const method = defineModel({ type: String, required: true })
const description = computed(() => METHODS.find(({ id }) => id === method.value).description)
</script>

<template>
  <div>
    <label for="method">Método</label>
    <select id="method" v-model="method" class="field">
      <option v-for="{ id, name } in METHODS" :key="id" :value="id">{{ name }}</option>
    </select>
    <p class="hint">{{ description }}</p>
  </div>
</template>

<script setup>
import { ref } from 'vue'
const props = defineProps({ steps: Array })
const step = ref(0)
const go = (i) => (step.value = Math.max(0, Math.min(props.steps.length - 1, i)))
</script>

<template>
  <div class="demo stepshell">
    <div class="chips">
      <button v-for="(s, i) in steps" :key="i" :class="{ on: i === step, done: i < step }" @click="go(i)">{{ i }}</button>
    </div>
    <div class="what">
      <div class="ttl">Bước {{ step }} · {{ steps[step].title }}</div>
      <div class="txt" v-html="steps[step].what"></div>
    </div>
    <div class="body"><slot :step="step" /></div>
    <div class="nav">
      <button :disabled="step === 0" @click="go(step - 1)">← Lùi</button>
      <span>{{ step + 1 }} / {{ steps.length }}</span>
      <button :disabled="step === steps.length - 1" @click="go(step + 1)">Tiếp →</button>
    </div>
  </div>
</template>

<style scoped>
.chips { display: flex; gap: 6px; margin-bottom: 10px; flex-wrap: wrap; }
.chips button { width: 28px; height: 28px; padding: 0; border-radius: 50%; }
.chips button.on { background: var(--vp-c-brand-1); color: #fff; }
.chips button.done { background: #cfe8eb; color: #14213D; border-color: #cfe8eb; }
.what { background: #fff8e6; border-left: 4px solid #E39A1B; padding: 8px 12px; border-radius: 4px; margin-bottom: 12px; color: #14213D; }
.what .ttl { font-weight: 700; margin-bottom: 2px; }
.what .txt { font-size: 14px; line-height: 1.6; }
.body { min-height: 120px; }
.nav { display: flex; align-items: center; gap: 14px; margin-top: 12px; }
.nav button:disabled { opacity: .35; cursor: default; }
</style>

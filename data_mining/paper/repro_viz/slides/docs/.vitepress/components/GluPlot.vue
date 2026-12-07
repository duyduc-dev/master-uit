<script setup>
import { ref, computed } from 'vue'
import { f2 } from './util.js'
const w1 = ref(5), b1 = ref(-2), w2 = ref(1.5), b2 = ref(1), x = ref(1)
const W = 520, H = 300
const px = (v) => 20 + (v + 3) / 6 * (W - 30), py = (v) => H - 20 - (v + 5) / 10 * (H - 30)
const glu = (v) => Math.tanh(w1.value * v + b1.value) * (w2.value * v + b2.value)
const ffn = (v) => Math.max(0, w2.value * v + b2.value)
const gate = (v) => 3 * Math.tanh(w1.value * v + b1.value)
const path = (fn) => { let d = ''; for (let i = 0; i <= 200; i++) { const v = -3 + i * 0.03; d += (i ? 'L' : 'M') + px(v).toFixed(1) + ',' + py(Math.max(-5, Math.min(5, fn(v)))).toFixed(1) } return d }
const g = computed(() => Math.tanh(w1.value * x.value + b1.value))
const v = computed(() => w2.value * x.value + b2.value)
</script>
<template>
  <div class="cols">
    <div class="ctl" style="flex:0 0 340px">
      <label>w₁ độ dốc cổng</label><input type="range" min="-6" max="6" step="0.1" v-model.number="w1"><output>{{ f2(w1) }}</output>
      <label>b₁ dịch cổng</label><input type="range" min="-4" max="4" step="0.1" v-model.number="b1"><output>{{ f2(b1) }}</output>
      <label>w₂ giá trị</label><input type="range" min="-3" max="3" step="0.1" v-model.number="w2"><output>{{ f2(w2) }}</output>
      <label>b₂</label><input type="range" min="-3" max="3" step="0.1" v-model.number="b2"><output>{{ f2(b2) }}</output>
      <label>x</label><input type="range" min="-3" max="3" step="0.05" v-model.number="x"><output>{{ f2(x) }}</output>
      <div style="grid-column:1/-1;font-size:18px;color:var(--ink)">
        cổng = <b>{{ f2(g) }}</b> · giá trị = <b>{{ f2(v) }}</b><br>GLU = <b class="good">{{ f2(g * v) }}</b> · ReLU = <b class="bad">{{ f2(Math.max(0, v)) }}</b>
      </div>
    </div>
    <div>
      <svg :width="W" :height="H" :viewBox="`0 0 ${W} ${H}`">
        <line :x1="20" :x2="W - 10" :y1="py(0)" :y2="py(0)" stroke="var(--line)" />
        <line :x1="px(0)" :x2="px(0)" y1="10" :y2="H - 20" stroke="var(--line)" />
        <path :d="path(gate)" fill="none" stroke="var(--mut)" stroke-dasharray="5 4" />
        <path :d="path(ffn)" fill="none" stroke="var(--warn)" stroke-width="3" />
        <path :d="path(glu)" fill="none" stroke="var(--acc)" stroke-width="3.5" />
        <line :x1="px(x)" :x2="px(x)" y1="10" :y2="H - 20" stroke="var(--acc)" stroke-opacity=".35" />
        <circle :cx="px(x)" :cy="py(Math.max(-5, Math.min(5, glu(x))))" r="6" fill="var(--acc)" />
      </svg>
      <div class="cap"><span style="color:var(--acc)">■</span> GLU &nbsp; <span style="color:var(--warn)">■</span> ReLU(w₂x+b₂) &nbsp; ┄ cổng tanh (×3)</div>
    </div>
  </div>
</template>

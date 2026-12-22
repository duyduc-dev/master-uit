<script setup>
import { ref, computed } from 'vue'
import Mat from './Mat.vue'
// Eq. 6 with fixed example weights per dimension
const W1 = [1.4, -2.0, 0.6, 3.0], B1 = [0.0, 0.5, -0.4, -1.0], W2 = [0.9, 0.7, -1.1, 0.5], B2 = [0.1, -0.2, 0.3, 0.0]
const x = ref(0.5)
const gt = computed(() => W1.map((w, k) => Math.tanh(x.value * w + B1[k])))
const val = computed(() => W2.map((w, k) => x.value * w + B2[k]))
const z = computed(() => gt.value.map((a, k) => a * val.value[k]))
const cols = ['d1', 'd2', 'd3', 'd4']
</script>
<template>
  <div>
    <div class="ctl" style="max-width:420px"><label>giá trị cột f_i</label><input type="range" min="-3" max="3" step="0.05" v-model.number="x"><output>{{ x.toFixed(2) }}</output></div>
    <div class="cols" style="margin-top:14px">
      <div><div class="cap">cổng tanh(f·W₁+b₁)</div><Mat :data="gt" :cols="cols" :scale="1" /></div>
      <div><div class="cap">giá trị f·W₂+b₂</div><Mat :data="val" :cols="cols" :scale="1.5" /></div>
      <div><div class="cap"><b>token z_i = cổng ⊙ giá trị</b></div><Mat :data="z" :cols="cols" :scale="1" /></div>
    </div>
  </div>
</template>

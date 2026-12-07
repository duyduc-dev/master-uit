<script setup>
import { ref, computed } from 'vue'
import Mat from './Mat.vue'
import { f2 } from './util.js'
const Z1 = [[1.0, 0.8, 0.9, 1.1], [0.2, 0.3, 0.1, 0.4], [0.7, 0.6, 0.8, 0.5], [0.4, 0.5, 0.3, 0.6]]
const Z2 = [[-0.9, -1.0, -0.8, -1.1], [0.9, 0.8, 1.0, 0.7], [-0.2, -0.4, -0.3, -0.1], [-0.7, -0.6, -0.5, -0.8]]
const feats = ['f1', 'f2', 'f3', 'f4'], dims = ['d1', 'd2', 'd3', 'd4']
const y1 = 1, y2 = 0, d = 4
const lam = ref(0.5)
const sel = ref([true, true, false, false])
// keep exactly floor(lam*d) ones; when the count changes, re-pick dimensions at random
const k = computed(() => Math.floor(lam.value * d + 1e-9))
function refit(shuffle) {
  if (!shuffle && sel.value.filter(Boolean).length === k.value) return
  const idx = [...Array(d).keys()].sort(() => Math.random() - 0.5)
  sel.value = Array(d).fill(false).map((_, i) => idx.indexOf(i) < k.value)
}
const Zm = computed(() => Z1.map((r, i) => r.map((v, j) => (sel.value[j] ? v : Z2[i][j]))))
const tint = (s) => (i, j, v) => `rgba(${s === 1 ? '47,111,237' : '214,90,60'},${0.12 + 0.28 * Math.abs(v)})`
const mixBg = (i, j) => (sel.value[j] ? tint(1)(i, j, Z1[i][j]) : tint(2)(i, j, Z2[i][j]))
const sBg = (i, j, v) => (v ? 'rgba(47,111,237,.45)' : 'rgba(214,90,60,.45)')
const ym = computed(() => lam.value * y1 + (1 - lam.value) * y2)
</script>
<template>
  <div>
    <div class="ctl" style="max-width:520px"><label>λ_H</label><input type="range" min="0" max="1" step="0.05" v-model.number="lam" @input="refit(false)"><output>{{ f2(lam) }}</output></div>
    <div class="cols" style="margin-top:10px;align-items:flex-start">
      <div><div class="cap">mẫu 1 (y₁=1)</div><Mat :data="Z1" :rows="feats" :cols="dims" :bg="tint(1)" /></div>
      <div><div class="cap">mẫu 2 (y₂=0)</div><Mat :data="Z2" :rows="feats" :cols="dims" :bg="tint(2)" /></div>
      <div>
        <div class="cap">S_H (1 = từ mẫu 1) <button class="btn" @click="refit(true)">đổi chiều</button></div>
        <Mat :data="[sel.map(Number)]" :cols="dims" :bg="sBg" />
        <div class="cap" style="margin-top:8px">z_m</div><Mat :data="Zm" :rows="feats" :cols="dims" :bg="mixBg" />
      </div>
    </div>
    <div class="note" style="margin-top:10px">⌊λ_H·d⌋ = ⌊{{ f2(lam) }}×4⌋ = <b>{{ k }}</b> chiều lấy từ mẫu 1 → y_m = {{ f2(lam) }}×1 + {{ f2(1 - lam) }}×0 = <b>{{ f2(ym) }}</b></div>
  </div>
</template>

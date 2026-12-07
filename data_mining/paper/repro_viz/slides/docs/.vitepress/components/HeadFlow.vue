<script setup>
import { ref, computed } from 'vue'
import Mat from './Mat.vue'
import { f2 } from './util.js'
const Z = [[0.8, -0.4, 0.6, 0.2], [-0.3, 0.9, 0.1, -0.7], [0.5, 0.3, -0.8, 0.4], [0.1, -0.6, 0.7, 0.9]]
const feats = ['thu nhập', 'tuổi', 'trễ hạn', 'nợ'], dims = ['d1', 'd2', 'd3', 'd4']
const Wd = { bin: [[0.7, -0.4, 0.5, 0.6]], multi: [[0.9, -0.5, 0.6, 0.3], [-0.4, 0.8, 0.2, -0.6], [0.3, 0.1, -0.9, 0.7]] }
const wf = ref([1.2, 0.2, -0.9, 0.6]), a = ref(0.25), multi = ref(false)
const h = computed(() => dims.map((_, j) => Z.reduce((s, r, i) => s + wf.value[i] * r[j], 0)))
const pr = computed(() => h.value.map((v) => (v >= 0 ? v : a.value * v)))
const logit = computed(() => (multi.value ? Wd.multi : Wd.bin).map((r) => r.reduce((s, x, j) => s + x * pr.value[j], 0)))
const p = computed(() => {
  if (!multi.value) return [1 / (1 + Math.exp(-logit.value[0]))]
  const m = Math.max(...logit.value), e = logit.value.map((x) => Math.exp(x - m)), s = e.reduce((x, y) => x + y)
  return e.map((x) => x / s)
})
const outCols = computed(() => (multi.value ? ['lớp 1', 'lớp 2', 'lớp 3'] : ['·']))
const green = (i, j, v) => `rgba(22,135,90,${0.1 + 0.6 * v})`
</script>
<template>
  <div>
    <div class="cols" style="align-items:flex-start;gap:20px">
      <div class="ctl" style="flex:0 0 330px">
        <template v-for="(f, i) in feats" :key="f"><label>w_f {{ f }}</label><input type="range" min="-2" max="2" step="0.1" v-model.number="wf[i]"><output>{{ f2(wf[i]) }}</output></template>
        <label>P-ReLU a</label><input type="range" min="0" max="1" step="0.05" v-model.number="a"><output>{{ f2(a) }}</output>
        <div style="grid-column:1/-1"><button class="btn" :class="{ on: !multi }" @click="multi = false">C=1 sigmoid</button> <button class="btn" :class="{ on: multi }" @click="multi = true">C=3 softmax</button></div>
      </div>
      <div><div class="cap">z⁽ᴸ⁾ (f×d = 4×4)</div><Mat :data="Z" :rows="feats" :cols="dims" :scale="1" /></div>
    </div>
    <div class="cols" style="margin-top:8px">
      <div><div class="cap">① Linear_f → 1×d</div><Mat :data="h" :cols="dims" /></div>
      <div><div class="cap">② P-ReLU</div><Mat :data="pr" :cols="dims" /></div>
      <div><div class="cap">③ Linear_d → logit</div><Mat :data="logit" :cols="outCols" :scale="2" /></div>
      <div><div class="cap">④ {{ multi ? 'softmax' : 'sigmoid' }} → p</div><Mat :data="p" :cols="outCols" :bg="green" /></div>
    </div>
  </div>
</template>

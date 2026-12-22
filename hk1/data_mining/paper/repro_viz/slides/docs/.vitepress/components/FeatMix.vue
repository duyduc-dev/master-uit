<script setup>
import { ref, computed } from 'vue'
import { f2 } from './util.js'
const feats = ['thu nhập', 'tuổi', 'trễ hạn', 'nợ'], I = [0.60, 0.05, 0.20, 0.15]
const x1 = [8, 35, 0, 2], x2 = [3, 52, 4, 9]
const sel = ref([true, true, false, false])
const k = computed(() => sel.value.filter(Boolean).length)
const L = computed(() => I.reduce((s, v, i) => s + (sel.value[i] ? v : 0), 0) / I.reduce((a, b) => a + b))
const cut = computed(() => k.value / 4)
const xm = computed(() => x1.map((v, i) => (sel.value[i] ? v : x2[i])))
const c1 = 'rgba(47,111,237,.3)', c2 = 'rgba(214,90,60,.3)'
</script>
<template>
  <div class="cols" style="align-items:flex-start">
    <div style="flex:2">
      <table class="m">
        <tr><th></th><th v-for="(c, i) in feats" :key="c"><button class="btn" :class="{ on: sel[i] }" @click="sel[i] = !sel[i]">{{ c }}</button></th></tr>
        <tr><th>I(f_i)</th><td v-for="v in I" :key="v" style="background:rgba(120,120,120,.15)">{{ f2(v) }}</td></tr>
        <tr><th>x₁ (y₁=1)</th><td v-for="v in x1" :key="v" :style="{ background: c1 }">{{ v }}</td></tr>
        <tr><th>x₂ (y₂=0)</th><td v-for="v in x2" :key="v" :style="{ background: c2 }">{{ v }}</td></tr>
        <tr><th>x_m</th><td v-for="(v, i) in xm" :key="i" :style="{ background: sel[i] ? c1 : c2, fontWeight: 700 }">{{ v }}</td></tr>
      </table>
      <div class="cap">Bấm tên cột để đổi nguồn: sáng = từ x₁, tối = từ x₂</div>
    </div>
    <div style="flex:1.2">
      <div class="cap">trọng số của y₁ trong nhãn mới</div>
      <div class="bar"><span style="width:96px">Feat-Mix Λ</span><i :style="{ width: L * 150 + 'px', background: 'var(--acc)' }" /><b>{{ f2(L) }}</b></div>
      <div class="bar"><span style="width:96px">CutMix</span><i :style="{ width: cut * 150 + 'px', background: 'var(--warn)' }" /><b>{{ f2(cut) }}</b></div>
      <div class="cap">Λ = {{ I.filter((_, i) => sel[i]).map(f2).join(' + ') || '0' }} / 1.00 = {{ f2(L) }}<br>CutMix = {{ k }}/4 = {{ f2(cut) }}</div>
    </div>
  </div>
</template>

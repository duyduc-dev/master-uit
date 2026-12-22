<script setup>
import { computed } from 'vue'
import { f2, div } from './util.js'
// data: 1-D (row vector) or 2-D array. hlCols/hlRows: indexes kept bright; others are dimmed when any highlight is given.
const props = defineProps({
  data: Array, rowLabels: Array, colLabels: Array, title: String,
  color: Function, hlCols: Array, hlRows: Array, w: { type: Number, default: 52 }, scale: { type: Number, default: 2 }, plain: Boolean
})
const rows = computed(() => (Array.isArray(props.data[0]) ? props.data : [props.data]))
const dim = (i, j) => {
  const hc = props.hlCols, hr = props.hlRows
  if (!hc && !hr) return false
  return !((!hc || hc.includes(j)) && (!hr || hr.includes(i)))
}
const bg = (v, i, j) => (props.color ? props.color(v, i, j) : div(v, props.scale))
const txt = (v) => (typeof v === 'number' ? f2(v) : v)
</script>

<template>
  <div class="matwrap">
    <div v-if="title" class="mtitle" v-html="title"></div>
    <div class="mgrid" :style="{ gridTemplateColumns: `${rowLabels ? 'auto ' : ''}repeat(${rows[0].length}, ${w}px)` }">
      <template v-if="colLabels"><span v-if="rowLabels"></span><span v-for="(c, j) in colLabels" :key="'c'+j" class="clab">{{ c }}</span></template>
      <template v-for="(row, i) in rows" :key="i">
        <span v-if="rowLabels" class="rlab">{{ rowLabels[i] }}</span>
        <span v-for="(v, j) in row" :key="j" class="mc" :style="{ background: bg(v, i, j), opacity: dim(i, j) ? 0.25 : 1 }">{{ txt(v) }}</span>
      </template>
    </div>
  </div>
</template>

<style scoped>
.matwrap { display: inline-block; margin: 4px 14px 8px 0; vertical-align: top; }
.mtitle { font-size: 12.5px; margin-bottom: 4px; color: var(--vp-c-text-2); max-width: 340px; }
.mgrid { display: grid; gap: 3px; align-items: center; }
.mc { height: 26px; display: inline-flex; align-items: center; justify-content: center; border-radius: 4px; font: 12px var(--vp-font-family-mono); color: #14213D; transition: opacity .2s; }
.clab { font-size: 11.5px; text-align: center; color: var(--vp-c-text-2); }
.rlab { font-size: 12px; padding-right: 6px; color: var(--vp-c-text-2); white-space: nowrap; }
</style>

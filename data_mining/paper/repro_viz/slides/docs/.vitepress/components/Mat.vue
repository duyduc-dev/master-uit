<script setup>
import { heat, f2 } from './util.js'
// data: 2D array (rows of numbers); bg optional (i, j, v) => css colour
const props = defineProps({ data: Array, rows: { type: Array, default: () => [] }, cols: { type: Array, default: () => [] }, scale: { type: Number, default: 1.5 }, bg: Function })
const M = () => (Array.isArray(props.data[0]) ? props.data : [props.data])
</script>
<template>
  <table class="m">
    <tr v-if="cols.length"><th v-if="rows.length"></th><th v-for="c in cols" :key="c">{{ c }}</th></tr>
    <tr v-for="(r, i) in M()" :key="i">
      <th v-if="rows.length">{{ rows[i] }}</th>
      <td v-for="(v, j) in r" :key="j" :style="{ background: bg ? bg(i, j, v) : heat(v, scale) }">{{ typeof v === 'number' ? f2(v) : v }}</td>
    </tr>
  </table>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, useSlots, Comment, Text, Fragment } from 'vue'

const slots = useSlots()
const flat = (vs) => vs.flatMap((v) => (v.type === Fragment ? flat(v.children || []) : [v]))
const slides = () => flat(slots.default?.() || []).filter((v) => v.type !== Comment && v.type !== Text)
const count = computed(() => slides().length)
const idx = ref(0)
const scale = ref(1)

const go = (n) => { idx.value = Math.max(0, Math.min(count.value - 1, n)); try { history.replaceState(null, '', '#' + (idx.value + 1)) } catch {} }
const fit = () => { scale.value = Math.min(window.innerWidth / 1300, window.innerHeight / 740) }
const onKey = (e) => {
  if (e.target.tagName === 'INPUT') return
  if (['ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); go(idx.value + 1) }
  else if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); go(idx.value - 1) }
  else if (e.key === 'Home') go(0)
  else if (e.key === 'End') go(count.value - 1)
  else if (e.key === 'f') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.()
}
onMounted(() => {
  const h = parseInt(location.hash.slice(1)); if (h) idx.value = Math.max(0, Math.min(count.value - 1, h - 1))
  fit(); window.addEventListener('resize', fit); window.addEventListener('keydown', onKey)
})
onUnmounted(() => { window.removeEventListener('resize', fit); window.removeEventListener('keydown', onKey) })
const current = () => slides()[idx.value]
</script>

<template>
  <div class="deck-stage" :style="{ transform: `translate(-50%,-50%) scale(${scale})` }" @click.self="go(idx + 1)">
    <component :is="current()" :key="idx" />
  </div>
  <div class="deck-bar" :style="{ width: ((idx + 1) / count * 100) + '%' }" />
  <div class="deck-hint">{{ idx + 1 }} / {{ count }} · ← → chuyển slide · f toàn màn hình</div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { f2 } from './util.js'
const lam = ref(0.5)
const W = 560, H = 200, X0 = 18, X1 = 72
const sx = (x) => 40 + ((x - X0) / (X1 - X0)) * (W - 60)
const sy = (y) => H - 30 - y * (H - 60)
const trueR = (x) => (x < 22 ? 0.2 : x < 60 ? 0.8 : 0.3)
const a1 = 19, a2 = 68
const am = computed(() => lam.value * a1 + (1 - lam.value) * a2)
const ymix = computed(() => lam.value * 0 + (1 - lam.value) * 0)
const ok = computed(() => trueR(am.value) > 0.5)
const path = () => { let d = ''; for (let x = X0; x <= X1; x += 0.25) d += (d ? 'L' : 'M') + sx(x).toFixed(1) + ',' + sy(trueR(x)).toFixed(1); return d }
</script>

<template>
  <div class="demo">
    <h4>Ví dụ: Mixup trộn hai khách cùng bị từ chối</h4>
    <div class="note" style="margin-top:0">Khách A 19 tuổi và khách B 68 tuổi <b>đều bị từ chối</b> (nhãn 0). Mixup lấy trung bình hai khách để tạo một khách mới.</div>
    <svg :viewBox="`0 0 ${W} ${H}`" style="width:100%;max-width:620px;background:#fff;border-radius:6px">
      <path :d="path()" fill="none" stroke="#bbb" stroke-width="6" stroke-opacity="0.5" />
      <line :x1="sx(a1)" :x2="sx(a2)" :y1="sy(0.05)" :y2="sy(0.05)" stroke="#14213D" stroke-width="2" />
      <circle :cx="sx(a1)" :cy="sy(0.05)" r="7" fill="#E0524A" /><circle :cx="sx(a2)" :cy="sy(0.05)" r="7" fill="#E0524A" />
      <text :x="sx(a1)" :y="sy(0.05) + 22" font-size="11" text-anchor="middle">A: 19 tuổi</text><text :x="sx(a2)" :y="sy(0.05) + 22" font-size="11" text-anchor="middle">B: 68 tuổi</text>
      <circle :cx="sx(am)" :cy="sy(0.05)" r="8" :fill="ok ? '#13919F' : '#E0524A'" stroke="#14213D" stroke-width="2" />
      <text :x="sx(am)" :y="sy(0.05) - 14" font-size="12" text-anchor="middle" font-weight="700">khách lai: {{ Math.round(am) }} tuổi</text>
    </svg>
    <div class="row"><label style="min-width:130px">λ (phần lấy từ A) = <b>{{ f2(lam) }}</b></label><input type="range" min="0.05" max="0.95" step="0.01" v-model.number="lam" /></div>
    <div class="row">Khách lai {{ Math.round(am) }} tuổi, nhãn Mixup = <b>0</b> (từ chối).</div>
    <div class="row">Thực tế người {{ Math.round(am) }} tuổi: được duyệt khoảng <b>{{ Math.round(trueR(am) * 100) }}%</b> →
      <span :class="ok ? 'bad' : 'good'">{{ ok ? 'NHÃN SAI: mẫu tổng hợp nói "từ chối" nhưng đời thực thì thường được duyệt' : 'tạm khớp' }}</span></div>
    <div class="note">Vì quan hệ tuổi → duyệt vay không đều, trộn hai người ở hai đầu cho ra người ở giữa với nhãn sai. Đây là xung đột mà Hid-Mix và Feat-Mix tránh bằng cách không nội suy giá trị đặc trưng. Đường xám = quy luật thật (minh hoạ).</div>
  </div>
</template>

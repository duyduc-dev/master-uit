<script setup>
import { computed } from 'vue'
import StepShell from './StepShell.vue'
import Mat from './Mat.vue'
import { f2 } from './util.js'
const z = [1.0, -0.5, 0.8, 0.2]
const W1 = [[1.2, -0.8, 0.4, 0.0], [-0.6, 1.5, 0.3, 0.9], [0.8, 0.2, -1.1, 0.5], [0.3, -0.4, 0.7, 1.6]]
const b1 = [0.0, 0.1, -0.2, 0.3]
const W2 = [[0.9, 0.3, -0.2, 0.1], [0.2, -1.0, 0.5, 0.4], [-0.5, 0.6, 0.8, 0.0], [0.1, 0.2, -0.3, 1.2]]
const b2 = [0.1, 0.0, 0.2, -0.1]
const lin = (W, b) => W.map((row, k) => row.reduce((a, w, j) => a + w * z[j], 0) + b[k])
const a = computed(() => lin(W1, b1))
const g = computed(() => a.value.map(Math.tanh))
const v = computed(() => lin(W2, b2))
const out = computed(() => g.value.map((x, k) => x * v.value[k]))
const relu = computed(() => v.value.map((x) => Math.max(0, x)))
const dims = ['d1', 'd2', 'd3', 'd4']
const arith = (W, b, res) => W[0].map((w, j) => `${f2(w)}×${f2(z[j])}`).join(' + ') + ` + ${f2(b[0])} = ${f2(res[0])}`
const gateColor = (x) => { const t = Math.abs(x); const s = Math.round(240 - 150 * t); return `rgb(${s},${Math.round(235 - 60 * (1 - t))},${240 - 20 * (1 - t)})` }
const gateCol = (x) => `rgb(${Math.round(255 - 236 * Math.abs(x))},${Math.round(255 - 110 * Math.abs(x))},${Math.round(255 - 96 * Math.abs(x))})`
const steps = [
  { title: 'Đầu vào: một token z', what: 'Một đặc trưng (ví dụ điểm Toán của học sinh A) đã được biến thành <b>một vector 4 số</b> (d = 4). Mô hình có f token như vậy; GLU xử lý <b>từng token một</b>, độc lập nhau.' },
  { title: 'Nhánh cổng: nhân z với W₁', what: 'Tính <b>a = W₁·z + b₁</b>. Mỗi số của a là "điểm bật cổng" của chiều tương ứng. Chưa có gì bị tắt; mới chỉ là các số bất kỳ.' },
  { title: 'tanh biến điểm thành cổng', what: 'Áp <b>tanh</b> lên từng số của a: kết quả nằm trong (−1, 1). Gần <b>0</b> = cổng <b>đóng</b> (chặn), gần <b>±1</b> = cổng <b>mở</b> (cho qua, ±1 là giữ nguyên hoặc đảo dấu).' },
  { title: 'Nhánh giá trị: nhân z với W₂', what: 'Song song với nhánh cổng, tính <b>v = W₂·z + b₂</b>. Đây là "nội dung" sẽ được cổng lọc.' },
  { title: 'Nhân từng phần tử: z′ = cổng ⊙ giá trị', what: 'Mỗi chiều lấy <b>cổng × giá trị</b>. Chiều có cổng gần 0 gần như bị xoá; chiều có cổng gần ±1 được giữ. Đây là kết quả <b>z′</b> của khối GLU (Eq. 4).' },
  { title: 'So với FFN: không có cổng', what: 'FFN thường chỉ làm <b>ReLU(giá trị)</b>: số âm bị cắt về 0, số dương giữ nguyên, <b>không có cổng riêng từng chiều</b>. GLU linh hoạt hơn nên khớp được ranh giới bất quy tắc (vấn đề P3).' }
]
</script>

<template>
  <StepShell :steps="steps" v-slot="{ step }">
    <Mat :data="z" :colLabels="dims" title="<b>z</b> (token đầu vào)" />
    <template v-if="step >= 1"><Mat :data="a" :colLabels="dims" title="<b>a = W₁z + b₁</b> (điểm cổng)" /></template>
    <template v-if="step >= 2"><Mat :data="g" :colLabels="dims" :color="gateCol" title="<b>g = tanh(a)</b> (cổng, −1…1)" /></template>
    <template v-if="step >= 3"><Mat :data="v" :colLabels="dims" title="<b>v = W₂z + b₂</b> (giá trị)" /></template>
    <template v-if="step >= 4"><Mat :data="out" :colLabels="dims" title="<b>z′ = g ⊙ v</b> (kết quả GLU)" /></template>
    <template v-if="step === 5"><Mat :data="relu" :colLabels="dims" title="<b>ReLU(v)</b> (cách của FFN)" /></template>
    <div v-if="step === 1" class="note">Ví dụ chiều d1: {{ arith(W1, b1, a) }}</div>
    <div v-if="step === 2" class="note">Ví dụ d1: tanh({{ f2(a[0]) }}) = {{ f2(g[0]) }} → cổng {{ Math.abs(g[0]) > 0.6 ? 'MỞ' : Math.abs(g[0]) < 0.3 ? 'ĐÓNG' : 'mở một phần' }}. d2: tanh({{ f2(a[1]) }}) = {{ f2(g[1]) }}.</div>
    <div v-if="step === 3" class="note">Ví dụ d1: {{ arith(W2, b2, v) }}</div>
    <div v-if="step === 4" class="note">
      <div v-for="k in 4" :key="k">d{{ k }}: cổng {{ f2(g[k - 1]) }} × giá trị {{ f2(v[k - 1]) }} = <b>{{ f2(out[k - 1]) }}</b></div>
    </div>
    <div v-if="step === 5" class="note">
      <div v-for="k in 4" :key="k">d{{ k }}: GLU = <b class="good">{{ f2(out[k - 1]) }}</b> · FFN(ReLU) = <b class="bad">{{ f2(relu[k - 1]) }}</b></div>
    </div>
  </StepShell>
</template>

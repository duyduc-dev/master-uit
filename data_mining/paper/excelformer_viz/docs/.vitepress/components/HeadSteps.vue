<script setup>
import { ref, computed } from 'vue'
import StepShell from './StepShell.vue'
import Mat from './Mat.vue'
import { f2, sigmoid } from './util.js'
const names = ['Thu nhập', 'Tuổi', 'Trễ hạn', 'Mã KH'], dims = ['GK1', 'GK2', 'GK3']
const z = [[0.8, -0.5, 0.9], [0.2, -0.3, 0.4], [0.9, 0.1, 0.6], [-0.3, 0.7, 0.1]]
const Wf = [0.9, 0.2, 0.8, 0.02], bf = 0.1
const Wd = [1.0, -0.8, 0.7], bd = 0.05
const a = ref(0.25), dimSel = ref(0)
const h = computed(() => dims.map((_, k) => z.reduce((s, row, j) => s + Wf[j] * row[k], 0) + bf))
const hp = computed(() => h.value.map((x) => (x >= 0 ? x : a.value * x)))
const o = computed(() => hp.value.reduce((s, x, k) => s + Wd[k] * x, 0) + bd)
const p = computed(() => sigmoid(o.value))
const steps = [
  { title: 'Đầu vào: biểu diễn cuối cùng của khách A', what: 'Sau 3 khối SPA–GLU, khách <b>A</b> (thu nhập 25 triệu, 35 tuổi, trễ hạn 0 lần, mã KH 1021) có <b>4 hàng</b> (mỗi đặc trưng một hàng), mỗi hàng <b>3 số</b> = ý kiến của 3 "giám khảo". Việc cuối: <b>gộp 12 số này thành 1 xác suất duyệt vay</b>.' },
  { title: 'Linear_f: mỗi giám khảo tổng hợp 4 đặc trưng', what: 'Với từng giám khảo (từng cột), ta <b>cộng 4 đặc trưng có trọng số</b> W<sub>f</sub>. Mô hình đã học được: <b>Thu nhập (0.9)</b> và <b>Trễ hạn (0.8)</b> rất quan trọng, <b>Tuổi (0.2)</b> ít hơn, <b>Mã KH (0.02)</b> gần như bị bỏ qua. 4 hàng co thành <b>1 hàng</b>. Bấm chọn giám khảo để xem phép tính.' },
  { title: 'P-ReLU: ý kiến âm bị giảm nhẹ', what: 'Ý kiến <b>dương</b> giữ nguyên; ý kiến <b>âm</b> bị nhân với <b>a</b> (một hệ số nhỏ) để bớt ảnh hưởng. a = 0 thì ý kiến âm bị cắt hẳn (ReLU thường); a = 1 thì không đổi. Kéo thử để thấy.' },
  { title: 'Linear_d: tổng hợp 3 giám khảo', what: 'Mỗi giám khảo có một <b>trọng số tin cậy</b> W<sub>d</sub> (có thể âm). Cộng ý kiến có trọng số được <b>một số duy nhất</b> gọi là <b>logit</b>: dương lớn nghĩa là "nên duyệt", âm lớn nghĩa là "nên từ chối".' },
  { title: 'Sigmoid: đổi logit thành xác suất', what: 'Sigmoid ép logit vào khoảng 0–1 để thành <b>xác suất duyệt vay</b>. Trên 50% thì mô hình trả lời "duyệt". (Bài toán nhiều lớp thì dùng softmax; bài toán hồi quy dùng sigmoid theo paper.)' }
]
</script>

<template>
  <StepShell :steps="steps" v-slot="{ step }">
    <Mat :data="z" :rowLabels="names" :colLabels="dims" :hlCols="step === 1 ? [dimSel] : undefined" title="<b>Biểu diễn của khách A</b> (4 đặc trưng × 3 giám khảo)" />
    <template v-if="step === 1">
      <Mat :data="Wf.map((x) => [x])" :rowLabels="names" :colLabels="['W_f']" :w="46" title="<b>Trọng số W<sub>f</sub></b>" />
      <div class="row" style="margin-top:4px">Giám khảo:
        <button v-for="(d, k) in dims" :key="k" :style="{ background: dimSel === k ? '#13919F' : '', color: dimSel === k ? '#fff' : '' }" @click="dimSel = k">{{ d }}</button></div>
      <div class="note">{{ dims[dimSel] }}: {{ z.map((row, j) => `${f2(Wf[j])}×${f2(row[dimSel])}`).join(' + ') }} + {{ f2(bf) }} (bias) = <b>{{ f2(h[dimSel]) }}</b></div>
    </template>
    <template v-if="step >= 1"><Mat :data="h" :colLabels="dims" :w="64" title="<b>Ý kiến sau khi tổng hợp 4 đặc trưng</b>" /></template>
    <template v-if="step >= 2">
      <Mat :data="hp" :colLabels="dims" :w="64" title="<b>Sau P-ReLU</b>" />
      <div v-if="step === 2" class="row" style="margin-top:4px"><label style="min-width:60px">a = <b>{{ f2(a) }}</b></label><input type="range" min="0" max="1" step="0.05" v-model.number="a" /></div>
      <div v-if="step === 2" class="note"><span v-for="(x, k) in h" :key="k">{{ dims[k] }}: {{ x >= 0 ? `${f2(x)} ≥ 0 → giữ nguyên ${f2(x)}` : `${f2(x)} < 0 → ${f2(a)}×${f2(x)} = ${f2(hp[k])}` }}<br></span></div>
    </template>
    <div v-if="step >= 3" class="note">logit = {{ Wd.map((w, k) => `${f2(w)}×${f2(hp[k])}`).join(' + ') }} + {{ f2(bd) }} = <b>{{ f2(o) }}</b></div>
    <div v-if="step === 4" class="note">Xác suất duyệt = sigmoid({{ f2(o) }}) = <b class="good">{{ Math.round(p * 100) }}%</b> → mô hình trả lời: <b>{{ p > 0.5 ? 'DUYỆT' : 'TỪ CHỐI' }}</b>. Khách A thực tế được duyệt, nên dự đoán đúng.</div>
    <div v-if="step === 4" style="max-width:360px;background:#e5e9ee;border-radius:6px;height:16px;margin-top:6px;position:relative"><div :style="{ width: p * 100 + '%', background: '#13919F', height: '16px', borderRadius: '6px' }"></div><div style="position:absolute;left:50%;top:-2px;height:20px;border-left:2px dashed #14213D"></div></div>
  </StepShell>
</template>

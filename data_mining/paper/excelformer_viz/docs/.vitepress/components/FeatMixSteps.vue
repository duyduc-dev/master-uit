<script setup>
import { ref, computed } from 'vue'
import StepShell from './StepShell.vue'
import Mat from './Mat.vue'
import { f2, rng } from './util.js'
const names = ['Thu nhập', 'Tuổi', 'Trễ hạn', 'Mã KH']
const xa = ['25 tr', '35', '0 lần', '1021'], xb = ['8 tr', '52', '4 lần', '2047']
const I = [0.35, 0.15, 0.45, 0.05]
const lam = ref(0.5)
const order = ref([1, 3, 0, 2])
const f = 4
const k = computed(() => Math.floor(lam.value * f))
const sF = computed(() => { const s = Array(f).fill(0); order.value.slice(0, k.value).forEach((i) => (s[i] = 1)); return s })
const xm = computed(() => xa.map((v, i) => (sF.value[i] ? v : xb[i])))
const num = computed(() => I.reduce((a, v, i) => a + (sF.value[i] ? v : 0), 0))
const tot = I.reduce((a, b) => a + b, 0)
const Lam = computed(() => num.value / tot)
const y1 = 1, y2 = 0
const ymF = computed(() => Lam.value * y1 + (1 - Lam.value) * y2)
const lamF = computed(() => k.value / f)
const ymC = computed(() => lamF.value * y1 + (1 - lamF.value) * y2)
const takeA = computed(() => sF.value.map((s, j) => (s ? j : -1)).filter((j) => j >= 0))
const takeB = computed(() => sF.value.map((s, j) => (s ? -1 : j)).filter((j) => j >= 0))
const shuffle = () => { const a = [0, 1, 2, 3], r = rng(Math.floor(Math.random() * 1e9)); for (let i = 3; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] } order.value = a }
const draw = () => { lam.value = [0.25, 0.5, 0.75][Math.floor(Math.random() * 3)]; shuffle() }
const cA = () => '#9ccfd6', cB = () => '#f0d39a', cI = () => '#cdbfe3'
const cm = (v, i, j) => (sF.value[j] ? '#9ccfd6' : '#f0d39a')
const steps = [
  { title: 'Hai hồ sơ vay và độ quan trọng từng cột', what: '<b>A</b> được duyệt (nhãn 1), <b>B</b> bị từ chối (nhãn 0). Hàng <b>I</b> cho biết <b>cột nào ảnh hưởng nhiều tới kết quả</b> (tính từ dữ liệu huấn luyện bằng mutual information): <b>Trễ hạn 0.45</b> và <b>Thu nhập 0.35</b> quyết định nhiều nhất; <b>Mã khách hàng chỉ 0.05</b>, gần như vô nghĩa. Lần này ta trộn ngay trên <b>bảng gốc</b>.' },
  { title: 'Chọn các cột lấy từ hồ sơ A', what: 'Rút λ<sub>F</sub> (0.25 / 0.5 / 0.75), rồi chọn <b>k = ⌊λ<sub>F</sub> × 4⌋ cột ngẫu nhiên</b> lấy từ A; các cột còn lại lấy từ B. Mặc định đang chọn <b>Tuổi</b> và <b>Mã KH</b> từ A. Bấm "Chọn lại cột" để thử các lựa chọn khác.' },
  { title: 'Ghép cột thành hồ sơ lai', what: 'Cột nào lấy từ A thì chép giá trị của A, cột còn lại chép của B. Với lựa chọn mặc định, hồ sơ lai có <b>thu nhập thấp và trễ hạn 4 lần (của B)</b> nhưng tuổi và mã KH của A. Nhìn vào thì đây giống một hồ sơ <b>xấu</b>.' },
  { title: 'Tính Λ: phần "quan trọng" lấy từ A', what: '<b>Λ = (tổng I của các cột lấy từ A) ÷ (tổng I của mọi cột)</b>. Cột lấy từ A đang là Tuổi (0.15) và Mã KH (0.05), nên Λ rất nhỏ: hồ sơ lai chứa <b>rất ít "thông tin quyết định"</b> của A.' },
  { title: 'Nhãn mới dùng Λ, không đếm số cột', what: 'Feat-Mix gán nhãn theo Λ, nên hồ sơ lai (giống B ở những cột quan trọng) có nhãn <b>gần "từ chối"</b>. Cách đếm số cột (kiểu CutMix) coi mọi cột như nhau và cho nhãn <b>0.5</b> — vô lý với một hồ sơ trễ hạn 4 lần và thu nhập thấp. Bấm "Rút ngẫu nhiên" nhiều lần để thấy.' }
]
</script>

<template>
  <StepShell :steps="steps" v-slot="{ step }">
    <div v-if="step >= 1" class="row" style="margin-bottom:8px">
      <label style="min-width:60px">λ<sub>F</sub> = <b>{{ f2(lam) }}</b></label>
      <input type="range" min="0" max="1" step="0.25" v-model.number="lam" />
      <button @click="draw">Rút ngẫu nhiên</button><button @click="shuffle">Chọn lại cột</button>
    </div>
    <Mat :data="xa" :colLabels="names" :color="cA" :hlCols="step >= 1 && step < 3 ? takeA : undefined" :w="74" title="<b>Hồ sơ A</b> — được duyệt (nhãn 1)" />
    <Mat :data="xb" :colLabels="names" :color="cB" :hlCols="step >= 1 && step < 3 ? takeB : undefined" :w="74" title="<b>Hồ sơ B</b> — bị từ chối (nhãn 0)" />
    <Mat :data="I" :colLabels="names" :color="cI" :hlCols="step >= 3 ? takeA : undefined" :w="74" title="<b>I</b> — độ quan trọng của từng cột (tổng = 1)" />
    <div v-if="step === 1" class="note">k = ⌊{{ f2(lam) }} × {{ f }}⌋ = <b>{{ k }}</b> cột lấy từ A: <b>{{ names.filter((n, j) => sF[j]).join(', ') || '(không cột nào)' }}</b></div>
    <div v-if="step >= 2"><Mat :data="xm" :colLabels="names" :color="cm" :w="74" title="<b>Hồ sơ lai</b> (xanh = từ A, cam = từ B)" /></div>
    <div v-if="step === 3" class="note">Tử số = {{ I.filter((v, j) => sF[j]).map((x) => f2(x)).join(' + ') || '0' }} = <b>{{ f2(num) }}</b> (các cột lấy từ A); mẫu số = {{ f2(tot) }}.<br>Λ = {{ f2(num) }} ÷ {{ f2(tot) }} = <b class="good">{{ f2(Lam) }}</b></div>
    <div v-if="step === 4" class="note">
      <b>Feat-Mix</b>: nhãn = {{ f2(Lam) }}×1 + {{ f2(1 - Lam) }}×0 = <b class="good">{{ f2(ymF) }}</b> → mức duyệt {{ Math.round(ymF * 100) }}%<br>
      <b>Kiểu CutMix</b> (đếm {{ k }}/{{ f }} cột): nhãn = <b class="bad">{{ f2(ymC) }}</b> → mức duyệt {{ Math.round(ymC * 100) }}%
    </div>
  </StepShell>
</template>

<script setup>
import { ref, computed } from 'vue'
import StepShell from './StepShell.vue'
import Mat from './Mat.vue'
import { f2, rng } from './util.js'
const names = ['Thu nhập', 'Tuổi', 'Trễ hạn', 'Mã KH'], d = 6, f = 4
const g = rng(21)
const mk = () => Array.from({ length: f }, () => Array.from({ length: d }, () => +(g() * 2 - 1).toFixed(2)))
const z1 = mk(), z2 = mk()
const dims = Array.from({ length: d }, (_, j) => 'GK' + (j + 1))
const lam = ref(0.67)
const order = ref([4, 1, 5, 0, 3, 2])
const k = computed(() => Math.floor(lam.value * d))
const sh = computed(() => { const s = Array(d).fill(0); order.value.slice(0, k.value).forEach((i) => (s[i] = 1)); return s })
const S = computed(() => z1.map(() => sh.value))
const zm = computed(() => z1.map((r, i) => r.map((v, j) => (sh.value[j] ? v : z2[i][j]))))
const keep = computed(() => sh.value.map((s, j) => (s ? j : -1)).filter((j) => j >= 0))
const from2 = computed(() => sh.value.map((s, j) => (s ? -1 : j)).filter((j) => j >= 0))
const shuffle = () => { const a = [0, 1, 2, 3, 4, 5], r = rng(Math.floor(Math.random() * 1e9)); for (let i = d - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]] } order.value = a }
const draw = () => { lam.value = +(Math.sin((Math.PI * Math.random()) / 2) ** 2).toFixed(2); shuffle() }
const y1 = 1, y2 = 0
const ym = computed(() => lam.value * y1 + (1 - lam.value) * y2)
const c1 = () => '#9ccfd6', c2 = () => '#f0d39a'
const cm = (v, i, j) => (sh.value[j] ? '#9ccfd6' : '#f0d39a')
const cS = (v) => (v ? '#13919F' : '#E39A1B')
const steps = [
  { title: 'Hai hồ sơ vay, mỗi hồ sơ đã được biến thành ma trận', what: '<b>A</b> (được duyệt) và <b>B</b> (bị từ chối). Mô hình biến mỗi cột của hồ sơ thành <b>một hàng 6 số</b> (lớp embedding). Hình dung mỗi cột trong ma trận là ý kiến của <b>một "giám khảo"</b> (GK1…GK6) nhìn khách theo một cách riêng. Các số do mô hình tự học nên ta không đọc được từng số, chỉ cần biết: <b>mỗi cột = một giám khảo</b>.' },
  { title: 'Rút λ_H: giữ bao nhiêu giám khảo của A', what: 'λ<sub>H</sub> là <b>tỉ lệ ý kiến lấy từ A</b>, còn lại lấy từ B. Paper rút từ Beta(0.5, 0.5), nên hay ra gần 0 (gần như toàn B) hoặc gần 1 (gần như toàn A). Kéo thử hoặc bấm rút ngẫu nhiên.' },
  { title: 'Chọn ngẫu nhiên giám khảo nào lấy từ A', what: 'Số giám khảo lấy từ A là <b>k = ⌊λ<sub>H</sub> × 6⌋</b>. Chọn ngẫu nhiên k giám khảo và đánh dấu 1; còn lại là 0. Ví dụ [1,0,1,…] nghĩa là "GK1 và GK3 nghe từ A, GK2 nghe từ B". Vector này là <b>s<sub>h</sub></b>.' },
  { title: 'Áp cùng một lựa chọn cho cả 4 đặc trưng', what: 'Cùng s<sub>h</sub> được áp cho <b>cả 4 hàng</b> (Thu nhập, Tuổi, Trễ hạn, Mã KH) → ma trận S<sub>H</sub>. Ô xanh = lấy từ A, ô cam = lấy từ B. Nghĩa là <b>một giám khảo nghe A thì nghe A ở mọi đặc trưng</b>.' },
  { title: 'Ghép thành hồ sơ lai z_m', what: 'Ô xanh lấy số của A, ô cam lấy số của B. Đây là hồ sơ lai sẽ được đưa vào mô hình thay cho hồ sơ gốc. Chỉ có <b>ma trận embedding</b> bị trộn; bảng gốc (thu nhập, tuổi…) không bị động tới.' },
  { title: 'Trộn nhãn theo cùng tỉ lệ', what: 'Hồ sơ lai lấy <b>λ<sub>H</sub></b> ý kiến từ A (duyệt = 1) và phần còn lại từ B (từ chối = 0), nên nhãn là <b>"mức duyệt" nằm giữa 0 và 1</b>. Mô hình học dự đoán đúng con số này cho hồ sơ lai.' }
]
</script>

<template>
  <StepShell :steps="steps" v-slot="{ step }">
    <div v-if="step === 0" class="note" style="margin-top:0;margin-bottom:8px">
      <b>Hồ sơ A</b> (nhãn: <b>duyệt = 1</b>): thu nhập 25 triệu, 35 tuổi, trễ hạn 0 lần, mã KH 1021<br>
      <b>Hồ sơ B</b> (nhãn: <b>từ chối = 0</b>): thu nhập 8 triệu, 52 tuổi, trễ hạn 4 lần, mã KH 2047
    </div>
    <div v-if="step >= 1" class="row" style="margin-bottom:8px">
      <label style="min-width:60px">λ<sub>H</sub> = <b>{{ f2(lam) }}</b></label>
      <input type="range" min="0" max="1" step="0.01" v-model.number="lam" />
      <button @click="draw">Rút ngẫu nhiên Beta(0.5, 0.5)</button>
      <button v-if="step >= 2" @click="shuffle">Chọn lại giám khảo</button>
    </div>
    <Mat :data="z1" :rowLabels="names" :colLabels="dims" :color="c1" :hlCols="step >= 2 && step < 4 ? keep : undefined" title="<b>Hồ sơ A</b> (duyệt)" />
    <Mat :data="z2" :rowLabels="names" :colLabels="dims" :color="c2" :hlCols="step >= 2 && step < 4 ? from2 : undefined" title="<b>Hồ sơ B</b> (từ chối)" />
    <div v-if="step === 2" class="note">k = ⌊{{ f2(lam) }} × {{ d }}⌋ = <b>{{ k }}</b> giám khảo nghe từ A: <b>{{ dims.filter((n, j) => sh[j]).join(', ') || '(không ai)' }}</b>. s<sub>h</sub> = [{{ sh.join(', ') }}]</div>
    <div v-if="step === 3"><Mat :data="S" :rowLabels="names" :colLabels="dims" :color="cS" title="<b>S<sub>H</sub></b> (xanh đậm = lấy từ A, cam = lấy từ B)" /></div>
    <div v-if="step >= 4"><Mat :data="zm" :rowLabels="names" :colLabels="dims" :color="cm" title="<b>Hồ sơ lai</b> (xanh nhạt = số từ A, cam nhạt = số từ B)" /></div>
    <div v-if="step === 5" class="note">Nhãn = {{ f2(lam) }}×1 + {{ f2(1 - lam) }}×0 = <b class="good">{{ f2(ym) }}</b> → hồ sơ lai được dạy là "mức duyệt {{ Math.round(ym * 100) }}%".</div>
  </StepShell>
</template>

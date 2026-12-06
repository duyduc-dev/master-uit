<script setup>
import { ref, computed } from 'vue'
import StepShell from './StepShell.vue'
import { f2, rng } from './util.js'
const age = ref(40)
const W = 560, H = 270, X0 = 18, X1 = 72
const sx = (x) => 40 + ((x - X0) / (X1 - X0)) * (W - 60)
const sy = (y) => H - 30 - y * (H - 60)
const T1 = 22, T2 = 60, K = 1.3
const trueR = (x) => (x < T1 ? 0.2 : x < T2 ? 0.8 : 0.3)
const g1 = (x) => Math.tanh(K * (x - T1))
const g2 = (x) => Math.tanh(K * (x - T2))
const c = 0.25, v1 = 0.3, v2 = -0.25
const glu = (x) => c + v1 * g1(x) + v2 * g2(x)
const ffn = (x) => 0.2 + 0.02 * Math.max(0, x - 20) - 0.02 * Math.max(0, x - 50)
const path = (fn) => { let d = ''; for (let x = X0; x <= X1; x += 0.25) d += (d ? 'L' : 'M') + sx(x).toFixed(1) + ',' + sy(fn(x)).toFixed(1); return d }
const r = rng(5)
const dots = []
for (let a = 20; a <= 70; a += 5) dots.push({ a, y: Math.max(0.05, Math.min(0.95, trueR(a) + (r() - 0.5) * 0.12)) })
const ticks = [20, 30, 40, 50, 60, 70]
const steps = [
  { title: 'Bài toán: tuổi khách → khả năng được duyệt vay', what: 'Dữ liệu ngân hàng (minh hoạ): <b>dưới 22 tuổi</b> ít được duyệt (thu nhập chưa ổn định), <b>22–60 tuổi</b> được duyệt nhiều, <b>trên 60</b> lại ít (sắp nghỉ hưu). Quan hệ này <b>không đều</b>: có hai "bậc thang" ở tuổi 22 và 60. Cây quyết định xử lý dễ vì chỉ cần chẻ ở 2 ngưỡng đó.' },
  { title: 'FFN (ReLU) với 2 đơn vị: chỉ vẽ được đường gấp khúc', what: 'ReLU chỉ tạo đường <b>thẳng rồi gấp</b>. Với 2 đơn vị, đường đỏ chỉ uốn được 2 chỗ: đi lên rồi <b>phẳng mãi</b>, nên <b>sai ở tuổi cao</b> (dự đoán vẫn duyệt cao trong khi thực tế thấp). Đây là "lời giải quá trơn" (vấn đề P3).' },
  { title: 'GLU: mỗi đơn vị có một cổng', what: 'Cổng 1 = <b>tanh(1.3·(tuổi − 22))</b>: đóng (−1) khi dưới 22, mở (+1) khi trên 22. Cổng 2 tương tự nhưng đổi ở tuổi <b>60</b>. Kéo thanh tuổi để xem từng cổng chuyển trạng thái. Tanh làm cổng đổi <b>rất nhanh</b> quanh ngưỡng, giống một nhát chẻ của cây.' },
  { title: 'Cổng × giá trị, cộng lại → khớp bậc thang', what: 'Mỗi cổng nhân với một "giá trị" (+0.3 và −0.25) rồi cộng: <b>kết quả = 0.25 + 0.3·cổng1 − 0.25·cổng2</b>. Đường xanh bám sát hai bậc thang với đúng 2 đơn vị, trong khi ReLU với 2 đơn vị không làm được.' }
]
</script>

<template>
  <StepShell :steps="steps" v-slot="{ step }">
    <svg :viewBox="`0 0 ${W} ${H}`" style="width:100%;max-width:620px;background:#fff;border-radius:6px">
      <line :x1="40" :x2="W - 20" :y1="sy(0)" :y2="sy(0)" stroke="#ccd" /><line :x1="40" :x2="40" :y1="sy(1)" :y2="sy(0)" stroke="#ccd" />
      <text v-for="t in ticks" :key="t" :x="sx(t)" :y="H - 12" font-size="11" text-anchor="middle" fill="#667">{{ t }}</text>
      <text :x="W / 2" :y="H - 1" font-size="11" text-anchor="middle" fill="#667">tuổi khách hàng</text>
      <text x="6" :y="sy(1) + 4" font-size="10" fill="#667">100%</text><text x="12" :y="sy(0.5) + 4" font-size="10" fill="#667">50%</text><text x="18" :y="sy(0) + 4" font-size="10" fill="#667">0</text>
      <path :d="path(trueR)" fill="none" stroke="#bbb" stroke-width="6" stroke-opacity="0.5" />
      <circle v-for="d in dots" :key="d.a" :cx="sx(d.a)" :cy="sy(d.y)" r="4" fill="#14213D" />
      <template v-if="step === 1"><path :d="path(ffn)" fill="none" stroke="#E0524A" stroke-width="3" /></template>
      <template v-if="step === 2">
        <path :d="path((x) => (g1(x) + 1) / 2)" fill="none" stroke="#7B5EA7" stroke-width="2" stroke-dasharray="5 3" />
        <path :d="path((x) => (g2(x) + 1) / 2)" fill="none" stroke="#E39A1B" stroke-width="2" stroke-dasharray="5 3" />
        <text :x="sx(24)" :y="sy(0.12)" font-size="11" fill="#7B5EA7">cổng 1 (mở từ 22)</text>
        <text :x="sx(46)" :y="sy(0.55)" font-size="11" fill="#E39A1B">cổng 2 (mở từ 60)</text>
      </template>
      <template v-if="step === 3"><path :d="path(glu)" fill="none" stroke="#13919F" stroke-width="3.5" /></template>
      <line v-if="step >= 1" :x1="sx(age)" :x2="sx(age)" :y1="sy(1)" :y2="sy(0)" stroke="#7B5EA7" stroke-width="1" />
    </svg>
    <div class="note">Chấm đen = dữ liệu minh hoạ (tỉ lệ duyệt theo nhóm tuổi). Dải xám = quy luật thật. Đường đỏ/xanh do mình chọn tay để minh hoạ, không phải mô hình đã huấn luyện.</div>
    <div v-if="step >= 1" class="row"><label style="min-width:90px">Tuổi khách: <b>{{ age }}</b></label><input type="range" min="18" max="70" step="1" v-model.number="age" /></div>
    <div v-if="step === 1" class="note">Tuổi {{ age }}: FFN dự đoán duyệt <b class="bad">{{ Math.round(ffn(age) * 100) }}%</b> · thực tế khoảng <b>{{ Math.round(trueR(age) * 100) }}%</b></div>
    <div v-if="step === 2" class="note">Tuổi {{ age }}: cổng 1 = <b>{{ f2(g1(age)) }}</b> ({{ g1(age) > 0.5 ? 'MỞ' : g1(age) < -0.5 ? 'ĐÓNG' : 'đang chuyển' }}), cổng 2 = <b>{{ f2(g2(age)) }}</b> ({{ g2(age) > 0.5 ? 'MỞ' : g2(age) < -0.5 ? 'ĐÓNG' : 'đang chuyển' }})</div>
    <div v-if="step === 3" class="note">Tuổi {{ age }}: 0.25 + 0.3×({{ f2(g1(age)) }}) − 0.25×({{ f2(g2(age)) }}) = <b class="good">{{ f2(glu(age)) }}</b> → GLU dự đoán duyệt <b class="good">{{ Math.round(glu(age) * 100) }}%</b> · thực tế ≈ {{ Math.round(trueR(age) * 100) }}%</div>
  </StepShell>
</template>

---
layout: page
---

<Deck>

<Slide>
<h1>GLU · Prediction Head · Hid-Mix · Feat-Mix</h1>
<div class="sub">ExcelFormer: Semi-Permeable Attention and Data Augmentation for Tabular Deep Learning (Chen et al., KDD ’24)</div>
<div class="sub">Báo cáo tái hiện · Đặng Duy Đức (26848039) phụ trách: GLU (P3), Data Augmentation (P2), Prediction Head</div>
<div class="note" style="margin-top:auto">Số trong hình minh hoạ là số ví dụ, không phải trọng số đã huấn luyện. Phím ← → để chuyển slide.</div>
</Slide>

<Slide>
<h2>Bốn phần này nằm ở đâu trong mô hình</h2>
<div class="eq">bảng → tiền xử lý → embedding (GLU, Eq. 6) → [ SPA → GLU ] × 3 → Prediction Head → p
huấn luyện:  Feat-Mix (trên đầu vào x)  ·  Hid-Mix (sau embedding z⁽⁰⁾)</div>
<ul>
<li><b>P3</b> lời giải quá trơn → <b>GLU</b> thay FFN</li>
<li><b>P2</b> cần nhiều dữ liệu → <b>Hid-Mix</b>, <b>Feat-Mix</b> (chỉ khi huấn luyện)</li>
<li>Gộp f token thành một dự đoán → <b>Prediction Head</b> (Eq. 10)</li>
</ul>
</Slide>

<Slide>
<h2>GLU: cổng tanh thay cho FFN (§3.3)</h2>
<div class="eq">z′ = tanh( Linear₁(z) ) ⊙ Linear₂(z)                         (5)</div>
<ul>
<li>Nhánh tanh là <b>cổng</b> trong (−1, 1): gần 0 chặn, gần ±1 cho qua</li>
<li>Cổng dốc → đầu ra đổi đột ngột quanh một <b>ngưỡng</b>, giống một lần chia của cây quyết định</li>
<li>FFN (tuyến tính + ReLU) chỉ cho đường gấp khúc → lời giải quá trơn (P3). Chi phí GLU ≈ FFN</li>
</ul>
</Slide>

<Slide>
<h2>GLU: kéo w₁ để thấy cổng thành "nhát cắt"</h2>
<GluPlot />
</Slide>

<Slide>
<h2>GLU cũng nhúng từng cột thành token (Eq. 6)</h2>
<div class="eq">z_i = tanh( f_i·W_i,1 + b_i,1 ) ⊙ ( f_i·W_i,2 + b_i,2 )</div>
<GluToken />
<div class="sub">Mỗi cột có W, b riêng. Một số f_i → vector d chiều (ở đây d = 4).</div>
</Slide>

<Slide>
<h2>GLU: kết quả tái hiện không ủng hộ paper</h2>
<table class="m" style="font-size:22px">
<tr><th></th><th>48 bộ nhỏ (ta)</th><th>5 bộ lớn (ta)</th><th>Paper</th></tr>
<tr><th style="text-align:left">Baseline (không SPA/IAI/GLU)</th><td>3.55</td><td>4.20</td><td>4.31</td></tr>
<tr><th style="text-align:left">+ GLU riêng</th><td class="bad">4.06</td><td class="bad">5.80</td><td>3.71</td></tr>
<tr><th style="text-align:left">SPA + IAI</th><td>3.46</td><td class="good">1.60</td><td>2.45</td></tr>
<tr><th style="text-align:left">SPA + IAI + GLU (đầy đủ)</th><td>3.45</td><td>3.40</td><td>2.31</td></tr>
</table>
<div class="note warn">Hạng trung bình, thấp hơn là tốt hơn (Table 3). GLU xếp cuối ở cả hai nhóm; mô hình đầy đủ xếp 2 (nhỏ) và 3 (lớn), paper xếp 1. Lợi ích của GLU <b>không được tái hiện</b>.</div>
</Slide>

<Slide>
<h2>Prediction Head (§3.5)</h2>
<div class="eq">p = φ( Linear_d( P-ReLU( Linear_f( z⁽ᴸ⁾ ) ) ) )                   (10)</div>
<ul>
<li>Vào: z⁽ᴸ⁾ ∈ ℝ^(f×d). Ra: C đầu ra (C=1 nhị phân/hồi quy, C=số lớp cho đa lớp)</li>
<li><b>Linear_f</b> trộn f đặc trưng · <b>Linear_d</b> thu gọn chiều embedding</li>
<li><b>φ</b>: softmax (đa lớp) hoặc sigmoid (còn lại)</li>
</ul>
<div class="note warn">Minh hoạ kế tiếp tính f→1 rồi d→C như code công bố (có LayerNorm giữa hai lớp, trả logit thô). Eq. 10 không nêu kích thước trung gian.</div>
</Slide>

<Slide>
<h2>Prediction Head: chạy bằng số</h2>
<HeadFlow />
</Slide>

<Slide>
<h2>Vì sao cần Data Augmentation (§3.4)</h2>
<ul>
<li>DNN cần nhiều mẫu hơn GBDT (P2)</li>
<li>Mixup/CutMix cho <b>nhãn không đáng tin</b> khi nhãn bảng bất quy tắc</li>
<li>ExcelFormer: hai biến thể, chỉ dùng khi huấn luyện, chọn <b>một</b> cho mỗi bộ dữ liệu</li>
</ul>
<div class="cols">
<div class="note"><b>Hid-Mix</b><br>trộn sau embedding, hoán đổi <b>chiều</b> của z⁽⁰⁾<br>nhãn theo tỉ lệ chiều λ_H</div>
<div class="note"><b>Feat-Mix</b><br>trộn ở đầu vào, hoán đổi <b>cột</b> của x<br>nhãn theo <b>độ quan trọng</b> I(f_i)</div>
</div>
</Slide>

<Slide>
<h2>Hid-Mix: hoán đổi chiều embedding (Eq. 7)</h2>
<div class="eq">z_m = S_H ⊙ z₁ + (1−S_H) ⊙ z₂ ,   y_m = λ_H·y₁ + (1−λ_H)·y₂ ,   λ_H ~ Beta(α_H, α_H)</div>
<HidMix />
</Slide>

<Slide>
<h2>Feat-Mix: hoán đổi cột, nhãn theo độ quan trọng (Eq. 8–9)</h2>
<div class="eq">x_m = s_F ⊙ x₁ + (1−s_F) ⊙ x₂ ,   Λ = Σ_{i∈chọn} I(f_i) / Σ_i I(f_i)</div>
<FeatMix />
<div class="note">Ví dụ báo cáo: I = (0.60, 0.05, 0.20, 0.15), lấy 2 cột đầu → <b>Λ = 0.65</b>, CutMix chỉ 0.50. Bỏ cột "thu nhập" thì Λ tụt dù vẫn lấy 3/4 cột.</div>
</Slide>

<Slide>
<h2>Data Augmentation: kết quả tái hiện (Table 4)</h2>
<table class="m" style="font-size:20px">
<tr><th></th><th>48 nhỏ</th><th>5 lớn</th><th>Paper</th></tr>
<tr><th style="text-align:left">FTT – None</th><td>3.35</td><td>3.40</td><td>3.28</td></tr>
<tr><th style="text-align:left">FTT – Mixup</th><td class="good">2.91</td><td>3.00</td><td class="bad">3.80</td></tr>
<tr><th style="text-align:left">FTT – Feat-Mix</th><td>2.86</td><td>3.00</td><td>2.50</td></tr>
<tr><th style="text-align:left">FTT – Hid-Mix</th><td>2.88</td><td>2.40</td><td>2.24</td></tr>
<tr><th style="text-align:left">ExcelFormer – None</th><td>3.25</td><td>3.00</td><td>3.68</td></tr>
<tr><th style="text-align:left">ExcelFormer – Feat-Mix</th><td class="good">2.71</td><td>3.40</td><td>2.38</td></tr>
<tr><th style="text-align:left">ExcelFormer – Hid-Mix</th><td>2.93</td><td class="good">2.00</td><td>2.36</td></tr>
</table>
<div class="note warn">Feat-Mix và Hid-Mix xếp cao trên bộ nhỏ, khớp paper. Lệch: Mixup trên FTT tốt hơn không dùng DA trong thí nghiệm của ta (2.91 vs 3.35); paper báo ngược lại (3.80 vs 3.28).</div>
</Slide>

<Slide>
<h2>Tóm tắt</h2>
<ul>
<li><b>GLU</b>: cổng tanh tạo "ngưỡng" như cây; <span class="bad">lợi ích không tái hiện</span></li>
<li><b>Prediction Head</b>: Linear_f → P-ReLU → Linear_d → sigmoid/softmax</li>
<li><b>Hid-Mix</b>: hoán đổi chiều embedding, nhãn theo λ_H</li>
<li><b>Feat-Mix</b>: hoán đổi cột đầu vào, nhãn theo độ quan trọng; <span class="good">tái hiện được</span> trên bộ nhỏ</li>
</ul>
<div class="note warn">Giới hạn: chỉ 48 bộ nhỏ và 5–6 bộ lớn do phần cứng; đọc kết quả như xu hướng, không phải kết luận chung.</div>
</Slide>

</Deck>

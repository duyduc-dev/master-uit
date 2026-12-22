# Report content: GLU (P3), Data Augmentation (P2), Prediction Head

Short draft for Sections 3.3–3.5 of *Reproducing ExcelFormer* (same content as `report_full/main.tex`).

**Ghi chú cho bạn (tiếng Việt, không đưa vào báo cáo)**
- Phương trình đánh số tiếp từ (4), vì báo cáo đã dùng (1)–(3) cho SPA và IAI.
- Chỉ còn 1 hình (`feat_mix.png`, nền trong suốt). Các hình đã bỏ (`glu.png`, `head_numeric.png`, `hid_mix.png`, `feat_mix_vs_cutmix.png`, `head_paper_vs_code.png`) vẫn còn trong `report_fig/` nếu cần lại.
- Các câu về "released code" đã đối chiếu với `demo/excelformer`; nhóm chưa chạy lại thực nghiệm phần này.
- Kết quả thực nghiệm (GLU, Feat-Mix, Hid-Mix) nằm ở Section 4.3, không lặp lại ở đây.

---

## 3.3 Gated Linear Unit (GLU)

Tabular targets are often irregular functions of the features, and trees fit them by splitting with many thresholds. The two-layer FFN of a standard Transformer has limited fitting capability and yields over-smooth predictions (problem P3). ExcelFormer replaces it with a gated linear unit,

$$
z' = \tanh\big(\mathrm{Linear}_1(z)\big) \odot \mathrm{Linear}_2(z), \tag{4}
$$

where $\odot$ is the element-wise product. The $\tanh$ branch is a gate in $(-1,1)$ that switches each output on or off, so the unit can change its behaviour sharply around a threshold; the paper uses $\tanh$ instead of the sigmoid of the original GLU. GLU has two linear layers like the FFN, so the cost is similar. GLU also embeds each feature $f_i$ into a token $\mathbf z_i\in\mathbb R^d$, replacing the usual linear embedding:

$$
\mathbf z_i = \tanh\big(f_i W_{i,1}+b_{i,1}\big)\odot\big(f_i W_{i,2}+b_{i,2}\big), \tag{5}
$$

with separate learnable $W_{i,1},W_{i,2}\in\mathbb R^{1\times d}$ and $b_{i,1},b_{i,2}\in\mathbb R^{d}$ for every feature. In the released code, Eq. (4) is one linear layer $d\to 2d$ split into $(a,b)$ and combined as $a\odot\tanh(b)$, and the attenuated initialization of Eq. (3) is also applied to it.

---

## 3.4 Data Augmentation

DNNs need more samples than GBDTs and degrade on small tables (problem P2). Mixup interpolates two samples and their labels, but the irregular target function makes the interpolated label unreliable; CutMix swaps features but labels by their count, so uninformative features distort it. ExcelFormer proposes two variants, used only in training.

*Hid-Mix* acts on embeddings after the embedding layer. For two samples with embeddings $z^{(0)}_1,z^{(0)}_2\in\mathbb R^{f\times d}$ and labels $y_1,y_2$, it exchanges embedding dimensions:

$$
z^{(0)}_m = S_H\odot z^{(0)}_1 + (\mathbb 1_H - S_H)\odot z^{(0)}_2,\quad
y_m = \lambda_H\,y_1 + (1-\lambda_H)\,y_2, \tag{6}
$$

where $S_H\in\{0,1\}^{f\times d}$ repeats one binary vector $s_h$ with $\lfloor\lambda_H d\rfloor$ ones over all $f$ rows and $\lambda_H\sim\mathrm{Beta}(\alpha_H,\alpha_H)$. For example, with $d=4$ and $\lambda_H=0.75$, three dimensions come from sample 1, one from sample 2, and $y_m=0.75\,y_1+0.25\,y_2$.

*Feat-Mix* swaps whole input features and weights the labels by feature importance:

$$
x_m = s_F\odot x_1 + (\mathbb 1_F - s_F)\odot x_2,\quad
y_m = \Lambda\,y_1 + (1-\Lambda)\,y_2, \tag{7}
$$

$$
\Lambda = \frac{\sum_{i:\,s_F^{(i)}=1} I(\mathbf f_i)}{\sum_{i=1}^{f} I(\mathbf f_i)}, \tag{8}
$$

where $s_F\in\{0,1\}^f$ has $\lfloor\lambda_F f\rfloor$ ones, $\lambda_F\sim\mathrm{Beta}(\alpha_F,\alpha_F)$, and $I(\cdot)$ is the mutual information of Eq. (2). $\Lambda$ is the share of importance taken from $x_1$; without it ($\Lambda=\lambda_F$) the scheme reduces to CutMix. Feat-Mix also uses fewer feature interactions, which matches the purpose of IAI (Section 3.2). Figure 1 gives an example. The two schemes can be applied in sequence, but the authors find a single one per dataset works better; the loss is computed against the mixed label.

In the released code the masks are not exactly $\lfloor\lambda d\rfloor$ or $\lfloor\lambda f\rfloor$ ones: a rate is drawn from $\mathrm{Beta}(0.5,0.5)$ and each dimension or feature is selected independently. The mutual information is computed once on the training split and normalized to sum to one. The partner sample is a random permutation inside the mini-batch. Figure 4(b) of the original paper divides by 3 where Eq. (8) uses the sum, so we follow Eq. (8).

![Feat-Mix example with feature importance](report_fig/feat_mix.png)

*Figure 1. Feat-Mix with importances $(0.60,0.05,0.20,0.15)$. Taking Math and ID from sample 1 gives $\Lambda=0.65$ and $y_m=0.35$; CutMix would give $0.50$.*

---

## 3.5 Prediction Head

After the last block, $z^{(L)}\in\mathbb R^{f\times d}$ holds one token per feature. The head fuses the $f$ tokens and maps them to $C$ outputs:

$$
p = \phi\Big(\mathrm{Linear}_d\big(\text{P-ReLU}(\mathrm{Linear}_f(z^{(L)}))\big)\Big), \tag{9}
$$

where $\mathrm{Linear}_f$ mixes the features ($W_f\in\mathbb R^{f\times C}$), $\mathrm{Linear}_d$ reduces the embedding dimension, and P-ReLU has a learned negative slope. $C$ is the number of classes with softmax $\phi$ for multi-class tasks, and $C=1$ with sigmoid $\phi$ for binary classification and regression.

The released code reduces the dimensions in the opposite order. A linear layer over the feature axis ($f\to1$, one weight $a_j$ per feature shared by all dimensions) gives $u_k=\sum_{j=1}^{f}a_j z^{(L)}_{jk}+b$, followed by layer normalization, P-ReLU and a linear layer $d\to C$. It returns raw logits: binary cross-entropy with logits, cross-entropy, or mean squared error is applied directly, so regression outputs have no sigmoid, unlike Eq. (9). For example, with $f=4$ and $d=2$, features combined into $u=[0.75,-0.81]$ become $[1.00,-1.00]$ after layer normalization, $[1.00,-0.25]$ after P-ReLU (slope $0.25$), logit $1.00$ after the last layer, and $p=0.73$ after the sigmoid.


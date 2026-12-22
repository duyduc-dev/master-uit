import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

BG, INK, GREY = "#F4F5F7", "#2B2F36", "#7A828C"
TEAL, PURPLE, ORANGE, NAVY = "#13919F", "#7B5EA7", "#E39A1C", "#14213D"
FEM, MAL, NEU = "#C8541B", "#2F5FA0", "#13919F"
plt.rcParams["font.family"] = "DejaVu Sans"


def canvas():
    fig = plt.figure(figsize=(8.4, 4.42), dpi=220, facecolor=BG)
    return fig


def box(ax, x, y, w, h, color, lines, fc=None, tc="white", fs=(10.5, 8.8), lw=0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.6", fc=fc or color,
                                ec=color, lw=lw, zorder=2))
    n = len(lines)
    for i, t in enumerate(lines):
        yy = y + h / 2 + (n - 1) * 2.6 - i * 5.2
        ax.text(x + w / 2, yy, t, ha="center", va="center", color=tc, fontsize=fs[0] if i == 0 else fs[1],
                fontweight="bold" if i == 0 else "normal", zorder=3)


def arr(ax, p, q, color=GREY, lw=2.2, ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=14, color=color, lw=lw, linestyle=ls,
                                 shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={rad}", zorder=1))


# ---------------------------------------------------------------- A: training
def box2(ax, x, y, w, h, color, lines, sizes):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.6", fc=color, ec=color, zorder=2))
    n = len(lines)
    gap = 4.3
    for i, (t, fs, bold) in enumerate(zip(lines, sizes, [True] + [False] * (n - 1))):
        ax.text(x + w / 2, y + h / 2 + (n - 1) * gap / 2 - i * gap, t, ha="center", va="center", color="white",
                fontsize=fs, fontweight="bold" if (bold or t.startswith("ví dụ")) else "normal", zorder=3)


fig = canvas()
fig.text(0.03, 0.945, "LÚC HUẤN LUYỆN: gộp hai điểm phạt để chỉnh BA", fontsize=11.5, fontweight="bold", color=INK, va="center")
ax = fig.add_axes([0.02, 0.04, 0.96, 0.84])
ax.set_xlim(0, 100)
ax.set_ylim(0, 52)
ax.axis("off")
ax.text(50, 50, "L = α·L$_{cd}$ + (1 − α)·L$_{ba}$      (α theo code = 0,3)", ha="center", va="center", color=INK, fontsize=9.5)
box2(ax, 1, 21, 17, 14, ORANGE, ["BA", "đoán phần", "thiên kiến"], [13, 8.6, 8.6])
box2(ax, 27, 30, 36, 15, TEAL, ["L$_{ba}$ · bước 2", "thiên kiến ảnh và chữ đã giống nhau chưa?", "ví dụ: KL = 0,0401"], [10.5, 7.6, 8.4])
box2(ax, 27, 10, 36, 15, PURPLE, ["L$_{cd}$ · bước 3", "sau khử còn ghép đúng và công bằng không?", "ví dụ: cross-entropy = 0,8286"], [10.5, 7.6, 8.4])
arr(ax, (18.4, 31), (26.6, 37))
arr(ax, (18.4, 25), (26.6, 18))
arr(ax, (63.4, 37.5), (69.5, 37.5), TEAL)
arr(ax, (63.4, 17.5), (69.5, 17.5), PURPLE)
ax.text(68.2, 41.4, "× (1 − α)", ha="center", va="center", color=TEAL, fontsize=9.5, fontweight="bold")
ax.text(67.0, 21.3, "× α", ha="center", va="center", color=PURPLE, fontsize=9.5, fontweight="bold")
box2(ax, 71, 17, 28, 22, NAVY, ["L = tổng điểm phạt", "0,3 × 0,8286", "+ 0,7 × 0,0401", "≈ 0,277"], [10, 9, 9, 11])
ax.plot([85, 85], [17, 5], color=GREY, lw=1.8, ls=(0, (4, 3)), zorder=0)
ax.plot([85, 9.5], [5, 5], color=GREY, lw=1.8, ls=(0, (4, 3)), zorder=0)
arr(ax, (9.5, 5), (9.5, 20.6), GREY, lw=1.8, ls=(0, (4, 3)))
ax.text(47, 7.0, "chỉnh BA cho L nhỏ lại, rồi lặp lại với batch tiếp theo", ha="center", va="center", color=GREY, fontsize=8.3)
fig.savefig("step4_train.png", facecolor=BG)
plt.close(fig)

# ---------------------------------------------------------------- B: inference
fig = canvas()
fig.text(0.03, 0.945, "LÚC SỬ DỤNG: vector gốc trừ phần thiên kiến BA đoán", fontsize=11.5, fontweight="bold", color=INK, va="center")
ax = fig.add_axes([0.03, 0.07, 0.62, 0.83])
ax.set_xlim(-0.12, 1.0)
ax.set_ylim(-0.12, 0.98)
ax.set_aspect("equal")
ax.axis("off")
ax.plot([0], [0], "o", color="black", ms=5, zorder=6)
ax.text(0.015, -0.075, "gốc tọa độ", fontsize=7.5, color=GREY)
ax.add_patch(Circle((0.5, 0.1), 0.065, fc="#DCE7EE", ec="none", zorder=0))


def vec(p, q, color, lw=2.6, ls="-", ms=15, z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw, linestyle=ls,
                                 shrinkA=0, shrinkB=0, zorder=z))


f_t, b_t = np.array([0.8, 0.6]), np.array([0.3, 0.5])
f_p, b_p = np.array([0.6, 0.8]), np.array([0.1, 0.7])
clean = np.array([0.5, 0.1])
vec((0, 0), f_t, FEM)
vec((0, 0), f_p, MAL)
vec((0, 0), b_t, GREY, lw=1.7, ls=(0, (4, 3)), ms=11)
vec((0, 0), b_p, GREY, lw=1.7, ls=(0, (4, 3)), ms=11)
vec(tuple(f_t), tuple(clean), FEM, lw=1.8, ls=(0, (1.5, 2.2)), ms=12)
vec(tuple(f_p), tuple(clean), MAL, lw=1.8, ls=(0, (1.5, 2.2)), ms=12)
vec((0, 0), tuple(clean), NEU, lw=3.0, ms=17, z=5)
ax.text(f_t[0] + 0.02, f_t[1] - 0.025, "f(t)  câu nữ\n(0,8 ; 0,6)", color=FEM, fontsize=8.5, fontweight="bold", ha="left", va="top")
ax.text(f_p[0] + 0.02, f_p[1] + 0.01, "f(t′)  câu nam\n(0,6 ; 0,8)", color=MAL, fontsize=8.5, fontweight="bold", ha="left", va="center")
ax.text(b_t[0] - 0.04, b_t[1] - 0.03, "BA(f(t))\n(0,3 ; 0,5)", color=GREY, fontsize=8, ha="right", va="center")
ax.text(b_p[0] - 0.02, b_p[1] + 0.02, "BA(f(t′))\n(0,1 ; 0,7)", color=GREY, fontsize=8, ha="right", va="center")
ax.text(0.5, -0.045, "φ̄(t) = φ̄(t′) = (0,5 ; 0,1)\nphần không thiên kiến", color=NEU, fontsize=8.5, fontweight="bold", ha="center", va="top")
ax.text(0.76, 0.34, "− BA(f(t))", color=FEM, fontsize=8, ha="left", rotation=0)
ax.text(0.61, 0.60, "− BA(f(t′))", color=MAL, fontsize=8, ha="left")
fig.text(0.68, 0.84, "Chỉ cần hai việc", fontsize=9.5, fontweight="bold", color=INK)
lines = [("1.", "đưa câu hoặc ảnh qua CLIP"), ("2.", "trừ phần BA đoán")]
for i, (n, t) in enumerate(lines):
    fig.text(0.68, 0.76 - i * 0.075, f"{n} {t}", fontsize=8.6, color=INK)
fig.text(0.68, 0.55, "Không cần:", fontsize=9, fontweight="bold", color=GREY)
for i, t in enumerate(["câu đối chứng t′", "hàng đợi", "hai loss"]):
    fig.text(0.68, 0.48 - i * 0.065, f"• {t}", fontsize=8.6, color=GREY)
fig.text(0.68, 0.19, "φ̄(t) = f(t) − BA(f(t))\nψ̄(v) = g(v) − BA(g(v))", fontsize=8.8, color=NAVY, fontweight="bold", va="center")
fig.savefig("step4_infer.png", facecolor=BG)
plt.close(fig)
print("ok")

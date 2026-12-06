import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle

W, H = 1004, 964
plt.rcParams["font.family"] = "DejaVu Sans"
fig = plt.figure(figsize=(W / 200, H / 200), dpi=200)
fig.patch.set_alpha(0)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(H, 0)
ax.axis("off")
ax.patch.set_alpha(0)

GREY, TEXT = "#C8CBD0", "#555B63"
ORG, BLUE, RED, SLATE = "#C0693F", "#2F5AA8", "#E04B4B", "#8793A8"
O, N = (494, 832), (494, 384)


def arrow(p, q, color, lw, ms, z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw,
                                 shrinkA=0, shrinkB=0, zorder=z))


ax.plot([494, 494], [100, 832], color=GREY, lw=2, zorder=0)
ax.plot([72, 940], [832, 832], color=GREY, lw=2, zorder=0)
ax.text(30, 57, "f(t) = φ(t) + φ̄(t)", fontsize=12, fontweight="bold", color="#1F2328", va="center", ha="left")
ax.text(514, 112, "nội dung không thiên kiến ↑", fontsize=10.5, color=TEXT, va="center")
ax.text(494, 293, "N: điểm không thiên kiến", fontsize=10.5, color=TEXT, va="center", ha="center")
arrow(O, (192, 390), ORG, 3.2, 26)
arrow(O, (806, 390), BLUE, 3.2, 26)
arrow(O, (494, 400), SLATE, 5.5, 32)
arrow(N, (205, 384), RED, 4.5, 24, z=4)
arrow(N, (792, 384), RED, 4.5, 24, z=4)
ax.add_patch(Circle(N, 11, fc="white", ec="#222", lw=2.5, zorder=6))
ax.plot([494], [832], "o", color="black", ms=8, zorder=6)
ax.text(138, 342, "f(t)", fontsize=12.5, fontweight="bold", color=ORG, ha="center", va="center")
ax.text(858, 340, "f(t′)", fontsize=12.5, fontweight="bold", color=BLUE, ha="center", va="center")
ax.text(344, 438, 'φ(t) "nữ"', fontsize=12.5, color=RED, ha="center", va="center")
ax.text(646, 438, 'φ(t′) "nam"', fontsize=12.5, color=RED, ha="center", va="center")
ax.text(514, 806, "gốc O", fontsize=10.5, color=TEXT, va="center")
ax.text(936, 868, "hướng giới tính (thiên kiến) →", fontsize=10.5, color=TEXT, ha="right", va="center")
ax.text(30, 912, "Mũi tên xám φ̄ (từ O lên N): phần không thiên kiến,", fontsize=10, fontweight="bold",
        color=SLATE, va="center", ha="left")
ax.text(30, 946, "giống nhau cho t và t′", fontsize=10, fontweight="bold", color=SLATE, va="center", ha="left")
fig.savefig("pic7_new.png", dpi=200, transparent=True)
print(plt.imread("pic7_new.png").shape)

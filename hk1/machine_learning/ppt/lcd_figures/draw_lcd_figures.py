import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
from matplotlib.lines import Line2D

TAU = 0.3
BG, INK, GREY = "#F4F5F7", "#2B2F36", "#7A828C"
GREEN, ORANGE, BLUE, ANS = "#1B8A2A", "#C8541B", "#2F5FA0", "#555B63"
plt.rcParams["font.family"] = "DejaVu Sans"
a = 55.0
IMG = np.array([31.9, 112.0, -15.4])                  # ảnh 1, 2, 3 (solved so the answer is 70/20/10)


def u(deg):
    r = np.radians(deg)
    return np.array([np.cos(r), np.sin(r)])


IMGV = np.array([u(x) for x in IMG])


def dist(v):
    z = IMGV @ v / TAU
    z = np.exp(z - z.max())
    return z / z.sum()


def pct(d):
    r = np.round(d * 100).astype(int)
    assert r.sum() == 100, r
    return r


ANSWER = u(a)
STATES = {
    "before": dict(f=(60.93, 0.843), m=(70.0, 1.0), pf="0,0268", pm="0,1348",
                   head="TRƯỚC KHI HỌC: mỗi câu lệch theo một kiểu"),
    "after": dict(f=(57.0, 1.0), m=(53.0, 1.0), pf="0,0021", pm="0,0020",
                  head="SAU KHI HỌC VỚI L$_{cd}$: hai câu cùng gần đáp án"),
}


def arrow(ax, vec, color, lw=2.6, ls="-", z=3, ms=16):
    ax.add_patch(FancyArrowPatch((0, 0), tuple(vec), arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw,
                                 linestyle=ls, shrinkA=0, shrinkB=0, zorder=z))


def make(key, out):
    st = STATES[key]
    fig = plt.figure(figsize=(8.4, 4.42), dpi=220, facecolor=BG)
    fig.text(0.03, 0.945, st["head"], fontsize=11.5, fontweight="bold", color=INK, va="center")
    ax = fig.add_axes([0.02, 0.06, 0.52, 0.83])
    ax.set_xlim(-0.55, 1.12)
    ax.set_ylim(-0.42, 1.12)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([0], [0], "o", color="black", ms=5, zorder=6)
    for i, (v, ang) in enumerate(zip(IMGV, IMG), 1):
        arrow(ax, v, GREEN, lw=1.7, ms=11, z=2)
        dx, dy, ha = {1: (0.03, -0.02, "left"), 2: (-0.02, 0.03, "right"), 3: (0.02, -0.07, "right")}[i]
        ax.text(v[0] + dx, v[1] + dy, f"ảnh {i}", color=GREEN, fontsize=9.5, fontweight="bold", ha=ha, va="center")
    arrow(ax, ANSWER, ANS, lw=1.8, ls=(0, (4, 3)), ms=11, z=4)
    f, m = st["f"][1] * u(st["f"][0]), st["m"][1] * u(st["m"][0])
    arrow(ax, f, ORANGE, lw=2.8 if key == "before" else 2.2, ms=15 if key == "before" else 12, z=5)
    arrow(ax, m, BLUE, lw=2.8 if key == "before" else 2.2, ms=15 if key == "before" else 12, z=5)
    handles = [Line2D([0], [0], color=ANS, lw=1.8, ls=(0, (4, 3))),
               Line2D([0], [0], color=ORANGE, lw=2.8), Line2D([0], [0], color=BLUE, lw=2.8)]
    ax.legend(handles, ["đáp án: f(t) của CLIP gốc", "câu nữ sau khử: φ̄(t)", "câu nam sau khử: φ̄(t′)"],
              loc="lower left", bbox_to_anchor=(-0.02, -0.02), fontsize=8, frameon=False, labelcolor=INK, handlelength=2.2)
    if key == "after":
        x0, x1, y0, y1 = 0.50, 0.65, 0.76, 0.88
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec="#9AA1AA", lw=1.0, zorder=1))
        ins = fig.add_axes([0.385, 0.62, 0.135, 0.255])
        ins.set_facecolor("white")
        for s in ins.spines.values():
            s.set_color("#9AA1AA")
        ins.set_xlim(x0, x1)
        ins.set_ylim(y0, y1)
        ins.set_xticks([])
        ins.set_yticks([])
        for vec, col, lab, dx, dy, ha in ((ANSWER, ANS, "đáp án", -0.008, 0.004, "right"),
                                          (f, ORANGE, "câu nữ", -0.008, 0.012, "right"),
                                          (m, BLUE, "câu nam", 0.0, -0.014, "center")):
            ins.plot(vec[0], vec[1], "o", color=col, ms=6, zorder=4)
            ins.text(vec[0] + dx, vec[1] + dy, lab, color=col, fontsize=7.5, fontweight="bold", ha=ha, va="center")
        ins.set_title("phóng to đầu 3 mũi tên", fontsize=7, color=GREY, pad=2)
    rows = [("Đáp án (CLIP gốc)", ANS, dist(ANSWER), None),
            ("Câu nữ sau khử", ORANGE, dist(f), st["pf"]),
            ("Câu nam sau khử", BLUE, dist(m), st["pm"])]
    fig.text(0.585, 0.885, "Câu khớp với mỗi ảnh mẫu bao nhiêu %", fontsize=8.5, fontweight="bold", color=INK)
    for (title, col, d, pen), top in zip(rows, [0.795, 0.535, 0.275]):
        p = pct(d)
        bx = fig.add_axes([0.60, top - 0.165, 0.29, 0.14])
        bx.set_facecolor(BG)
        bars = bx.bar([1, 2, 3], p, color=col, width=0.62)
        bx.set_ylim(0, 100)
        bx.set_xticks([1, 2, 3])
        bx.set_xticklabels(["ảnh 1", "ảnh 2", "ảnh 3"], fontsize=7.5, color=GREEN, fontweight="bold")
        bx.set_yticks([])
        for sp in ("top", "right", "left"):
            bx.spines[sp].set_visible(False)
        bx.spines["bottom"].set_color("#B8BEC6")
        bx.tick_params(axis="x", length=0, pad=2)
        for b, val in zip(bars, p):
            bx.text(b.get_x() + b.get_width() / 2, val + 4, f"{val}%", ha="center", fontsize=8, color=INK, fontweight="bold")
        fig.text(0.60, top - 0.005, title, fontsize=8.5, fontweight="bold", color=col)
        fig.text(0.905, top - 0.085, f"bị phạt\n{pen}" if pen else "đáp án\ncần bám", fontsize=8.5,
                 fontweight="bold", color=col, ha="left", va="center")
    fig.savefig(out, facecolor=BG)
    plt.close(fig)
    print(out, pct(dist(f)).tolist(), pct(dist(m)).tolist())


make("before", "lcd_before.png")
make("after", "lcd_after.png")

import io, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/System/Library/Fonts/Helvetica.ttc"


def fit_size(text, width):
    lo, hi = 10, 80
    for _ in range(14):
        mid = (lo + hi) / 2
        w = ImageFont.truetype(FONT, int(round(mid))).getlength(text)
        lo, hi = (mid, hi) if w < width else (lo, mid)
    return int(round(lo))


def text_bbox(arr, win, mode):
    x0, y0, x1, y1 = win
    reg = arr[y0:y1, x0:x1].astype(int)
    if mode == "grey":
        mask = ((reg.max(axis=2) - reg.min(axis=2)) < 30) & (reg.max(axis=2) < 190)
    else:  # darker than the local background
        bg = reg[1, 1]
        mask = (np.abs(reg - bg).sum(axis=2) > 90)
    ys, xs = np.nonzero(mask)
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max(), y0 + ys.max()), mask


def replace(im, win, old, new, align, color, mode="grey", keep_saturated=False):
    arr = np.asarray(im).copy()
    (bx0, by0, bx1, by1), _ = text_bbox(arr, win, mode)
    bg = tuple(int(v) for v in arr[win[1] + 1, win[0] + 1])
    size = fit_size(old, bx1 - bx0 + 1)
    pad = 3
    reg = arr[by0 - pad:by1 + pad + 1, bx0 - pad:bx1 + pad + 1].astype(int)
    if keep_saturated:       # keep coloured arrows that cross the text, only wipe the grey text
        wipe = ((reg.max(axis=2) - reg.min(axis=2)) < 45) & (np.abs(reg - np.array(bg)).sum(axis=2) > 12)
    else:
        wipe = np.ones(reg.shape[:2], dtype=bool)
    sub = arr[by0 - pad:by1 + pad + 1, bx0 - pad:bx1 + pad + 1]
    sub[wipe] = bg
    out = Image.fromarray(arr)
    d = ImageDraw.Draw(out)
    f = ImageFont.truetype(FONT, size)
    cy = (by0 + by1) / 2
    if align == "center":
        d.text(((bx0 + bx1) / 2, cy), new, font=f, fill=color, anchor="mm")
    else:
        d.text((bx0, cy), new, font=f, fill=color, anchor="lm")
    print(f"  {old!r} -> {new!r} size {size} bbox {(bx0, by0, bx1, by1)}")
    return out


def run(src, dst, jobs):
    im = Image.open(src).convert("RGB")
    for j in jobs:
        im = replace(im, **j)
    im.save(dst)


GREY = (102, 102, 102)
for n, f in ((9, "x/img_s9_910.png"), (10, "x/img_s10_911.png")):
    print("slide", n)
    run(f, f"fixed_s{n}.png", [
        dict(win=(880, 535, 1140, 585), old='"nurse" trung lập', new='"nurse" không thiên kiến', align="center",
             color=GREY, keep_saturated=True),
        dict(win=(1250, 755, 1590, 805), old='phần trung lập "nurse"', new='phần không thiên kiến "nurse"', align="left",
             color=GREY),
    ])
print("slide 17")
BOX = (227, 233, 240)
run("x/img_s17_919.png", "fixed_s17.png", [
    dict(win=(150, 966, 490, 996), old="phần trung lập", new="phần không thiên kiến", align="center", color=(102, 102, 102), mode="bg"),
    dict(win=(780, 966, 1120, 996), old="phần trung lập", new="phần không thiên kiến", align="center", color=(102, 102, 102), mode="bg"),
    dict(win=(1400, 966, 1780, 996), old="phần trung lập", new="phần không thiên kiến", align="center", color=(102, 102, 102), mode="bg"),
])

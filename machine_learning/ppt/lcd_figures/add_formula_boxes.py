import copy, re, sys
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

src, dst = sys.argv[1], sys.argv[2]
prs = Presentation(src)
formula_tmpl = next(s for s in prs.slides[13].shapes if s.name == "Formula")        # deck's own formula box style
X, W = 9.30, 3.45


def runs(par, text, size, bold=False, italic=False, font="Arial", color=None):
    """Add text to a paragraph; L_ba / L_cd get a real subscript."""
    for part in re.split(r"(L_(?:ba|cd))", text):
        if not part:
            continue
        for t, sub in ([("L", False), (part[2:], True)] if part.startswith("L_") else [(part, False)]):
            r = par.add_run()
            r.text = t
            f = r.font
            f.size, f.bold, f.italic, f.name = Pt(size), bold, italic, font
            if color:
                f.color.rgb = RGBColor.from_string(color)
            else:
                f.color.theme_color = MSO_THEME_COLOR.TEXT_2
            if sub:
                r._r.get_or_add_rPr().set("baseline", "-25000")


def textbox(slide, name, y, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, x=X, w=W):
    """paras: [[(text, size, kwargs), ...], ...]  one list of runs per paragraph"""
    b = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    b.name = name
    tf = b.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, runs_ in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(3)
        for text, size, kw in runs_:
            runs(p, text, size, **kw)
    return b


def formula_box(slide, name, y, h, lines, size):
    shape = copy.deepcopy(formula_tmpl._element)
    slide.shapes._spTree.append(shape)
    box = slide.shapes[-1]
    box.name = name + " box"
    box.left, box.top, box.width, box.height = Inches(X), Inches(y), Inches(W), Inches(h)
    textbox(slide, name, y + 0.05, h - 0.1, [[(t, size, dict(font="Cambria"))] for t in lines],
            align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, x=X + 0.1, w=W - 0.2)


def rebuild(slide, spec):
    old = next(s for s in slide.shapes if s.name.startswith("TextBox"))
    old._element.getparent().remove(old._element)
    y = 1.55
    textbox(slide, "Câu dẫn", y, 0.6, [[(spec["intro"], 14, {})]])
    y += 0.68
    formula_box(slide, "Công thức", y, spec["fh"], spec["formula"], spec["fsize"])
    y += spec["fh"] + 0.12
    textbox(slide, "Chú thích ký hiệu", y, spec["lh"],
            [[(sym, 12, dict(bold=True)), (" " + txt, 12, {})] for sym, txt in spec["legend"]])
    y += spec["lh"] + 0.08
    textbox(slide, "Ví dụ số", y, spec["eh"],
            [[(spec["ex_head"], 13, dict(bold=True))]] + [[(t, spec["ex_size"], dict(font="Cambria"))] for t in spec["ex"]])
    y += spec["eh"] + 0.06
    textbox(slide, "Kết", y, 0.5, [[(spec["end"], 12.5, {})]] + [[(spec["note"], 10.5, dict(italic=True, color="5A6B82"))]])


SPECS = {
    "train": dict(
        intro="Mỗi batch, BA bị chấm bằng hai điểm phạt rồi cộng lại:",
        formula=["L = α · L_cd + (1 − α) · L_ba"], fh=0.75, fsize=19,
        legend=[("α ∈ [0, 1]:", "trọng số (0,3 theo code của tác giả)"),
                ("L_cd:", "điểm phạt bước 3, khử và giữ alignment"),
                ("L_ba:", "điểm phạt bước 2, căn chỉnh thiên kiến")], lh=1.30,
        ex_head="Ví dụ số:", ex=["L = 0,3 × 0,8286 + 0,7 × 0,0401", "   = 0,2486 + 0,0281 ≈ 0,277"], ex_size=14, eh=1.0,
        end="BA được chỉnh để L nhỏ lại, rồi lặp lại với batch sau.",
        note="0,0401 ở slide 8; 0,8286 ở slide 11."),
    "infer": dict(
        intro="Khi sử dụng, lấy vector CLIP trừ phần BA đoán:",
        formula=["φ̄(t) = f(t) − BA( f(t) )", "ψ̄(v) = g(v) − BA( g(v) )"], fh=1.05, fsize=17,
        legend=[("f(t), g(v):", "vector CLIP của câu, của ảnh"),
                ("BA(·):", "phần thiên kiến mà BA đoán"),
                ("φ̄, ψ̄:", "vector đã khử, không còn thiên kiến")], lh=1.22,
        ex_head="Ví dụ số (giả định):", ex=["câu nữ:  (0,8 ; 0,6) − (0,3 ; 0,5) = (0,5 ; 0,1)", "câu nam: (0,6 ; 0,8) − (0,1 ; 0,7) = (0,5 ; 0,1)"], ex_size=12, eh=0.95,
        end="Hai câu ra cùng một phần không thiên kiến.",
        note="Số trong ví dụ là giả định."),
}
pics = [s for s in prs.slides if any(sh.name == "Hình minh họa Bước 4" for sh in s.shapes)]
assert len(pics) == 2, len(pics)
rebuild(pics[0], SPECS["train"])
rebuild(pics[1], SPECS["infer"])
prs.save(dst)

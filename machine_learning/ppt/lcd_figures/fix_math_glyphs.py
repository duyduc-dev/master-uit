import copy, re, sys
from pptx import Presentation
from pptx.oxml.ns import qn

src, dst = sys.argv[1:3]
prs = Presentation(src)
MATH = "∈∉⟨⟩‖𝒬𝒱𝒯"
SPLIT = re.compile(f"([{MATH}]+)")
done = []


def set_math_font(r_el):
    rpr = r_el.find(qn("a:rPr"))
    if rpr is None:
        rpr = r_el.makeelement(qn("a:rPr"), {})
        r_el.insert(0, rpr)
    latin = rpr.find(qn("a:latin"))
    if latin is None:
        latin = rpr.makeelement(qn("a:latin"), {})
        # schema order: fills/effects first, then latin, ea, cs, sym, then hyperlinks etc.
        after = [c for c in rpr if c.tag in (qn("a:ln"), qn("a:noFill"), qn("a:solidFill"), qn("a:gradFill"),
                                              qn("a:blipFill"), qn("a:pattFill"), qn("a:grpFill"), qn("a:effectLst"),
                                              qn("a:effectDag"), qn("a:highlight"), qn("a:uLnTx"), qn("a:uLn"),
                                              qn("a:uFillTx"), qn("a:uFill"))]
        (after[-1].addnext(latin) if after else rpr.insert(0, latin))
    latin.set("typeface", "Cambria Math")
    prev = latin
    for tag in ("a:ea", "a:cs"):
        el = rpr.find(qn(tag))
        if el is None:
            el = rpr.makeelement(qn(tag), {})
            prev.addnext(el)
        el.set("typeface", "Cambria Math")
        prev = el


def fix_paragraph(p, where):
    for r in list(p.runs):
        if not SPLIT.search(r.text):
            continue
        parts = [x for x in SPLIT.split(r.text) if x]
        anchor = r._r
        for i, part in enumerate(parts):
            new = copy.deepcopy(r._r)
            new.find(qn("a:t")).text = part
            rpr = new.find(qn("a:rPr"))
            if rpr is not None:
                rpr.attrib.pop("err", None)
            if SPLIT.fullmatch(part):
                set_math_font(new)
            anchor.addnext(new)
            anchor = new
        r._r.getparent().remove(r._r)
        done.append(f"{where}: {r.text!r}")


for n, slide in enumerate(prs.slides, 1):
    for sh in slide.shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                fix_paragraph(p, f"slide {n} · {sh.name}")
        if sh.has_table:
            for row in sh.table.rows:
                for c in row.cells:
                    for p in c.text_frame.paragraphs:
                        fix_paragraph(p, f"slide {n} · bảng")
print("\n".join(done))
prs.save(dst)

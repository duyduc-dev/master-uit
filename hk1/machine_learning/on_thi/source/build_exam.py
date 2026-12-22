"""Run with venv/bin/python build_exam.py from on_thi/source."""
import os, re, random, tempfile, subprocess, json
from pathlib import Path
import markdown

root = Path(__file__).resolve().parent
os.chdir(root)
out = root.parent / 'cau_hoi'
out.mkdir(exist_ok=True)
# Reuse the project's Markdown and KaTeX placeholder conversion.
helpers = Path('build_qa.py').read_text()
exec(helpers[helpers.index('def mathify'):helpers.index('def build(')])

css = """
@page {size:A4; margin:17mm 16mm 17mm;
@top-left {content:'MÁY HỌC    /    THUẬT TOÁN VÀ LÝ THUYẾT';font: bold 8pt Arial;color:#15716e}
@bottom-left {content:'LABEL';font:9pt Arial;color:#435974}
@bottom-right {content:counter(page) '   /   ' counter(pages);font:9pt Arial;color:#435974}}
body{font:11pt/1.46 Arial,sans-serif;color:#182b40;margin:0}
h1,h2,h3,p{margin:0 0 6pt}
h1{font-size:21pt;letter-spacing:-.4pt}
h2{font-size:15pt;border-top:2pt solid #15716e;padding-top:7pt;break-after:avoid}
h3{font-size:11pt;color:#15716e;break-after:avoid}
small{font-size:9pt;color:#49617a}
b,strong{color:#113e63}
section+section{break-before:page}
article{break-inside:avoid;margin:9pt 0;padding-bottom:7pt;border-bottom:.5pt solid #c7d5de}
aside{background:#eff6f6;border-left:2pt solid #15716e;padding:5pt 8pt;margin:5pt 0}
table{border-collapse:collapse;margin:7pt 0 11pt;width:100%;text-align:center;font-size:10pt;break-inside:avoid}
th,td{border:.6pt solid #acc1cf;padding:3pt}
th{background:#e3eff3}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:4pt 12pt;margin-top:5pt}
.line{height:7mm;border-bottom:.6pt dotted #91a8b8}
.katex{font-size:1.04em}
.old{font-size:10.3pt}.old article{margin:6pt 0;padding-bottom:3pt}
.old aside p:last-child{margin-bottom:0}
.old ul{margin:4pt 0}
.photos{display:flex;gap:10pt;justify-content:center;margin:6pt}
.photos div{width:190pt;height:174pt;overflow:hidden;position:relative}
.photos img{width:450pt;position:absolute;left:-122pt}
"""
def export(file, label, body):
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        js="""const katex=require('katex');
        const data=JSON.parse(require('fs').readFileSync(0,'utf8'));
        process.stdout.write(JSON.stringify(data.map(([t,d])=>katex.renderToString(t,{displayMode:d,strict:false,output:'html'}))))"""
        formulas=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(stores).encode()))

        body=re.sub(r'§§(\d+)§§',lambda m: formulas[int(m[1])],body)
        page=d/'exam.html'
        page.write_text(f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>{label}</title><link rel="stylesheet" href="{root.as_uri()}/node_modules/katex/dist/katex.min.css"><style>{css.replace("LABEL",label)}</style><body>{body}</body></html>')
        subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-first-run','--no-pdf-header-footer',f'--user-data-dir={d}/profile',f'--print-to-pdf={d}/out.pdf',page.as_uri()],check=True)
        (out/file).write_bytes((d/'out.pdf').read_bytes())

def key(answers, width, blank=False):
    h='<table>'
    for i in range(0,len(answers),width):
        row=answers[i:i+width]
        h+='<tr>'+''.join(f'<th>{j}</th>' for j in range(i+1,i+len(row)+1))+'</tr>'
        h+='<tr>'+''.join('<td>'+('&nbsp;' if blank else a)+'</td>' for a in row)+'</tr>'
    return h+'</table>'

def old():
    blocks=re.split(r'(?m)^@@ ',Path('qa/QY1.md').read_text())[1:]
    intro=blocks[0].split('\n',1)[1]
    items={}
    keys=['—']*40
    photo=next((root.parents[1]/'last_years').glob('1797142539312*')).as_uri()
    for block in blocks[1:]:
        meta,t=block.strip().split('\n',1) if '\n' in block.strip() else ('H','')
        if meta.startswith('H'):continue
        tag,num=meta[3:].split(' #')
        n=int(num)
        if meta.startswith('MC'):
            q,a=t.split('\n= ')
            k,why=a.split(' | ')
            keys[n-1]=k+('*' if n in [3,16,25,34] else '')
            parts=q.split('\n')
            fig=''
            if n==16:
                fig='<div class="photos">'+''.join(f'<div><img style="top:-{y}pt" src="{photo}"></div>' for y in (76,299))+'</div>'
            items[n]=f'<article><b>Câu {n}.</b> '+conv(parts[0],True)+fig+''.join('<div>'+conv(x,True)+'</div>' for x in parts[1:])+f'<aside><b>{k} · </b>'+conv(why,True)+'</aside></article>'
        else:
            q,a=t.split('\n---\n')
            keys[n-1]='TL'
            pts=tag.split()[-2]
            items[n]=f'<article><h3>Câu {n} · {pts} điểm</h3>'+conv(q)+'<aside>'+conv(a)+'</aside></article>'
    h='<div class="old"><section><h1>Đề năm ngoái · Lời giải đối chiếu</h1>'+conv(intro)+key(keys,10)
    h+='<p><b>TL</b> là tự luận. Dấu * chỉ câu cần lưu ý về quy ước hoặc bản in. Dấu gạch chỉ câu thiếu ảnh.</p><h2>PCA</h2>'
    for i in range(1,41):
        if i in (17,18):continue
        title={5:'Hồi quy tuyến tính và đa thức',11:'Bias, variance và nhiễu',16:'Phân lớp Gauss',21:'Hàm mất mát và số tham số',24:'Các thuật toán tối ưu',31:'Phương trình Bellman và quy hoạch động',35:'Monte Carlo và TD(0)',37:'Giá trị tối ưu và Q-learning',39:'Cập nhật trọng số của hàm Q',40:'Mạng perceptron cho XNOR'}.get(i)
        if title:h+=f'<h2>{title}</h2>'
        if i==19:h+='<p><b>Câu 17–18.</b> Thiếu trang 6. Cần hình biên phân lớp để phân biệt các mô hình.</p>'
        h+=items[i]
    assert len(items)==38
    export('De_nam_ngoai_LoiGiai.pdf','Đề năm ngoái   /   Lời giải tham khảo',h+'</section></div>')

def new():
    refs=[0,2,25,39,58,72,96,109,122,153,165,178,195,206,236,243,309,320]
    def ref(b):return f'<small>Bài {b} · PDF tr. {refs[int(b)]}</small>'
    rng=random.Random(2026)
    positions=[0,1,2,3]*9
    rng.shuffle(positions)
    answers=[]
    pages=[]
    sols=[]
    for row in Path('de/De_nam_nay.md').read_text().splitlines():
        if row.startswith('## '):
            pages.append(f'<h2>{row[3:]}</h2>')
            continue
        b,q,*opts,why=row.split(' | ')
        assert len(set(opts))==4
        n=len(answers)+1
        right=opts.pop(0)
        rng.shuffle(opts)
        opts.insert(positions[n-1],right)
        k='ABCD'[opts.index(right)]
        answers.append(k)
        pages[-1]+=f'<article><b>Câu {n}.</b> '+conv(q,True)+'<div class="grid">'+''.join(f'<div><b>{a}.</b> '+conv(x,True)+'</div>' for a,x in zip('ABCD',opts))+'</div></article>'
        sols.append(f'<article><b>{n} · {k}</b> &nbsp;{ref(b)}<br>'+conv(why,True)+'</article>')
    assert len(answers)==35
    h='<section><h1>Đề thi thử 2026</h1><p><b>90 phút &nbsp; / &nbsp; 10 điểm</b> &nbsp; · &nbsp; Họ và tên ......................................................................</p><p>Chọn một đáp án mỗi câu từ 1 đến 35 (0,2 điểm/câu). Câu 36–40 cần trình bày cách làm (3 điểm). Có thể dùng tài liệu giấy khi luyện tập.</p>'+key(answers,7,True)
    h+='<h2>Phân bổ thời gian gợi ý</h2><p><b>45 phút</b> &nbsp; Làm trắc nghiệm. Đánh dấu câu cần tính lại và ghi lựa chọn vào bảng.</p><p><b>35 phút</b> &nbsp; Làm tự luận. Ghi công thức trước khi thay số và kiểm tra điểm trên biên.</p><p><b>10 phút</b> &nbsp; Kiểm tra dấu của gradient, hệ số chuẩn hóa và số câu đã trả lời.</p></section>'
    h+=''.join('<section>'+p+'</section>' for p in pages)
    s='<section><h1>Đề thi thử 2026 · Đáp án</h1><p>35 câu × 0,2 điểm = 7 điểm. Phần tự luận 3 điểm. Số trang là trang bắt đầu bài trong ON_THI_TONG_HOP_1_FILE.pdf, tính từ bìa.</p>'+key(answers,7)
    for i,a in enumerate(sols):
        if i in (6,16,26):s+=f'</section><section><h2>Giải thích · Câu {i+1}–{min(35,i+10)}</h2>'
        s+=a
    blocks=Path('de/De_nam_nay_TL.md').read_text().split('@@ ')[1:]
    assert len(blocks)==5
    s+='</section>'
    for i,block in enumerate(blocks,36):
        meta,body=block.strip().split('\n',1)
        pts,b,title=meta.split(' | ')
        q,sol=body.split('\n---\n')
        if i in (36,39): h+='<section><h2>Tự luận · Trình bày cách làm</h2>'
        if i in (36,40): s+='<section><h2>Tự luận · Hướng dẫn chấm</h2>'
        head=f'<h3>Câu {i} &nbsp; / &nbsp; {title} &nbsp; · &nbsp; {pts} điểm</h3>'
        h+='<article>'+head+conv(q)+'<div class="line"></div>'*{36:6,37:6,38:6,39:6,40:14}[i]+'</article>'
        s+='<article>'+head+ref(b)+conv(sol)+'</article>'
        if i in (38,40): h+='</section>'
        if i in (39,40): s+='</section>'
    export('De_nam_nay_DeBai.pdf','2026   /   Đề luyện tập',h)
    export('De_nam_nay_LoiGiai.pdf','2026   /   Đáp án và hướng dẫn chấm',s)

if __name__=='__main__':
    old()
    stores.clear()
    new()

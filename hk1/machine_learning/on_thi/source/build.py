import re,sys,json,glob,subprocess,os,html,markdown
S=os.path.dirname(os.path.abspath(__file__)); os.chdir(S); OUT=os.path.dirname(S)
META={ 'L01':('01_Gioi_thieu','Bài 1. Giới thiệu về Máy học','01-Introduction.pdf'),
'L02':('02_On_tap_khai_niem','Bài 2. Ôn tập các khái niệm nền tảng','Concept_Reviews.pdf'),
'L03':('03_Cac_pha_hoc','Bài 3. Các pha của quá trình học','Learning_Phases.pdf'),
'L04':('04_Hoi_quy_tuyen_tinh_va_GD','Bài 4. Hồi quy tuyến tính và Gradient Descent','02-Linear Regression and Gradient Descent.pptx'),
'L05':('05_GD_xap_xi_bac_hai','Bài 5. Gradient Descent nhìn như xấp xỉ bậc hai','Gradient_Descent_As__Quadratic_Approximation.pdf'),
'L06':('06_Hoi_quy_tuyen_tinh_MLE','Bài 6. Hồi quy tuyến tính theo MLE','LinearRegression-with-MLE.pdf'),
'L07':('07_Hoi_quy_da_thuc_va_Regularization','Bài 7. Hồi quy đa thức và Regularization','3 - Polynomial Regression and Regularizations.pptx'),
'L08':('08_Bias_Variance','Bài 8. Đánh đổi Bias – Variance','Bias-Variance Tradeoff.pdf'),
'L09':('09_Phuong_phap_toi_uu_bac_nhat','Bài 9. Các phương pháp tối ưu bậc nhất','First-Order-Methods.pptx'),
'L10':('10_Logistic_Regression','Bài 10. Logistic Regression','Logistic Regression.pptx'),
'L11':('11_Softmax_Regression','Bài 11. Softmax Regression','Softmax Regression.pptx'),
'L12':('12_Phan_lop','Bài 12. Bài toán phân lớp','CS2229_Classification.pdf'),
'L13':('13_Phan_tich_phan_biet','Bài 13. Phân tích phân biệt: LDA, QDA, Naive Bayes','CS2229_Discriminant_Analysis.pdf'),
'L14':('14_Perceptron','Bài 14. Thuật toán Perceptron và sự hội tụ','Perceptron_Learning_Algorithm_and_Convergence.pdf'),
'L15':('15_Bieu_dien_mang_no_ron','Bài 15. Biểu diễn của mạng nơ-ron','Neural Network Representation.pdf'),
'L16':('16_Mang_no_ron','Bài 16. Mạng nơ-ron và lan truyền ngược','Neural Networks.pptx'),
'L17':('17_PCA','Bài 17. Phân tích thành phần chính (PCA)','Principal Component Analysis.pdf')}
CSS='''@page{size:A4;margin:14mm 13mm 15mm;@bottom-right{content:counter(page);font-size:9pt;color:#777}}
body{font-family:"Helvetica Neue",Arial,sans-serif;font-size:10.5pt;line-height:1.5;color:#111;margin:0}
h1{font-size:19pt;color:#123a6b;border-bottom:3px solid #123a6b;padding-bottom:4px}
h2{font-size:12pt;color:#123a6b;margin:16px 0 6px;break-after:avoid}
h3,h4{font-size:11pt;margin:10px 0 4px;break-after:avoid}
.head{break-inside:avoid}
img{display:block;border:1px solid #bbb;width:70%;margin:0 auto 6px}
.two img{width:49%;display:inline-block;margin:0 0 4px}
table{border-collapse:collapse;margin:6px 0;font-size:9.5pt;break-inside:avoid}
td,th{border:1px solid #999;padding:3px 7px;vertical-align:top}th{background:#e8eef7}
pre{background:#f4f4f4;padding:7px;font-size:8.8pt;white-space:pre-wrap;break-inside:avoid}
code{font-family:Menlo,monospace;font-size:9pt}
blockquote{border-left:4px solid #e0a100;background:#fff8e1;margin:6px 0;padding:2px 10px;break-inside:avoid}
.src{color:#666;font-size:9pt}.katex{font-size:1.02em}.katex-display{margin:6px 0}
.lesson{break-before:page}
.sum{border:2px solid #123a6b;background:#eef4fb;padding:2px 12px 6px;margin:14px 0;border-radius:4px}.sum h2{margin-top:8px}'''
def mathify(text):
    store=[]
    def keep(tex,disp):
        store.append([tex,disp]); return f'§§{len(store)-1}§§'
    parts=re.split(r'(```.*?```|`[^`\n]*`)',text,flags=re.S)
    for i in range(0,len(parts),2):
        parts[i]=re.sub(r'\$\$(.+?)\$\$',lambda m:keep(m[1],True),parts[i],flags=re.S)
        parts[i]=re.sub(r'(?<!\\)\$(?!\s)([^$\n]+?)(?<!\s)\$',lambda m:keep(m[1],False),parts[i])
    return ''.join(parts),store
def lesson(L):
    groups=json.load(open('keep.json'))[L]; n=sum(map(len,groups))
    name,title,src=META[L]
    raw=open(f'md/{L}.md').read()
    blocks=re.split(r'^@@ *',raw,flags=re.M)
    body=[f'<h1>{html.escape(title)}</h1><p class="src">Nguồn: docs/{html.escape(src)} · {n} slide</p>']
    intro=blocks[0]
    pages=sorted(glob.glob(f'img/{L}-*.jpg'),key=lambda f:int(f.rsplit('-',1)[1][:-4]))
    covered=set(); md=markdown.Markdown(extensions=['tables','fenced_code','sane_lists'])
    stores=[]
    def conv(t):
        t,st=mathify(t); md.reset(); h=md.convert(t)
        base=len(stores); stores.extend(st)
        return re.sub(r'§§(\d+)§§',lambda m:f'§§{base+int(m[1])}§§',h)
    if intro.strip(): body.append(conv(intro))
    for b in blocks[1:]:
        first,_,rest=b.partition('\n')
        ms=re.match(r'S +(\d+)-(\d+) *(.*)',first)
        if ms:
            t=conv(ms[3])[3:-4] if ms[3] else ''
            body.append(f'<div class="sum"><h2>Tổng hợp slide {ms[1]}–{ms[2]}{" — "+t if t else ""}</h2>'+conv(rest)+'</div>'); continue
        m=re.match(r'(\d+)(?:-(\d+))?(?: +img=([\d,]+))? *(.*)',first)
        a=int(m[1]); z=int(m[2] or a); covered|=set(range(a,z+1))
        imgs=[int(x) for x in m[3].split(',')] if m[3] else [z]
        lab=f'Slide {a}' if a==z else f'Slide {a}–{z}'
        t=(' — '+conv(m[4])[3:-4]) if m[4] else ''
        cls='two' if len(imgs)>1 else 'one'
        im=''.join(f'<img src="file://{S}/{pages[i-1]}">' for i in imgs)
        body.append(f'<div class="head"><h2>{lab}{t}</h2><div class="{cls}">{im}</div></div>'+conv(rest))
    extra=[x for x in raw.split('\n') if False]
    miss=[i for i in range(1,n+1) if i not in covered]
    return '\n'.join(body),stores,miss
def render(bodies,stores,pdf):
    json.dump(stores,open('m.json','w'))
    subprocess.run(['node','-e','''const k=require("katex"),fs=require("fs");const a=JSON.parse(fs.readFileSync("m.json"));
let e=[];const o=a.map(([t,d])=>{try{return k.renderToString(t,{displayMode:d,throwOnError:true,strict:false})}catch(x){e.push(t+" :: "+x.message);return "<code>"+t+"</code>"}});
fs.writeFileSync("r.json",JSON.stringify(o));if(e.length)console.log("MATH ERRORS\\n"+e.slice(0,10).join("\\n"))'''],check=True)
    r=json.load(open('r.json'))
    b=re.sub(r'§§(\d+)§§',lambda m:r[int(m[1])],bodies)
    open('page.html','w').write(f'<!doctype html><html lang="vi"><meta charset="utf-8"><link rel="stylesheet" href="file://{S}/node_modules/katex/dist/katex.min.css"><style>{CSS}</style><body>{b}</body></html>')
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--print-to-pdf={pdf}',f'file://{S}/page.html'],check=True,capture_output=True)
for L in sys.argv[1:] or list(META):
    body,st,miss=lesson(L)
    pdf=f'{OUT}/{META[L][0]}.pdf'; render(body,st,pdf)
    print(L,'->',pdf,os.path.getsize(pdf)//1024,'KB','| THIEU slide: '+str(miss) if miss else '| du slide')
# gop 17 bai thanh mot file co bookmark
from pypdf import PdfWriter, PdfReader
w=PdfWriter()
for name,title,_ in META.values():
    w.append(PdfReader(f'{OUT}/{name}.pdf'),outline_item=title,import_outline=False)
w.write(f'{OUT}/00_On_thi_tong_hop.pdf'); print('00_On_thi_tong_hop.pdf:',len(w.pages),'trang')

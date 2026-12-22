import re,sys,os,glob
S=os.path.dirname(os.path.abspath(__file__)); os.chdir(S); OUT=os.path.dirname(S); TMP='/private/tmp/claude-501/-Users-ducdang-master-machine-learning/d53435ab-94a9-4914-a46e-c95a4af2ad97/scratchpad/all'; os.makedirs(TMP,exist_ok=True)
def shrink(css):
    rep=[('font-size:10.5pt;line-height:1.5','font-size:8.4pt;line-height:1.32'),('size:A4;margin:14mm 13mm 15mm','size:A4;margin:8mm 9mm 10mm'),
     ('h1{font-size:19pt','h1{font-size:14pt'),('h2{font-size:12pt;color:#123a6b;margin:16px 0 6px','h2{font-size:10pt;color:#123a6b;margin:9px 0 3px'),
     ('h3,h4{font-size:11pt;margin:10px 0 4px','h3,h4{font-size:9pt;margin:6px 0 2px'),('width:70%;margin:0 auto 6px','width:33%;margin:0 auto 2px'),
     ('.two img{width:49%','.two img{width:24%'),('font-size:9.5pt}','font-size:7.8pt}'),('font-size:8.8pt;white-space','font-size:7.2pt;white-space'),('font-size:9pt}','font-size:7.4pt}')]
    for a,b in rep: css=css.replace(a,b)
    return css+'\n.head{break-inside:auto}h2{break-after:avoid}p{margin:3px 0}li{margin:0}ul,ol{margin:3px 0;padding-left:18px}.katex{font-size:1em}.sum{padding:1px 8px 3px;margin:8px 0}.src{font-size:7.5pt}.hd{margin:8px 0 2px}.sol{margin:1px 0 4px}.ans{margin:2px 0}.q{margin:5px 0 1px}\n'
# ---- bai hoc ----
A={'__file__':os.path.join(S,'build.py')}
src=open('build.py').read().split("for L in sys.argv")[0]; exec(src,A)
A['CSS']=shrink(A['CSS'])
# ---- cau hoi + de ----
B={'__file__':os.path.join(S,'build_de.py')}
src=open('build_qa.py').read().split("todo=")[0]; exec(src,B)
d=open('build_de.py').read(); d=d.split("exec(src)")[1].split("out=os.path.join")[0]; exec(d,B)
B['CSS']=shrink(B['CSS'])
# neu build_de da cong them CSS ben tren, shrink lai sau khi chay
def renderA(L,pdf):
    body,st,miss=A['lesson'](L); A['render'](body,st,pdf)
def renderQ(Q,pdf):
    B['stores'].clear(); h,m,t=B['build'](Q); h=h.replace(' style="break-before:page"',''); B['render'](h,pdf)
def renderE(f,pdf,fn):
    B['stores'].clear(); B['render'](B[fn](f),pdf)
items=[]  # (title,level,pdf)
LM=A['META']; QM=B['META']
for i in range(1,18):
    L=f'L{i:02d}'; Q=f'Q{i:02d}'
    p1=f'{TMP}/{L}.pdf'; renderA(L,p1); p2=f'{TMP}/{Q}.pdf'; renderQ(Q,p2)
    items.append((LM[L][1],p1,[('Giải thích từng slide',p1),('Câu hỏi ôn tập',p2)]))
    print(L,'ok',flush=True)
bt=[]
for q in ['QB1','QB2','QB3']:
    p=f'{TMP}/{q}.pdf'; renderQ(q,p); bt.append((QM[q][1]+' (câu hỏi)',p))
ex=[]
for f,tag in [('DE1','1'),('DE2','2')]:
    a=f'{TMP}/DE{tag}a.pdf'; renderE(f,a,'sheet'); b=f'{TMP}/DE{tag}b.pdf'; renderE(f,b,'solution')
    ex+= [(f'Đề thi thử {tag} (đề bài)',a),(f'Đề thi thử {tag} (lời giải)',b)]
for q in ['QD1','QD2']:
    p=f'{TMP}/{q}.pdf'; renderQ(q,p); ex.append((QM[q][1]+' (ngân hàng)',p))
from pypdf import PdfWriter,PdfReader
w=PdfWriter()
# bia + muc luc
toc=''.join(f'<li><b>{t}</b>: giải thích từng slide, tổng hợp theo cụm, câu hỏi trắc nghiệm và tự luận</li>' for t,_,_ in items)
cover=f'<h1 style="text-align:center;font-size:20pt">ÔN THI: THUẬT TOÁN VÀ LÝ THUYẾT MÁY HỌC</h1><p style="text-align:center">Bản gộp một file, cỡ chữ nhỏ</p><h2>Nội dung</h2><ol>{toc}<li><b>Bài tập 1–3</b>: giải thích và câu hỏi</li><li><b>Đề thi thử</b>: hai đề theo bố cục đề thi UIT, kèm lời giải</li></ol><p class="src">Mỗi bài gồm: phần giải thích từng slide của tài liệu gốc (kèm ảnh slide), khung tổng hợp theo cụm slide, rồi phần câu hỏi trắc nghiệm và tự luận có đáp án và lời giải chi tiết. Dùng bookmark (mục lục bên cạnh) để nhảy tới từng bài.</p>'
B['stores'].clear(); B['render'](cover,f'{TMP}/cover.pdf')
w.append(PdfReader(f'{TMP}/cover.pdf'),outline_item='Bìa và mục lục',import_outline=False)
for t,_,parts in items:
    first=len(w.pages)
    par=w.add_outline_item(t,first)
    for pt,pp in parts:
        n=len(w.pages); w.append(PdfReader(pp),import_outline=False); w.add_outline_item(pt,n,parent=par)
first=len(w.pages); par=w.add_outline_item('Bài tập 1–3',first)
bts=[('Bài tập 1: giải thích','BT1_Bias_Variance_giai_thich.pdf'),('Bài tập 2: giải thích','BT2_NaiveBayes_LDA_QDA_giai_thich.pdf'),('Bài tập 3: giải thích','BT3_MLP_Ngu_giac_giai_thich.pdf')]
for k,(t,f) in enumerate(bts):
    n=len(w.pages); w.append(PdfReader(os.path.join(OUT,f)),import_outline=False); w.add_outline_item(t,n,parent=par)
    n=len(w.pages); w.append(PdfReader(bt[k][1]),import_outline=False); w.add_outline_item(bt[k][0],n,parent=par)
first=len(w.pages); par=w.add_outline_item('Đề thi thử',first)
for t,p in ex:
    n=len(w.pages); w.append(PdfReader(p),import_outline=False); w.add_outline_item(t,n,parent=par)
out=os.path.join(OUT,'ON_THI_TONG_HOP_1_FILE.pdf'); w.write(out); print(out,len(w.pages),'trang',os.path.getsize(out)//1024//1024,'MB')

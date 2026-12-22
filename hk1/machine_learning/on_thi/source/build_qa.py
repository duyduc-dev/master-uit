import re,sys,json,subprocess,os,html,markdown,random,zlib
S=os.path.dirname(os.path.abspath(__file__)); os.chdir(S); OUT=os.path.join(os.path.dirname(S),'cau_hoi'); os.makedirs(OUT,exist_ok=True)
META={f'Q{i:02d}':t for i,t in {
1:('01_Gioi_thieu','Bài 1. Giới thiệu về Máy học'),2:('02_On_tap_khai_niem','Bài 2. Ôn tập các khái niệm nền tảng'),
3:('03_Cac_pha_hoc','Bài 3. Các pha của quá trình học'),4:('04_Hoi_quy_tuyen_tinh_va_GD','Bài 4. Hồi quy tuyến tính và Gradient Descent'),
5:('05_GD_xap_xi_bac_hai','Bài 5. Gradient Descent nhìn như xấp xỉ bậc hai'),6:('06_Hoi_quy_tuyen_tinh_MLE','Bài 6. Hồi quy tuyến tính theo MLE'),
7:('07_Hoi_quy_da_thuc_va_Regularization','Bài 7. Hồi quy đa thức và Regularization'),8:('08_Bias_Variance','Bài 8. Đánh đổi Bias – Variance'),
9:('09_Phuong_phap_toi_uu_bac_nhat','Bài 9. Các phương pháp tối ưu bậc nhất'),10:('10_Logistic_Regression','Bài 10. Logistic Regression'),
11:('11_Softmax_Regression','Bài 11. Softmax Regression'),12:('12_Phan_lop','Bài 12. Bài toán phân lớp'),
13:('13_Phan_tich_phan_biet','Bài 13. Phân tích phân biệt: LDA, QDA, Naive Bayes'),14:('14_Perceptron','Bài 14. Thuật toán Perceptron và sự hội tụ'),
15:('15_Bieu_dien_mang_no_ron','Bài 15. Biểu diễn của mạng nơ-ron'),16:('16_Mang_no_ron','Bài 16. Mạng nơ-ron và lan truyền ngược'),
17:('17_PCA','Bài 17. Phân tích thành phần chính (PCA)')}.items()}
META.update({'QB1':('BT1_Bias_Variance','Bài tập 1. Bias–Variance với hồi quy đa thức'),'QB2':('BT2_NaiveBayes_LDA_QDA','Bài tập 2. Gaussian Naive Bayes, LDA, QDA'),
 'QB3':('BT3_MLP_Ngu_giac','Bài tập 3. MLP hình ngũ giác'),'QD1':('De_thi_thu_1','Đề thi thử số 1'),'QD2':('De_thi_thu_2','Đề thi thử số 2'),'QY1':('De_nam_ngoai_LoiGiai','Đề thi năm ngoái: lời giải chi tiết'),'Q18':('18_Toi_uu_NGD_CWNGD','Bài 18 (mới). Tối ưu: NGD, CW-NGD, so sánh với momentum/RMSprop/Adam'),'Q19':('19_Hoc_tang_cuong','Bài 19 (mới). Học tăng cường: MDP, Bellman, Value/Policy Iteration, Monte Carlo, TD, Q-learning')})
CSS=open('build.py').read().split("CSS='''")[1].split("'''")[0]
CSS+='''\n.q{margin:8px 0 2px;break-inside:avoid}.opt{margin:1px 0 1px 18px}.tag{color:#666;font-size:8.5pt}.ans{margin:4px 0}
.hd{background:#eef4fb;border-left:4px solid #123a6b;padding:2px 8px;margin:14px 0 4px;font-weight:bold;break-after:avoid}
.key td{border:1px solid #bbb;padding:1px 6px;font-size:9pt}.intro{background:#fff8e1;border-left:4px solid #e0a100;padding:4px 10px;margin:8px 0}.intro p{margin:4px 0}.sol{border-left:3px solid #2a7;padding-left:8px;margin:2px 0 8px}'''
def mathify(text):
    store=[]
    def keep(tex,disp):
        store.append([tex,disp]); return f'§§{len(store)-1}§§'
    parts=re.split(r'(```.*?```|`[^`\n]*`)',text,flags=re.S)
    for i in range(0,len(parts),2):
        parts[i]=re.sub(r'\$\$(.+?)\$\$',lambda m:keep(m[1],True),parts[i],flags=re.S)
        parts[i]=re.sub(r'(?<!\\)\$(?!\s)([^$\n]+?)(?<!\s)\$',lambda m:keep(m[1],False),parts[i])
    return ''.join(parts),store
md=markdown.Markdown(extensions=['tables','fenced_code','sane_lists']); stores=[]
def conv(t,inline=False):
    t,st=mathify(t); md.reset(); h=md.convert(t)
    base=len(stores); stores.extend(st)
    h=re.sub(r'§§(\d+)§§',lambda m:f'§§{base+int(m[1])}§§',h)
    return re.sub(r'^<p>(.*)</p>$',r'\1',h,flags=re.S) if inline else h
def build(Q):
    name,title=META[Q]; src=open(f'qa/{Q}.md').read()
    blocks=re.split(r'(?m)^@@ ',src)[1:]
    mcs=[];tls=[];body=[]; mcn=0; tln=0; intro=''
    sec_mc=[]; sec_tl=[]; keyrows=[]; expl=[]; sols=[]
    for b in blocks:
        first,_,rest=b.partition('\n'); kind=first.split()[0]
        if kind=='I':
            intro='<div class="intro"><b>Đọc trước (cho người mới)</b>'+conv(rest.strip())+'</div>'; continue
        if kind=='H':
            h=f'<div class="hd">{conv(first[2:].strip(),True)}</div>'; sec_mc.append(('H',h)); sec_tl.append(('H',h)); continue
        if kind=='MC':
            sl=first[3:].strip(); mn=re.search(r' #(\d+)$',sl); sl=re.sub(r' #\d+$','',sl); lines=rest.rstrip('\n').split('\n')
            ai=[i for i,l in enumerate(lines) if re.match(r'A\) ',l)][0]; ei=[i for i,l in enumerate(lines) if l.startswith('= ')][-1]
            q='\n'.join(lines[:ai]).strip(); opts=lines[ai:ei]; ans=lines[ei][2:]
            letter,_,why=ans.partition('|'); letter=letter.strip(); why=why.strip()
            assert letter in 'ABCDEFG' and 2<=len(opts)<=7,(Q,first,letter,len(opts))
            texts=[re.sub(r'^[A-G]\) ','',o) for o in opts]; correct=texts['ABCDEFG'.index(letter)]
            mcs.append(1)
            if len(texts)==4 and not Q.startswith('QY'):
                rng=random.Random(zlib.crc32(f'{Q}{len(mcs)}{q}'.encode())); rng.shuffle(texts)
                opts=[f'{"ABCD"[i]}) {t}' for i,t in enumerate(texts)]; letter='ABCD'[texts.index(correct)]
            mcn=int(mn[1]) if mn else mcn+1
            h=f'<div class="q"><b>Câu {mcn}.</b> <span class="tag">[{sl if sl.startswith("Bài") else "Slide "+sl}]</span> '+conv(q,True)+''.join(f'<div class="opt">{conv(o,True)}</div>' for o in opts)+'</div>'
            sec_mc.append(('Q',h)); keyrows.append((mcn,letter)); expl.append(f'<div class="ans"><b>Câu {mcn}: {letter}.</b> '+conv(why,True)+'</div>')
        elif kind=='TL':
            hdr=first[3:].strip(); tn=re.search(r' #(\d+)$',hdr); hdr=re.sub(r' #\d+$','',hdr); sl,pts=hdr.rsplit(' ',1); q,_,sol=rest.partition('\n---\n'); tln=int(tn[1]) if tn else tln+1
            sec_tl.append(('Q',f'<div class="q"><b>Câu {tln}</b> ({pts} điểm) <span class="tag">[{sl if sl.startswith("Bài") else "Slide "+sl}]</span> '+conv(q.strip())+'</div>'))
            sols.append(f'<div class="sol"><b>Câu {tln}</b> ({pts} điểm)'+conv(sol.strip())+'</div>')
    def join(sec):
        out=[];prev=None
        for k,h in sec:
            out.append(h)
        # drop headers with no following question
        res=[]
        for i,(k,h) in enumerate(sec):
            if k=='H' and (i+1>=len(sec) or sec[i+1][0]=='H'): continue
            res.append(h)
        return ''.join(res)
    key='<table class="key"><tr>'+''.join(f'<td><b>{n}</b>: {l}</td>' for n,l in keyrows)+'</tr></table>' if keyrows else ''
    key=''
    if keyrows:
        rows=[keyrows[i:i+10] for i in range(0,len(keyrows),10)]
        key='<table class="key">'+''.join('<tr>'+''.join(f'<td><b>{n}</b>: {l}</td>' for n,l in r)+'</tr>' for r in rows)+'</table>'
    html_=f'<h1>{html.escape(title)} — Câu hỏi ôn tập</h1><p class="src">{mcn} câu trắc nghiệm · {tln} câu tự luận. Mỗi câu ghi số slide trong bài tương ứng. Đáp án và lời giải ở cuối.</p>'
    html_+=intro+f'<h2>A. Trắc nghiệm ({mcn} câu)</h2>'+join(sec_mc)
    if tln: html_+=f'<h2 style="break-before:page">B. Tự luận ({tln} câu)</h2>'+join(sec_tl)
    html_+='<h2 style="break-before:page">Đáp án và lời giải</h2><h3>Đáp án trắc nghiệm</h3>'+key+'<h3>Giải thích trắc nghiệm</h3>'+''.join(expl)
    if tln: html_+='<h3>Lời giải tự luận</h3>'+''.join(sols)
    return html_,mcn,tln
def render(bodies,pdf):
    json.dump(stores,open('m.json','w'))
    subprocess.run(['node','-e','''const k=require("katex"),fs=require("fs");const a=JSON.parse(fs.readFileSync("m.json"));
let e=[];const o=a.map(([t,d])=>{try{return k.renderToString(t,{displayMode:d,throwOnError:true,strict:false})}catch(x){e.push(t+" :: "+x.message);return "<code>"+t+"</code>"}});
fs.writeFileSync("r.json",JSON.stringify(o));if(e.length)console.log("MATH ERRORS\\n"+e.slice(0,10).join("\\n"))'''],check=True)
    r=json.load(open('r.json')); b=re.sub(r'§§(\d+)§§',lambda m:r[int(m[1])],bodies)
    open('page.html','w').write(f'<!doctype html><html lang="vi"><meta charset="utf-8"><link rel="stylesheet" href="file://{S}/node_modules/katex/dist/katex.min.css"><style>{CSS}</style><body>{b}</body></html>')
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--print-to-pdf={pdf}',f'file://{S}/page.html'],check=True,capture_output=True)
todo=sys.argv[1:] or [q for q in META if os.path.exists(f'qa/{q}.md')]
tot=[0,0]
for Q in todo:
    stores.clear(); h,m,t=build(Q); pdf=f'{OUT}/{META[Q][0]}.pdf'; render(h,pdf); tot[0]+=m; tot[1]+=t
    print(Q,'->',pdf,os.path.getsize(pdf)//1024,'KB',m,'MC',t,'TL')
from pypdf import PdfWriter, PdfReader
w=PdfWriter(); n=0
for Q in META:
    f=f'{OUT}/{META[Q][0]}.pdf'
    if os.path.exists(f): w.append(PdfReader(f),outline_item=META[Q][1],import_outline=False); n+=1
w.write(f'{OUT}/00_Ngan_hang_cau_hoi_tong_hop.pdf'); print('tong hop:',len(w.pages),'trang',n,'file')

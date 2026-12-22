import re,sys,os,random,zlib,html
src=open('build_qa.py').read().split("todo=")[0]
exec(src)   # dung lai conv, mathify, render, CSS, stores
CSS+='''
.hdr{width:100%;border-collapse:collapse;margin:0}.hdr td{border:none;vertical-align:top;font-size:10pt;padding:2px 0}
.hdr .r{text-align:right}.box{margin:8px 0;font-size:10pt}.box td{border:none;padding:3px 0}
.sign{width:100%;border-collapse:collapse;margin:6px 0}.sign td{border:1px solid #333;height:46px;width:33%;text-align:center;vertical-align:top;font-size:9pt}
.dots{border-bottom:1px dotted #444;height:20px}.ins{font-size:9.5pt}.ins li{margin:1px 0}
h1.ex{border:none;text-align:center;font-size:15pt;margin:6px 0}.part{font-size:12pt;margin:14px 0 4px}
.tl{margin:10px 0 4px}.pt{font-weight:bold}.optc{margin:1px 0 1px 20px}
@page{@bottom-right{content:counter(page) " / " counter(pages);font-size:9pt;color:#777}}
'''
def parse(f):
    s=open(f'de/{f}.md').read(); blocks=re.split(r'(?m)^@@ ',s)[1:]
    meta=None; mcs=[]; tls=[]
    for b in blocks:
        first,_,rest=b.partition('\n'); kind=first.split()[0]
        if kind=='META': meta=rest.strip().split('|'); continue
        if kind=='MC':
            lines=rest.rstrip('\n').split('\n'); ai=[i for i,l in enumerate(lines) if l.startswith('A) ')][0]; ei=[i for i,l in enumerate(lines) if l.startswith('= ')][-1]
            q='\n'.join(lines[:ai]).strip(); opts=[re.sub(r'^[A-D]\) ','',o) for o in lines[ai:ei]]; letter,_,why=lines[ei][2:].partition('|'); letter=letter.strip()
            correct=opts['ABCD'.index(letter)]; rng=random.Random(zlib.crc32((f+q).encode())); rng.shuffle(opts)
            mcs.append((q,opts,'ABCD'[opts.index(correct)],why.strip()))
        if kind=='TL':
            pts,lines_=first.split()[1:3]; q,_,sol=rest.partition('\n---\n'); tls.append((pts,int(lines_),q.strip(),sol.strip()))
    return meta,mcs,tls
def sheet(f):
    meta,mcs,tls=parse(f); name,code,note=meta[:3]; mcp=float(meta[3]) if len(meta)>3 else 3.0; per=round(mcp/len(mcs),3)
    h=f'''<table class="hdr"><tr><td><b>TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN</b><br>PHÒNG ĐÀO TẠO SĐH &amp; KHCN<br><b>{html.escape(name)}</b></td>
<td class="r"><b>ĐỀ THI CUỐI HỌC KỲ</b><br>MÔN: Thuật toán và lý thuyết máy học<br>{html.escape(code)}<br>Thời gian: 90 phút</td></tr></table>
<ul class="ins"><li>Học viên làm bài trực tiếp lên đề thi.</li><li>Học viên được sử dụng tài liệu (gồm máy vi tính, laptop, tài liệu giấy,…) nhưng không được tham khảo hay sao chép bài làm của bạn.</li><li>Cán bộ coi thi không giải thích gì thêm.</li></ul>
<table class="box"><tr><td>STT: ………………………………………</td><td>MSHV: ……………………………………</td></tr><tr><td>HỌ VÀ TÊN HV: ………………………………………</td><td>PHÒNG THI: …………</td></tr></table>
<table class="sign"><tr><td>CÁN BỘ COI THI</td><td>ĐIỂM</td><td>CÁN BỘ CHẤM THI</td></tr></table>
<p class="src">{html.escape(note)}. Thang điểm 10: Phần I {mcp:g} điểm, Phần II {10-mcp:g} điểm.</p>'''
    h+=f'<h2 class="part">PHẦN I. TRẮC NGHIỆM ({len(mcs)} câu, mỗi câu {per:g} điểm) — khoanh tròn một đáp án đúng</h2>'
    for i,(q,opts,l,_) in enumerate(mcs,1):
        h+=f'<div class="q"><b>Câu {i}.</b> '+conv(q,True)+''.join(f'<div class="optc">{"ABCD"[j]}) '+conv(o,True)+'</div>' for j,o in enumerate(opts))+'</div>'
    h+='<h2 class="part" style="break-before:page">PHẦN II. TỰ LUẬN ({10-mcp:g} điểm)</h2>'
    for i,(pts,n,q,_) in enumerate(tls,1):
        h+=f'<div class="tl"><b>Câu {i}</b> (<span class="pt">{pts} điểm</span>) '+conv(q)+''.join('<div class="dots"></div>' for _ in range(n))+'</div>'
    return h
def solution(f):
    meta,mcs,tls=parse(f); name=meta[0]
    h=f'<h1 class="ex">LỜI GIẢI {html.escape(name)}</h1><p class="src">Môn: Thuật toán và lý thuyết máy học (đề thi thử). Thang điểm: trắc nghiệm và tự luận như đề bài (tổng 10 điểm).</p>'
    h+='<h2>Phần I. Đáp án trắc nghiệm</h2><table class="key">'+''.join('<tr>'+''.join(f'<td><b>{i}</b>: {mcs[i-1][2]}</td>' for i in range(r,min(r+6,len(mcs)+1))) +'</tr>' for r in range(1,len(mcs)+1,6))+'</table><h3>Giải thích</h3>'
    h+=''.join(f'<div class="ans"><b>Câu {i}: {m[2]}.</b> '+conv(m[3],True)+'</div>' for i,m in enumerate(mcs,1))
    h+='<h2 style="break-before:page">Phần II. Tự luận</h2>'
    for i,(pts,n,q,sol) in enumerate(tls,1):
        h+=f'<div class="sol"><b>Câu {i}</b> ({pts} điểm)'+conv(sol)+'</div>'
    return h
out=os.path.join(os.path.dirname(S),'cau_hoi'); 
for f,tag in [('DE1','1'),('DE2','2'),('DE3','3')]:
    stores.clear(); render(sheet(f),f'{out}/De_thi_thu_UIT_{tag}_DeBai.pdf')
    stores.clear(); render(solution(f),f'{out}/De_thi_thu_UIT_{tag}_LoiGiai.pdf')
    print(f,'ok')

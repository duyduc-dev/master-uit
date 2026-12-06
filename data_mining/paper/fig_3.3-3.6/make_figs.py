import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
for p in ["/System/Library/Fonts/Supplemental/Arial.ttf","/System/Library/Fonts/Supplemental/Arial Bold.ttf"]:
    try: fm.fontManager.addfont(p)
    except Exception: pass
plt.rcParams["font.family"]="Arial"
T,R,O,P,N,G,GR,BG="#13919F","#E0524A","#E39A1B","#7B5EA7","#14213D","#5B6B82","#2F9E6B","#EEF3F8"
def fmt(x,n=2): return f"{x:.{n}f}".replace(".",",")
def canvas(w,h):
    fig=plt.figure(figsize=(w,h),dpi=200,facecolor=BG); return fig
def box(ax,x,y,w,h,fc,txt,fs=12,tc="white",bold=True,ec=None,lw=1):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=0.08",fc=fc,ec=ec or fc,lw=lw))
    ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=fs,color=tc,fontweight="bold" if bold else "normal")
def cellrow(ax,x,y,vals,cols,w=1.0,h=0.6,fs=14,gap=0.08):
    for i,(v,c) in enumerate(zip(vals,cols)): box(ax,x+i*(w+gap),y,w,h,c,v,fs)

# ---------- Hid-Mix ----------
fig=canvas(8.8,5.0); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,5); ax.axis("off")
ax.text(0.3,4.7,"HID-MIX: tráo chiều embedding giữa hai mẫu (d = 4, λ = 0,75)",fontsize=13,fontweight="bold",color=N,va="center")
rows=[("Mẫu A  (y = 0)",["0,2","0,8","0,5","0,1"],[T]*4,3.75),("Mẫu B  (y = 1)",["0,9","0,3","0,7","0,6"],[O]*4,2.95)]
for n,v,c,y in rows:
    ax.text(0.3,y+0.3,n,fontsize=12,fontweight="bold",color=c[0],va="center"); cellrow(ax,2.2,y,v,c,1.0,0.6)
ax.text(0.3,2.15+0.3,"Mặt nạ m",fontsize=12,fontweight="bold",color=N,va="center")
cellrow(ax,2.2,2.15,["1","1","1","0"],[G,G,G,"#B8C2D1"],1.0,0.6)
ax.annotate("",xy=(4.1,1.55),xytext=(4.1,2.1),arrowprops=dict(arrowstyle="-|>",color=N,lw=2))
ax.text(4.25,1.82,"lấy A ở vị trí 1, lấy B ở vị trí 0",fontsize=11,color=G,va="center")
ax.text(0.3,0.95+0.3,"Mẫu trộn",fontsize=12,fontweight="bold",color=N,va="center")
cellrow(ax,2.2,0.95,["0,2","0,8","0,5","0,6"],[T,T,T,O],1.0,0.6)
# label meter
ax.add_patch(Rectangle((6.85,0.5),0.3,4.0,fc="white",ec=G,lw=1))
ax.add_patch(Rectangle((6.85,0.5+4.0*0.25),0.3,4.0*0.75,fc=T,alpha=0.35,ec="none"))
ax.add_patch(Rectangle((6.85,0.5),0.3,4.0*0.25,fc=O,alpha=0.35,ec="none"))
ax.text(7.0,4.62,"NHÃN",fontsize=11,fontweight="bold",color=N,ha="center")
ax.text(7.25,0.5,"y_A = 0",fontsize=10,color=T,va="center"); ax.text(7.25,4.5,"y_B = 1",fontsize=10,color=O,va="center")
yy=0.5+4.0*0.25
ax.plot([6.75,7.25],[yy,yy],color=R,lw=3); ax.text(7.35,yy+0.02,"ỹ = 0,25",fontsize=13,fontweight="bold",color=R,va="center")
ax.text(7.35,yy-0.3,"= 0,75·0 + 0,25·1",fontsize=10,color=G,va="center")
fig.savefig("fig/hid.png"); plt.close(fig)

# ---------- Feat-Mix 1: importance ----------
fig=canvas(8.8,5.0); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,5); ax.axis("off")
ax.text(0.3,4.7,"FEAT-MIX: mỗi cột có độ quan trọng w; lấy Toán, SBD từ A",fontsize=13,fontweight="bold",color=N,va="center")
cols=["Toán","SBD","Lý","Văn"]; w=[0.60,0.05,0.20,0.15]; src=[T,T,O,O]
ax0=fig.add_axes([0.09,0.42,0.86,0.36],facecolor="white")
b=ax0.bar(cols,w,color=src,width=0.55)
for i,v in enumerate(w): ax0.text(i,v+0.02,"w = "+fmt(v),ha="center",fontsize=12,fontweight="bold",color=N)
ax0.set_ylim(0,0.78); ax0.set_yticks([0,0.2,0.4,0.6]); ax0.set_yticklabels(["0","0,2","0,4","0,6"],fontsize=10); ax0.tick_params(axis="x",labelsize=13)
ax0.set_ylabel("độ quan trọng",fontsize=10,color=G)
for s in ("top","right"): ax0.spines[s].set_visible(False)
ax0.text(0.99,0.95,"■ lấy từ A (y = 0)",transform=ax0.transAxes,ha="right",fontsize=11,color=T,fontweight="bold")
ax0.text(0.99,0.84,"■ lấy từ B (y = 1)",transform=ax0.transAxes,ha="right",fontsize=11,color=O,fontweight="bold")
ax.text(0.5,1.55,"Λ = tổng w của các cột lấy từ A",fontsize=12,color=N,va="center",fontweight="bold")
x0=0.5; tot=7.8
ax.add_patch(Rectangle((x0,0.7),tot*0.65,0.55,fc=T,ec="white")); ax.add_patch(Rectangle((x0+tot*0.65,0.7),tot*0.35,0.55,fc=O,ec="white"))
ax.text(x0+tot*0.325,0.975,"Λ = 0,60 + 0,05 = 0,65",ha="center",va="center",fontsize=12,color="white",fontweight="bold")
ax.text(x0+tot*0.825,0.975,"1 − Λ = 0,35",ha="center",va="center",fontsize=12,color="white",fontweight="bold")
ax.text(x0,0.35,"Nhãn mới  ỹ = 0,65·0 + 0,35·1 = 0,35   (nghiêng về A vì Toán đến từ A)",fontsize=12,color=R,fontweight="bold",va="center")
fig.savefig("fig/feat1.png"); plt.close(fig)

# ---------- Feat-Mix 2: CutMix vs Feat-Mix ----------
fig=canvas(8.8,5.0); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,5); ax.axis("off")
ax.text(0.3,4.7,"Cùng một phép tráo (Toán, SBD từ A), hai cách tính nhãn",fontsize=13,fontweight="bold",color=N,va="center")
def stacked(y,widths,title,lab,labc,sub):
    ax.text(0.3,y+1.05,title,fontsize=12,fontweight="bold",color=N,va="center")
    x=0.5; tot=7.8
    for wd,c,n in zip(widths,[T,T,O,O],cols):
        ax.add_patch(Rectangle((x,y+0.25),tot*wd,0.6,fc=c,ec="white",lw=2)); ax.text(x+tot*wd/2,y+0.55,n,ha="center",va="center",fontsize=12,color="white",fontweight="bold"); x+=tot*wd
    ax.text(0.5,y-0.1,sub,fontsize=11,color=G,va="center"); ax.text(8.3,y-0.1,lab,fontsize=14,fontweight="bold",color=labc,va="center",ha="right")
stacked(2.9,[0.25]*4,"CutMix: mỗi cột 1/4 độ rộng (chỉ đếm số cột)","ỹ = 0,50",G,"2 trong 4 cột từ A  →  50% A")
stacked(0.9,w,"Feat-Mix: độ rộng = độ quan trọng w","ỹ = 0,35",R,"Toán + SBD = 65% thông tin quyết định  →  nhãn nghiêng về A")
fig.savefig("fig/feat2.png"); plt.close(fig)

# ---------- GLU ----------
z=np.linspace(-3,3,400); gate=np.tanh(2*z); val=z+0.5; glu=gate*val; ffn=1.2*np.maximum(0,1.5*z-0.5)-0.4
fig=plt.figure(figsize=(8.8,5.0),dpi=200,facecolor=BG)
fig.text(0.03,0.95,"GLU = công tắc tanh × nhánh giá trị  (trọng số minh họa, z = 1 được đánh dấu)",fontsize=12,fontweight="bold",color=N)
specs=[(gate,T,"(1) công tắc  tanh(2z)",0.96,"0,96"),(val,O,"(2) giá trị  z + 0,5",1.5,"1,5"),(glu,GR,"(3) GLU = (1) × (2)",1.446,"1,45"),(ffn,P,"FFN (ReLU) để so sánh",0.8,"0,80")]
pos=[[0.07,0.52,0.38,0.33],[0.56,0.52,0.38,0.33],[0.07,0.09,0.38,0.33],[0.56,0.09,0.38,0.33]]
for (y,c,t,pv,pl),ps in zip(specs,pos):
    a=fig.add_axes(ps,facecolor="white"); a.plot(z,y,color=c,lw=2.5); a.axhline(0,color="#C5CCD8",lw=0.8); a.axvline(0,color="#C5CCD8",lw=0.8)
    a.plot([1],[pv],"o",color=R,ms=7); a.text(1.15,pv-(0.22 if pv<1 and pv>0.9 else 0),pl,color=R,fontsize=11,fontweight="bold",va="center" if pv!=0.96 else "top")
    a.set_title(t,fontsize=11,fontweight="bold",color=c,loc="left"); a.tick_params(labelsize=9)
    for s in ("top","right"): a.spines[s].set_visible(False)
fig.savefig("fig/glu.png"); plt.close(fig)

# ---------- quantile ----------
fig=canvas(8.8,5.0); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,5); ax.axis("off")
ax.text(0.3,4.7,"QUANTILE: đổi giá trị thành thứ hạng rồi sang phân bố chuẩn",fontsize=13,fontweight="bold",color=N,va="center")
vals=[12,15,18,20,25,400]; q=[-1.38,-0.67,-0.21,0.21,0.67,1.38]
a1=fig.add_axes([0.07,0.28,0.32,0.5],facecolor="white"); a1.bar(range(6),vals,color=G,width=0.6)
for i,v in enumerate(vals): a1.text(i,v+8,str(v),ha="center",fontsize=11,fontweight="bold",color=N)
a1.set_title("Trước: 400 kéo giãn cả thang",fontsize=11,fontweight="bold",color=G,loc="left"); a1.set_xticks(range(6)); a1.set_xticklabels([f"#{i+1}" for i in range(6)],fontsize=10); a1.set_ylim(0,450)
a2=fig.add_axes([0.67,0.28,0.29,0.5],facecolor="white"); a2.bar(range(6),q,color=T,width=0.6); a2.axhline(0,color="#C5CCD8",lw=0.8)
for i,v in enumerate(q): a2.text(i,v+(0.08 if v>0 else -0.2),fmt(v),ha="center",fontsize=11,fontweight="bold",color=N)
a2.set_title("Sau: các giá trị cách đều nhau",fontsize=11,fontweight="bold",color=T,loc="left"); a2.set_xticks(range(6)); a2.set_xticklabels([f"#{i+1}" for i in range(6)],fontsize=10); a2.set_ylim(-1.9,1.9)
for a in (a1,a2):
    for s in ("top","right"): a.spines[s].set_visible(False)
ax.annotate("",xy=(5.35,2.9),xytext=(3.6,2.9),arrowprops=dict(arrowstyle="-|>",color=N,lw=2.5))
ax.text(4.48,3.25,"q = (hạng−0,5)/6",ha="center",fontsize=10,color=N,fontweight="bold"); ax.text(4.48,2.45,r"x′ = $\Phi^{-1}(q)$",ha="center",fontsize=11,color=N,fontweight="bold")
ax.text(0.3,0.55,"Giá trị 400 chỉ còn là “lớn nhất” (hạng 6 → 1,38): 5 giá trị đầu không còn bị nén sát nhau.",fontsize=12,color=R,fontweight="bold",va="center")
fig.savefig("fig/quant.png"); plt.close(fig)

# ---------- CatBoost ----------
fig=canvas(8.8,5.0); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,5); ax.axis("off")
ax.text(0.3,4.7,"CATBOOST ENCODER: thay tên nhóm bằng số từ nhãn của nhóm (p = 0,5, a = 1)",fontsize=13,fontweight="bold",color=N,va="center")
rows=[("Hà Nội",1),("Hà Nội",0),("Hà Nội",1),("TP.HCM",0),("TP.HCM",0),("Đà Nẵng",1)]
ax.text(0.3,4.15,"Cột chữ + nhãn",fontsize=11,fontweight="bold",color=G)
for i,(c,y) in enumerate(rows):
    col={"Hà Nội":T,"TP.HCM":O,"Đà Nẵng":P}[c]; box(ax,0.3,3.55-i*0.58,1.7,0.48,col,f"{c}   y={y}",11)
groups=[("Hà Nội",T,"Σy = 2, n = 3","(2 + 0,5·1)/(3 + 1)","0,625",3.0),("TP.HCM",O,"Σy = 0, n = 2","(0 + 0,5·1)/(2 + 1)","0,167",1.9),("Đà Nẵng",P,"Σy = 1, n = 1","(1 + 0,5·1)/(1 + 1)","0,750",0.8)]
ax.text(3.0,4.15,"Gom theo nhóm",fontsize=11,fontweight="bold",color=G); ax.text(6.4,4.15,"Số thay thế e",fontsize=11,fontweight="bold",color=G)
for n,c,s1,s2,e,y in groups:
    box(ax,3.0,y,2.6,0.85,BG,"",ec=c,lw=2); ax.text(3.15,y+0.62,n+"   "+s1,fontsize=11,fontweight="bold",color=c,va="center"); ax.text(3.15,y+0.25,s2,fontsize=11,color=N,va="center")
    ax.annotate("",xy=(6.35,y+0.42),xytext=(5.65,y+0.42),arrowprops=dict(arrowstyle="-|>",color=N,lw=2))
    box(ax,6.4,y+0.1,1.3,0.65,c,e,15)
ax.annotate("",xy=(2.95,2.5),xytext=(2.05,2.5),arrowprops=dict(arrowstyle="-|>",color=N,lw=2))
ax.text(0.3,0.25,"Trong code: dòng train dùng thống kê cả tập, kể cả nhãn của chính nó → nguy cơ rò rỉ nhãn.",fontsize=11,color=R,fontweight="bold",va="center")
fig.savefig("fig/cat.png"); plt.close(fig)

# ---------- loss ----------
fig=plt.figure(figsize=(8.8,5.0),dpi=200,facecolor=BG)
fig.text(0.03,0.94,"Nhãn trộn ỹ = 0,35: điểm phạt thấp nhất khi đoán đúng 0,35",fontsize=12.5,fontweight="bold",color=N)
p=np.linspace(0.02,0.98,300); L=-(0.35*np.log(p)+0.65*np.log(1-p))
a=fig.add_axes([0.08,0.14,0.50,0.70],facecolor="white"); a.plot(p,L,color=N,lw=2.5)
for pv,c,lab in ((0.9,R,"Trước học: đoán 0,90\nL = 1,53"),(0.35,GR,"Sau học: đoán 0,35\nL = 0,65")):
    lv=-(0.35*np.log(pv)+0.65*np.log(1-pv)); a.plot([pv],[lv],"o",color=c,ms=10); a.text(pv-0.03 if pv>0.5 else pv+0.04,lv+(0.25 if pv>0.5 else 0.35),lab,color=c,fontsize=11,fontweight="bold",ha="right" if pv>0.5 else "left")
a.set_xlabel("xác suất mô hình đoán p̂",fontsize=11,color=G); a.set_ylabel("điểm phạt L (cross-entropy)",fontsize=11,color=G); a.set_ylim(0,4)
for s in ("top","right"): a.spines[s].set_visible(False)
b=fig.add_axes([0.68,0.14,0.28,0.70],facecolor="white"); xs=[0,1,2.3,3.3]
b.bar([0,1],[0.35,0.90],color=[G,R],width=0.7); b.bar([2.3,3.3],[0.35,0.35],color=[G,GR],width=0.7)
b.set_xticks([0,1,2.3,3.3]); b.set_xticklabels(["nhãn\nỹ","đoán\ntrước","nhãn\nỹ","đoán\nsau"],fontsize=9)
for xx,v in zip([0,1,2.3,3.3],[0.35,0.9,0.35,0.35]): b.text(xx,v+0.02,fmt(v),ha="center",fontsize=10,fontweight="bold",color=N)
b.set_ylim(0,1.05); b.set_title("đạo hàm = p̂ − ỹ\n+0,55 → giảm  |  0 → dừng",fontsize=10,color=N,fontweight="bold")
for s in ("top","right"): b.spines[s].set_visible(False)
fig.savefig("fig/loss.png"); plt.close(fig)

# ---------- flow ----------
fig=canvas(12.1,3.7); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,12.1); ax.set_ylim(0,3.7); ax.axis("off")
steps=[("Bảng thô","(chữ + số)",G,""),("Tiền xử lý","quantile +\nCatBoost",N,"3.5"),("Trộn mẫu","Hid-Mix /\nFeat-Mix",R,"3.3 · P2"),("Embedding","GLU",GR,"3.4 · P3"),("(SPA→GLU)×3","SPA + IAI\nGLU",P,"P1 · P3"),("Đầu dự đoán","f×d → 1 số",T,"3.5"),("Mất mát","CE / MSE",O,"3.5")]
xs=[0.15+i*1.7 for i in range(7)]
for (n,sub,c,tag),x in zip(steps,xs):
    box(ax,x,1.75,1.35,1.2,c,"",ec=c); ax.text(x+0.675,2.6,n,ha="center",va="center",fontsize=11,color="white",fontweight="bold"); ax.text(x+0.675,2.15,sub,ha="center",va="center",fontsize=10.5,color="white")
    if tag: ax.text(x+0.675,3.2,tag,ha="center",fontsize=10.5,fontweight="bold",color=c)
for x in xs[:-1]:
    ax.annotate("",xy=(x+1.68,2.35),xytext=(x+1.37,2.35),arrowprops=dict(arrowstyle="-|>",color=N,lw=2,mutation_scale=14))
lx=xs[6]
box(ax,lx-0.1,0.45,1.55,0.8,"white","nhãn đã trộn\nỹ = 0,35",10,tc=R,ec=R,lw=1.8)
ax.annotate("",xy=(lx+0.675,1.72),xytext=(lx+0.675,1.28),arrowprops=dict(arrowstyle="-|>",color=R,lw=2,mutation_scale=14))
mx=xs[2]+0.675
ax.plot([mx,mx],[1.72,0.85],color=R,lw=2,ls="--")
ax.annotate("",xy=(lx-0.12,0.85),xytext=(mx,0.85),arrowprops=dict(arrowstyle="-|>",color=R,lw=2,ls="--",mutation_scale=14))
ax.text((mx+lx)/2,1.05,"nhãn mới tính cùng lúc với bước trộn",ha="center",fontsize=11,color=R,fontweight="bold")
ax.text(0.15,0.2,"Cập nhật (AdamW): chỉnh trọng số cho điểm phạt nhỏ lại, rồi lặp với cặp mẫu mới. Trộn mẫu chỉ dùng khi huấn luyện.",fontsize=11.5,color=N,fontweight="bold",va="center")
fig.savefig("fig/flow.png"); plt.close(fig)
print("done")

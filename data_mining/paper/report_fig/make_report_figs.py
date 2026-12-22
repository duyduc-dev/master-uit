exec(open("figs.py").read().split("# ---------- Hid-Mix")[0])
plt.rcParams["mathtext.fontset"]="cm"
plt.rcParams["mathtext.default"]="it"
import re, matplotlib.text as _mt
_orig=_mt.Text.set_text
def _up(m): return re.sub(r"(?<![\\A-Za-z{])(\d+(?:\.\d+)?)", r"\\mathrm{\1}", m.group(0))
def _set(self,t):
    if isinstance(t,str) and "$" in t:
        t=re.sub(r"\$[^$]*\$",_up,t)
    return _orig(self,t)
_mt.Text.set_text=_set
def fmt(x,n=2): return f"{x:.{n}f}"
OUT="figen/"
# ---- Hid-Mix
fig=canvas(8.8,4.6); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,4.6); ax.axis("off")
ax.text(0.3,4.3,r"Hid-Mix: swap embedding dimensions between two samples ($d=4,\ \lambda_H=0.75$)",fontsize=12.5,fontweight="bold",color=N,va="center")
for n,v,c,y in [(r"Sample 1 ($y_1=0$)",["0.2","0.8","0.5","0.1"],T,3.4),(r"Sample 2 ($y_2=1$)",["0.9","0.3","0.7","0.6"],O,2.6)]:
    ax.text(0.3,y+0.3,n,fontsize=11.5,fontweight="bold",color=c,va="center"); cellrow(ax,2.3,y,v,[c]*4,1.0,0.6)
ax.text(0.3,1.8+0.3,r"Mask $s_h$",fontsize=11.5,fontweight="bold",color=N,va="center"); cellrow(ax,2.3,1.8,["1","1","1","0"],[G,G,G,"#B8C2D1"],1.0,0.6)
ax.annotate("",xy=(4.2,1.25),xytext=(4.2,1.75),arrowprops=dict(arrowstyle="-|>",color=N,lw=2))
ax.text(4.35,1.5,r"$1$: keep sample 1,  $0$: take sample 2",fontsize=10.5,color=G,va="center")
ax.text(0.3,0.6+0.3,r"Mixed $z_m^{(0)}$",fontsize=11.5,fontweight="bold",color=N,va="center"); cellrow(ax,2.3,0.6,["0.2","0.8","0.5","0.6"],[T,T,T,O],1.0,0.6)
ax.add_patch(Rectangle((7.0,0.3),0.3,3.6,fc="white",ec=G)); ax.add_patch(Rectangle((7.0,0.3+3.6*0.25),0.3,3.6*0.75,fc=T,alpha=0.35,ec="none")); ax.add_patch(Rectangle((7.0,0.3),0.3,3.6*0.25,fc=O,alpha=0.35,ec="none"))
ax.text(7.15,4.05,"LABEL",fontsize=10.5,fontweight="bold",color=N,ha="center")
yy=0.3+3.6*0.25; ax.plot([6.9,7.4],[yy,yy],color=R,lw=3); ax.text(7.45,yy+0.12,r"$y_m=0.25$",fontsize=12,fontweight="bold",color=R,va="center"); ax.text(7.45,yy-0.18,r"$0.75\cdot 0+0.25\cdot 1$",fontsize=9.5,color=G,va="center")
ax.text(7.45,0.3,r"$y_1=0$",fontsize=9.5,color=T,va="center"); ax.text(7.45,3.9,r"$y_2=1$",fontsize=9.5,color=O,va="center")
fig.savefig(OUT+"hid_mix.png",transparent=True); plt.close(fig)
# ---- Feat-Mix importance
cols=["Math","ID","Physics","Lit."]; w=[0.60,0.05,0.20,0.15]; src=[T,T,O,O]
fig=canvas(8.8,4.6); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,4.6); ax.axis("off")
ax.text(0.3,4.3,"Feat-Mix: take Math and ID from sample 1, the rest from sample 2",fontsize=12.5,fontweight="bold",color=N,va="center")
a0=fig.add_axes([0.09,0.54,0.86,0.28],facecolor="white"); a0.bar(cols,w,color=src,width=0.55)
for i,v in enumerate(w): a0.text(i,v+0.02,r"$I="+fmt(v)+"$",ha="center",fontsize=11,fontweight="bold",color=N)
a0.set_ylim(0,0.78); a0.set_ylabel("feature importance",fontsize=9.5,color=G); a0.tick_params(axis="x",labelsize=12)
for s in ("top","right"): a0.spines[s].set_visible(False)
a0.text(0.99,0.95,r"■ from sample 1 ($y_1=0$)",transform=a0.transAxes,ha="right",fontsize=10.5,color=T,fontweight="bold"); a0.text(0.99,0.84,r"■ from sample 2 ($y_2=1$)",transform=a0.transAxes,ha="right",fontsize=10.5,color=O,fontweight="bold")
ax.text(0.5,1.6,r"$\Lambda=\frac{\sum_{i:\,s_F^{(i)}=1} I(\mathbf{f}_i)}{\sum_{i=1}^{f} I(\mathbf{f}_i)}$",fontsize=18,color=N,va="center")
ax.add_patch(Rectangle((0.5,0.55),7.8*0.65,0.45,fc=T,ec="white")); ax.add_patch(Rectangle((0.5+7.8*0.65,0.55),7.8*0.35,0.45,fc=O,ec="white"))
ax.text(0.5+7.8*0.325,0.775,r"$\Lambda=0.60+0.05=0.65$",ha="center",va="center",fontsize=11,color="white",fontweight="bold"); ax.text(0.5+7.8*0.825,0.775,r"$1-\Lambda=0.35$",ha="center",va="center",fontsize=11,color="white",fontweight="bold")
ax.text(0.5,0.22,r"$y_m=\Lambda y_1+(1-\Lambda)\,y_2=0.65\cdot 0+0.35\cdot 1=0.35$",fontsize=11.5,color=R,fontweight="bold",va="center")
fig.savefig(OUT+"feat_mix.png",transparent=True); plt.close(fig)
# ---- Feat-Mix vs CutMix
fig=canvas(8.8,4.0); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,4); ax.axis("off")
ax.text(0.3,3.7,"Same swap (Math, ID from sample 1), two ways to set the label",fontsize=12.5,fontweight="bold",color=N,va="center")
def stacked(y,widths,title,lab,labc,sub):
    ax.text(0.3,y+1.0,title,fontsize=11.5,fontweight="bold",color=N,va="center"); x=0.5; tot=7.8
    for wd,c,n in zip(widths,[T,T,O,O],cols):
        ax.add_patch(Rectangle((x,y+0.25),tot*wd,0.6,fc=c,ec="white",lw=2)); ax.text(x+tot*wd/2,y+0.55,n,ha="center",va="center",fontsize=11,color="white",fontweight="bold"); x+=tot*wd
    ax.text(0.5,y-0.1,sub,fontsize=10,color=G,va="center"); ax.text(8.3,y-0.1,lab,fontsize=13,fontweight="bold",color=labc,va="center",ha="right")
stacked(2.1,[0.25]*4,"CutMix: every feature has the same width (counts features)",r"$y_m=0.50$",G,"2 of 4 features from sample 1 → 50%")
stacked(0.5,w,"Feat-Mix: width = feature importance",r"$y_m=0.35$",R,"Math + ID carry 65% of the importance → label closer to sample 1")
fig.savefig(OUT+"feat_mix_vs_cutmix.png",transparent=True); plt.close(fig)
# ---- GLU
z=np.linspace(-3,3,400); gate=np.tanh(2*z); val=z+0.5; glu=gate*val; ffn=1.2*np.maximum(0,1.5*z-0.5)-0.4
fig=plt.figure(figsize=(8.8,5.0),dpi=200,facecolor=BG)
fig.text(0.03,0.95,r"GLU $=$ value branch $\times$ tanh gate (illustrative weights; $z=1$ marked)",fontsize=12,fontweight="bold",color=N)
specs=[(gate,T,r"(a) gate  $\tanh(2z)$",0.964,"0.96"),(val,O,r"(b) value  $z+0.5$",1.5,"1.5"),(glu,GR,r"(c) $\mathrm{GLU}(z)=\tanh(2z)\,(z+0.5)$",1.446,"1.45"),(ffn,P,r"(d) FFN with ReLU, for comparison",0.8,"0.80")]
for (y,c,t,pv,pl),ps in zip(specs,[[0.07,0.52,0.38,0.33],[0.56,0.52,0.38,0.33],[0.07,0.09,0.38,0.33],[0.56,0.09,0.38,0.33]]):
    a=fig.add_axes(ps,facecolor="white"); a.plot(z,y,color=c,lw=2.5); a.axhline(0,color="#C5CCD8",lw=0.8); a.axvline(0,color="#C5CCD8",lw=0.8)
    a.plot([1],[pv],"o",color=R,ms=7); a.text(1.15,pv-(0.2 if pv<1 else 0),pl,color=R,fontsize=10.5,fontweight="bold",va="top" if pv<1 and pv>0.9 else "center")
    a.set_title(t,fontsize=10.5,fontweight="bold",color=c,loc="left"); a.tick_params(labelsize=9)
    for s in ("top","right"): a.spines[s].set_visible(False)
fig.savefig(OUT+"glu.png",transparent=True); plt.close(fig)
# ---- head numeric
fig=canvas(8.8,5.0); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,5); ax.axis("off")
ax.text(0.3,4.7,r"Prediction head (released code): $f\times d\ \to\ d\ \to\ 1$  ($f=4,\ d=2$, illustrative weights)",fontsize=12,fontweight="bold",color=N,va="center")
Z=[["0.88","-1.20"],["0.88","-1.20"],["0.06","0.00"],["1.06","-0.44"]]; names=["Math","ID","Physics","Lit."]; a_=["0.5","0.1","0.2","0.2"]
ax.text(0.3,4.1,"feature",fontsize=10.5,color=G,fontweight="bold"); ax.text(1.55,4.1,r"$a_j$",fontsize=10.5,color=P,fontweight="bold",style="italic"); ax.text(2.3,4.1,"dim 1",fontsize=10.5,color=G,fontweight="bold",ha="center"); ax.text(3.2,4.1,"dim 2",fontsize=10.5,color=G,fontweight="bold",ha="center")
for i,(n,row) in enumerate(zip(names,Z)):
    y=3.35-i*0.72; ax.text(0.3,y+0.3,n,fontsize=11,fontweight="bold",color=N,va="center"); box(ax,1.4,y+0.05,0.55,0.5,P,a_[i],11); box(ax,2.1,y+0.05,0.8,0.5,T,row[0],11); box(ax,3.0,y+0.05,0.8,0.5,T,row[1],11)
ax.text(2.5,0.35,r"$z^{(L)}$: output of the last block",fontsize=10.5,color=G,ha="center")
steps=[(r"(1) combine features:  $u_k=\sum_j a_j\,z_{jk}$",r"$u=[\,0.75,\ -0.81\,]$",P),("(2) LayerNorm",r"$[\,1.00,\ -1.00\,]$",G),("(3) PReLU (slope 0.25)",r"$[\,1.00,\ -0.25\,]$",O),(r"(4) Linear $d\to 1$  ($w=[1.2,\ 0.8]$)",r"logit $=1.2\cdot 1+0.8\cdot(-0.25)=1.00$",T),("(5) sigmoid (binary task)",r"$p=\sigma(1.00)=0.73$",R)]
ys=[3.85,3.05,2.25,1.45,0.65]
for (t,r,c),y in zip(steps,ys):
    box(ax,4.5,y+0.03,4.1,0.56,BG,"",ec=c,lw=2); ax.text(4.62,y+0.43,t,fontsize=10,fontweight="bold",color=c,va="center"); ax.text(4.62,y+0.15,r,fontsize=10,color=N,va="center")
for y in ys[:-1]: ax.annotate("",xy=(6.55,y-0.03),xytext=(6.55,y-0.16),arrowprops=dict(arrowstyle="-|>",color=N,lw=1.8,mutation_scale=12))
ax.annotate("",xy=(4.43,3.5),xytext=(3.9,2.7),arrowprops=dict(arrowstyle="-|>",color=N,lw=2,mutation_scale=14))
fig.savefig(OUT+"head_numeric.png",transparent=True); plt.close(fig)
# ---- head paper vs code
fig=canvas(8.8,4.4); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,8.8); ax.set_ylim(0,4.4); ax.axis("off")
ax.text(0.3,4.1,r"Two orders of reducing the $f\times d$ table to $C$ outputs",fontsize=12.5,fontweight="bold",color=N,va="center")
def chain(y,title,col,items):
    ax.text(0.3,y+1.4,title,fontsize=11.5,fontweight="bold",color=col,va="center"); x=0.3
    for k,(t,s,c) in enumerate(items):
        box(ax,x,y+0.2,1.55,0.95,c,"",ec=c); ax.text(x+0.775,y+0.88,t,ha="center",va="center",fontsize=10,color="white",fontweight="bold"); ax.text(x+0.775,y+0.45,s,ha="center",va="center",fontsize=9.5,color="white")
        if k<len(items)-1: ax.annotate("",xy=(x+1.95,y+0.68),xytext=(x+1.58,y+0.68),arrowprops=dict(arrowstyle="-|>",color=N,lw=1.8,mutation_scale=12))
        x+=1.98
chain(2.2,"Paper (Eq. 9)",G,[(r"$z^{(L)}$",r"$f\times d$",N),(r"$\mathrm{Linear}_f$",r"$f\to C$",P),("P-ReLU",r"$C\times d$",O),(r"$\mathrm{Linear}_d$",r"$d\to 1$",T)])
chain(0.4,"Released code",R,[(r"$z^{(L)}$",r"$f\times d$",N),("last_fc",r"$f\to 1$  (size $d$)",P),("LayerNorm + PReLU",r"size $d$",O),(r"Linear $d\to C$",r"size $C$",T)])
fig.savefig(OUT+"head_paper_vs_code.png",transparent=True); plt.close(fig)
print("ok")

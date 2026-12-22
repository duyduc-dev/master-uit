import glob,json,re
from PIL import Image, ImageChops, ImageDraw
def load(f):
    im=Image.open(f).convert('L'); w,h=im.size
    return im.crop((0,0,w,int(h*0.91))).resize((500,int(500*h*0.91/w)))
keep={}
for n in range(1,18):
    L=f'L{n:02d}'; fs=sorted(glob.glob(f'img/{L}-*.jpg'), key=lambda f:int(f.rsplit('-',1)[1][:-4]))
    groups=[]; prev=None; cur=[]
    for i,f in enumerate(fs,1):
        im=load(f)
        if prev is not None:
            ink=prev.point(lambda v:255 if v<200 else 0)
            diff=ImageChops.difference(prev,im).point(lambda v:255 if v>60 else 0)
            lost=ImageChops.multiply(ink,diff).histogram()[255]; total=ink.histogram()[255] or 1
            if lost/total>0.03: groups.append(cur); cur=[]
        cur.append(i); prev=im
    groups.append(cur)
    keep[L]=groups
    reps=[fs[g[-1]-1] for g in groups]
    ws,hs=Image.open(reps[0]).size; cw=520; ch=int(cw*hs/ws)
    for k in range(0,len(reps),6):
        sheet=Image.new('RGB',(cw*2,(ch+4)*3),(255,0,0)); d=ImageDraw.Draw(sheet)
        for j,f in enumerate(reps[k:k+6]):
            x,y=(j%2)*cw,(j//2)*(ch+4)
            sheet.paste(Image.open(f).resize((cw-4,ch)),(x,y))
            d.rectangle((x,y,x+46,y+16),fill=(255,255,0)); d.text((x+4,y+2),f'#{groups[k+j][-1]}',fill=(0,0,0))
        sheet.save(f'sheets/{L}_{k//6+1:02d}.jpg',quality=85)
    print(L,len(fs),'->',len(groups),'sheets',(len(groups)+5)//6)
json.dump(keep,open('keep.json','w'))

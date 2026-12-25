# 把題本轉成網頁用的整頁圖：python3 render.py <資料夾（含 PDF 與 q.json）> <代碼，如 chi> [掃描檔年度,逗號分隔]
import pymupdf,json,sys,os
import numpy as np
from PIL import Image
D,C=sys.argv[1:3];SC=set((sys.argv[3] if len(sys.argv)>3 else '').split(','));H0=os.path.dirname(os.path.abspath(__file__))+'/..';OUT=H0+'/../p';Z=2.3;P={}
for y,qs in json.load(open(D+'/q.json')).items():
    assert [x[0] for x in qs]==list(range(1,len(qs)+1)),y
    d=pymupdf.open(f'{D}/{y}.pdf');H=d[0].rect.height;L=[]
    for pi in range(2,len(d)+1):
        has=[x for x in qs if x[1]==pi]
        pm=d[pi-1].get_pixmap(matrix=pymupdf.Matrix(Z,Z),clip=pymupdf.Rect(24,24,571,H-24),colorspace=pymupdf.csGRAY,alpha=False)
        a=np.array(Image.frombytes('L',(pm.width,pm.height),pm.samples));ys=np.where((a<200).any(1))[0]
        if not has:
            print('沒有題號的頁',y,pi,'空白' if not len(ys) else repr(d[pi-1].get_text()[:50]))
            if not len(ys) or pi==len(d) or '聲明' in d[pi-1].get_text()[:60]: continue
        y0=max(0,ys[0]-8);a=a[y0:ys[-1]+10].copy();f=f'{OUT}/{y}-{C}-{len(L)+1}.webp'
        if y in SC: a[a>238]=255;Image.fromarray(a).convert('RGB').save(f,quality=62,method=6)
        else: Image.fromarray(a).quantize(24,dither=0).convert('RGB').save(f,lossless=True,quality=90,method=5)
        L.append({'w':a.shape[1],'h':a.shape[0],'q':[[x[0],float(round(((x[3]-24)*Z-y0)/a.shape[0]*100,2))] for x in has]})
    P[f'{y}-{C}']=L;print(y,len(L),'頁',sum(os.path.getsize(f'{OUT}/{y}-{C}-{i+1}.webp') for i in range(len(L)))//1024,'KB')
f=H0+'/pages.json';A=json.load(open(f));A.update(P);json.dump(A,open(f,'w'),separators=(',',':'))

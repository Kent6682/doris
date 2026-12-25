import pymupdf,json,os
from PIL import Image
import numpy as np
Q=json.load(open('q.json'));OUT='/home/claude/doris/p';os.makedirs(OUT,exist_ok=True);Z=2.3
P={}
for y in range(106,116):
    d=pymupdf.open(f'{y}.pdf');qs=[q for q in Q[str(y)] if q[1]>1];P[y]=[]
    H=d[0].rect.height
    for pi in range(2,len(d)+1):
        C=y==106;r=pymupdf.Rect(24,24,571,H-24)
        pm=d[pi-1].get_pixmap(matrix=pymupdf.Matrix(Z,Z),clip=r,colorspace=pymupdf.csRGB if C else pymupdf.csGRAY,alpha=False)
        im=Image.frombytes('RGB' if C else 'L',(pm.width,pm.height),pm.samples)
        a=np.array(im);m=(a.min(2) if C else a)<200;ys=np.where(m.any(1))[0];y0=max(0,ys[0]-8);y1=ys[-1]+10
        im=im.crop((0,y0,im.width,y1))
        im.quantize(64 if C else 24,dither=0).convert('RGB').save(f'{OUT}/{y}-soc-{pi-1}.webp',lossless=True,quality=90,method=5)
        P[y].append({'w':im.width,'h':im.height,'q':[[n,float(round(((t-24)*Z-y0)/im.height*100,2))] for n,p,x0,t,b in qs if p==pi]})
    print(y,sum(os.path.getsize(f'{OUT}/{y}-soc-{i+1}.webp') for i in range(len(P[y])))//1024,'KB',[x['h'] for x in P[y]][:4],P[y][0]['q'])
json.dump(P,open('pages.json','w'))

import pymupdf,json,sys,os
from PIL import Image,ImageOps
import numpy as np
Q=json.load(open('q.json'));OUT='../../q';os.makedirs(OUT,exist_ok=True)
C=False
W={106:[7,8,9,24,38,39,50,52],107:[7,10,22,24,25,37,38,50],108:[9,11,21,36,42,51],109:[9,24,25,38,45,61,62,63],110:[7,21,22,23,24,39,53],111:[6,19,21,30,31,37,41,43],112:[5,8,20,30,32,39,44,45],113:[6,8,21,30,32,37,38],114:[7,8,9,21,22,50],115:[8,19,20,33,52,53,54]}
GRP={(109,61):61,(109,62):61,(109,63):61,(112,44):44,(112,45):44,(114,50):49,(115,52):52,(115,53):52,(115,54):52}
MASK={'106-7':[[30,230,328,241]],'106-9':[[405,593,565,660]],'106-24':[[355,543,565,632]],'106-38':[[284,418,565,440]],'106-39':[[30,418,285,436]],'107-38':[[350,488,565,512]],'108-9':[[458,424,565,490]],'108-21':[[383,118,565,210]],'109-9':[[330,591,565,612]],'109-24':[[335,597,565,650]],'109-25':[[30,590,336,643]],'109-45':[[300,606,565,626]],'110-7':[[30,150,356,189]],'110-39':[[375,186,565,320]],'110-53':[[430,160,565,300]],'111-43':[[30,283,355,330]],'112-45':[[285,768.5,312,800]],'110-24':[[285,768.5,312,800]],
'113-6':[[30,170,362,189]],'113-30':[[350,154,565,360]],'114-9':[[348,521,565,760]],'114-21':[[315,319,565,560]],'114-22':[[30,310,314,406],[30,310,565,320]],'115-8':[[398,500,565,720]],'115-20':[[374,350,565,460]],'115-33':[[393,574,565,660]]}   # "y-n":[[x0,y0,x1,y1],..] 頁面座標，塗白
BOT={'106-7':[236,0],'106-39':[423,0],'107-10':[629,775],'107-25':[0,775],'108-36':[200,0],'109-25':[598,0],'109-38':[539,0],'110-7':[164,321],'110-24':[0,773],'112-45':[0,773],'111-43':[186,322],'113-6':[176,0],'114-22':[318,0]}      # "y-n":[top,bottom] 覆寫
Z=2.6
def render(d,pi,y0,y1,masks=()):
    p=d[pi-1];r=pymupdf.Rect(30,y0,565,y1)
    pm=p.get_pixmap(matrix=pymupdf.Matrix(Z,Z),clip=r,colorspace=pymupdf.csRGB if C else pymupdf.csGRAY,alpha=False)
    im=Image.frombytes('RGB' if C else 'L',(pm.width,pm.height),pm.samples)
    a=np.array(im)
    for m in masks: a[max(0,int((m[1]-y0)*Z)):int((m[3]-y0)*Z),max(0,int((m[0]-30)*Z)):int((m[2]-30)*Z)]=255
    ys=np.where(((a.min(2) if C else a)<200).any(1))[0]; 
    return Image.fromarray(a[max(0,ys[0]-6):ys[-1]+8])
info={}
for y,ns in W.items():
    C=y==106;d=pymupdf.open(f'{y}.pdf');qs={}
    for n,pi,x0,t,b in Q[str(y)]:
        if pi>1: qs[n]=(pi,t)
    for n in ns:
        pi,t=qs[n];nx=qs.get(n+1);bot=nx[1]-4 if nx and nx[0]==pi else 765
        heads=[l for l in ([b[1] for b in d[pi-1].get_text('blocks') if '閱讀下列' in b[4] or '題組' in b[4]]) if t<l<bot]
        if heads: bot=min(heads)-4
        k=f'{y}-{n}'
        if k in BOT: t2,b2=BOT[k]; t=t2+4 if t2 else t; bot=b2 or bot
        parts=[render(d,pi,t-4,bot,MASK.get(k,[]))]
        if (y,n) in GRP:
            g=GRP[(y,n)];gp,gt=qs[g];hs=[l['bbox'][1] for b in d[gp-1].get_text('dict')['blocks'] for l in b.get('lines',[]) if '閱讀下列' in ''.join(s['text'] for s in l['spans']) and l['bbox'][1]<gt]
            if g==n: parts=[render(d,gp,max(hs)+1,bot,MASK.get(k,[]))]
            else: parts.insert(0,render(d,gp,max(hs)+1,gt-1))
        w=max(i.width for i in parts);H=sum(i.height for i in parts)+14*(len(parts)-1)
        im=Image.new('RGB' if C else 'L',(w,H),(255,)*3 if C else 255);yy=0
        for i in parts: im.paste(i,(0,yy));yy+=i.height+14
        a=np.array(im);xs=np.where(((a.min(2) if C else a)<200).any(0))[0];im=im.crop((max(0,xs[0]-10),0,min(w,xs[-1]+12),H))
        im=im.quantize(96 if C else 48);im.save(f'{OUT}/{k}.png');info[k]=(im.width,im.height)
json.dump(info,open('info.json','w'))
tot=sum(os.path.getsize(f'{OUT}/{k}.png') for k in info);print(len(info),tot//1024,'KB',info)

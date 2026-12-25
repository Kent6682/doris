# 找出每份題本的題號位置：python3 find.py <放 PDF 的資料夾> <科目名>，輸出 q.json。有文字層用文字，掃描檔用影像偵測
import pymupdf,re,json,sys,glob,os
import numpy as np
from PIL import Image
D,NAME=sys.argv[1:3];K=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../answers.json'));YK={'111s':'111參考','105r':'105重考'};R={}
def body(p):
    r=p.rect;pm=p.get_pixmap(dpi=300,colorspace=pymupdf.csGRAY);return np.array(Image.frombytes('L',(pm.width,pm.height),pm.samples))<120
for f in sorted(glob.glob(D+'/*.pdf')):
    y=os.path.basename(f)[:-4];d=pymupdf.open(f);n=len(K[YK.get(y,y)][NAME]);txt=sum(len(p.get_text()) for p in d);S=300/72;qs=[]
    if txt>2000:
        c=[]
        for pi,p in enumerate(d):
            if pi==0: continue
            for b in p.get_text('dict')['blocks']:
                for l in b.get('lines',[]):
                    t=''.join(s['text'] for s in l['spans']).strip();x0,y0,x1,y1=l['bbox'];m=re.match(r'^(\d{1,2})\s*[\.．]',t)
                    if m and 50<=x0<=80: c.append((int(m[1]),pi+1,round(x0),round(y0,1)))
        w=1
        for q in sorted(c,key=lambda q:(q[1],q[3])):
            if q[0]==w: qs.append(q);w+=1
    else:
        k=1
        for pi in range(1,len(d)):
            a=body(d[pi]);ys=np.where(a[:int(780*S),int(63*S):int(78*S)].sum(1)>1)[0];r=[]
            for v in ys:
                if r and v-r[-1][1]<8: r[-1][1]=v
                else: r.append([v,v])
            for p,q in [(p/S,q/S) for p,q in r if 5<=(q-p)/S<=12]:
                if not a[int(p*S):int(q*S),int(84*S):int(90*S)].any(): qs.append((k,pi+1,65,round(p-2,1)));k+=1
    R[y]=qs;print(y,'頁',len(d),[round(v) for v in d[0].rect[2:]],'字',txt,'題',len(qs),'／',n,'' if len(qs)==n else '★',[sum(q[1]==p for q in qs) for p in range(2,len(d)+1)])
json.dump(R,open(D+'/q.json','w'))

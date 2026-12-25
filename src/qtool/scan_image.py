import pymupdf,numpy as np,json
from PIL import Image
Q=json.load(open('q2.json'))
for y in('102','103'):
    d=pymupdf.open(f'{y}.pdf');n=1;o=[];S=300/72
    for pi in range(1,len(d)):
        pm=d[pi].get_pixmap(dpi=300,colorspace=pymupdf.csGRAY);a=np.array(Image.frombytes('L',(pm.width,pm.height),pm.samples))<120
        st=a[:int(780*S),int(63*S):int(78*S)].sum(1)>1;r=[];i=0;ys=np.where(st)[0]
        for v in ys:
            if r and v-r[-1][1]<8: r[-1][1]=v
            else: r.append([v,v])
        r=[(p/S,q/S) for p,q in r if 5<=(q-p)/S<=12]
        # 題號右側要有空白，再接內文
        g=[(p,q) for p,q in r if not a[int(p*S):int(q*S),int(84*S):int(90*S)].any()]
        for p,q in g: o.append((n,pi+1,65,round(p-2,1),round(q)));n+=1
        print(y,pi+1,len(g),[round(p) for p,_ in g])
    Q[y]=o;print(y,n-1)
json.dump(Q,open('q2.json','w'))

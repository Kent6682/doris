import pymupdf,re,json
K=json.load(open('/home/claude/ans/answers.json'));R={}
for y in ['102','103','104','105','106','107','108','109','110','111','111s','112','113','114','115']:
    d=pymupdf.open(f'{y}.pdf');k=K['111參考' if y=='111s' else y]['自然'];qs=[]
    for pi,p in enumerate(d):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip();x0,y0,x1,y1=l['bbox']
                m=re.match(r'^(\d{1,2})\s*[\.．]',t)
                if m and x0<p.rect.width*.2 and pi>0: qs.append((int(m[1]),pi+1,round(x0),round(y0,1),round(y1)))
    ns=[q[0] for q in qs];n=len(k)
    print(y,'pages',len(d),[round(v) for v in d[0].rect[2:]],'chars',[len(p.get_text()) for p in d][:4],'key',n,'miss',sorted(set(range(1,n+1))-set(ns)),'dup',sorted({a for a in ns if ns.count(a)>1}),'extra',[a for a in ns if a>n],'x',sorted({q[2] for q in qs})[:6])
    R[y]=qs
json.dump(R,open('q.json','w'))

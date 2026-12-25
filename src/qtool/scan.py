import pymupdf,re,json
R={}
for y in range(110,116):
    d=pymupdf.open(f'{y}.pdf');qs=[];foot=[];grp=[]
    for pi,p in enumerate(d):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip();x0,y0,x1,y1=l['bbox']
                m=re.match(r'^(\d{1,2})\.',t)
                if m and x0<p.rect.width*.2: qs.append((int(m[1]),pi+1,round(x0),round(y0),round(y1)))
                if '閱讀下列' in t or '題組' in t or '單題' in t: grp.append((pi+1,round(y0),t[:30]))
                if y0>p.rect.height*.86: foot.append((pi+1,round(y0),t[:12]))
    ns=[q[0] for q in qs]
    print(y,len(d),d[0].rect,'missing',sorted(set(range(1,55))-set(ns)),'dups',[n for n in set(ns) if ns.count(n)>1]);print(' grp',grp);print(' foot',foot[:8])
    R[y]=qs
json.dump(R,open('q.json','w'))

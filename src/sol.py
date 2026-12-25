# 整份題本的詳解。sol/<年>.txt 一題一段：
#   題號 科別(歷地公) 考點 我解出的答案／正解理由／A–D 逐項說明／+ 延伸／# 關鍵字=>想到什麼 | …
# 中國史的題目直接沿用 orig.py 和 keys.py，不重寫。解出的答案會和官方參考答案比對。
import re,os,orig,keys
DOM={'歷':'歷史','地':'地理','公':'公民','生':'生物','理':'理化','科':'地球科學',
     '字':'字音字形','詞':'詞語成語','法':'語法修辭','白':'白話閱讀','文':'文言閱讀','國':'國學常識'}
def key(y,c): return orig.KEY[{'111s':'111參考','105r':'105重考'}.get(str(y),str(y))][{'soc':'社會','nat':'自然','chi':'國文'}[c]]
def load(y,c='soc'):
    R={}
    p=f'sol/{y}.txt' if c=='soc' else f'sol/{y}-{c}.txt'
    for blk in (re.split(r'\n\s*\n',open(p).read().strip()) if os.path.exists(p) else []):
        L=blk.strip().split('\n');m=re.match(r'^(\d+) ([歷地公生理科字詞法白文國]) (.+) ([ABCD])$',L[0]);assert m,(y,L[0])
        n=int(m[1]);assert n not in R,(y,n)
        assert len(L)>=7,(y,n,len(L))
        nt=[]
        for i,z in enumerate('ABCD'): assert L[2+i].startswith(z+' '),(y,n,z);nt.append(L[2+i][2:])
        ext='';kw=[]
        for l in L[6:]:
            if l.startswith('+ '): ext=l[2:]
            elif l.startswith('# '): kw=[tuple(x.strip() for x in p.split('=>')) for p in l[2:].split(' | ')]
            else: raise ValueError((y,n,l))
        assert ext and kw and all(len(k)==2 for k in kw),(y,n)
        R[n]=dict(d=DOM[m[2]],t=m[3],k=m[4],w=L[1],n=nt,e=ext,kw=kw)
    K=key(y,c)
    for (yy,n),(k,why,nt) in orig.O.items():
        if c=='soc' and yy==y:
            assert n not in R,(y,n,'中國史重複');les,tp,ext=meta(y,n)
            R[n]=dict(d='歷史',t=tp,k=k,w=why,n=nt,e=ext,kw=keys.K[(y,n)],l=les)
    bad=[(n,r['k'],K[n-1]) for n,r in R.items() if r['k']!=K[n-1]]
    assert not bad,(y,'答案和官方不同',bad)
    return R
def meta(y,n):
    if (y,n) in orig.X: return orig.X[(y,n)]
    import quiz,content
    q=next(q for q in quiz.Q if q[:2]==(y,n));return q[2],next(e[4] for e in content.EX if e[:2]==(y,n)),q[10]
if __name__=='__main__':
    # 檢查：python3 sol.py 115 nat
    import sys
    y,c=sys.argv[1],sys.argv[2];R=load(int(y) if y.isdigit() else y,c);n=len(key(y,c))
    print('題數',len(R),'／',n,'缺',sorted(set(range(1,n+1))-set(R)))

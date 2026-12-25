# 歷屆試題：一年一科一份考卷。原版頁面在 p/<年>-<科>-<頁>.webp（qtool/pages.py 產生），資料在 p/<年>-<科>.js
import json,sol,orig
SUBJ={'soc':('社會','社會科',70),'nat':('自然','自然科',70),'chi':('國文','國文科',70)}   # 代碼：(表格欄名, 全名, 分鐘)
LB={'105r':'105 年國中教育會考重考（新店高中考場）','111s':'111 年國中教育會考參考試題本',102:'102 年試辦國中教育會考'}
PG=json.load(open('pages.json'))      # {"115-soc":[{w,h,q:[[題號,在頁面上的高度%],..]},..]}
def build():
    P={}
    for pid,pages in PG.items():
        ys,c=pid.split('-');y=int(ys) if ys.isdigit() else ys;name,full,mins=SUBJ[c];K=sol.key(y,c);S=sol.load(y,c)
        nums=[q[0] for p in pages for q in p['q']];assert nums==list(range(1,len(K)+1)),(pid,nums)
        q={n:S.get(n) or {'k':K[n-1]} for n in range(1,len(K)+1)}
        d=dict(id=pid,y=y,lb=LB.get(y,f'{y} 年國中教育會考'),s=name,f=full,min=mins,n=len(K),pages=pages,src=orig.URL.get(y,orig.HOME) if c=='soc' else orig.HOME,ans=orig.ANS.get(y,orig.HOME),q=q)
        if y==106 and c=='soc': d['note']='題本上的粉紅色字是官方檔案原本的浮水印。'
        open(f'../p/{pid}.js','w').write('paper('+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('},"','},\n"')+');\n')
        P[(y,name)]=(pid,len(K),sum('w' in v for v in q.values()))
    return P
P=build()
def html():
    return '''<section class="view" id="v-paper" data-title="歷屆試題"><header class="lh"><div><p class="crumb"><a href="#home">首頁</a>　›　<a href="#papers">歷屆試題</a></p><h2 id="p-t"></h2><p class="th" id="p-i"></p></div></header>
<div class="qbar pbar"><span class="qstat" id="p-st" role="status"></span><span class="qpg"><i id="p-pr"></i></span><span class="ptm"><b id="p-tm"></b><button type="button" id="p-tg"></button></span><button type="button" class="qsub" id="p-sub">交卷</button><button type="button" id="p-re">重新作答</button></div>
<div class="pask" id="p-ask" tabindex="-1" hidden></div><div class="qres" id="p-res" tabindex="-1" hidden></div><div id="p-pg"></div>
<div class="wrap alt"><p class="intro" id="p-src"></p></div><div class="pn"><a href="#papers">← 歷屆試題</a><a id="p-nx"></a></div></section>'''
CSS='''.lh .crumb a,.lh .th a{color:#fff}
.uq{border-top:1px solid var(--line);scroll-margin-top:-10px}.uhd{background:var(--field);color:#fff;padding:clamp(20px,2vw,32px) var(--g)}.uhd h3{font:700 clamp(26px,2.2vw,36px)/1.2 "LXGW WenKai TC","Noto Sans TC",serif;color:#fff;margin:0 0 4px}.uhd p{margin:0;font-size:17px}.uh{font-size:20px;padding:26px var(--g) 0;margin:0}.uh small{display:block;font-size:14px;font-weight:400;color:var(--soft)}.uq .qzs{padding-top:16px}.vy{background:var(--red)}
.qz{scroll-margin-top:64px}
.ulist{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:0 clamp(28px,4vw,72px)}.ulist li{margin:0;border-bottom:1px solid var(--line)}.ulist a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 18px;align-items:center;padding:14px 0;text-decoration:none;color:var(--ink)}.ul1 small{display:block;font-size:14px;color:var(--soft)}.ul1 strong{font-size:19px;color:var(--cob)}.ulist a:hover strong{color:var(--red)}.ul2{font-size:14px;color:var(--soft);text-align:end}.ulist .qpg{display:block;flex:none}.ul3{font-size:14px;font-weight:700;text-align:end;min-width:9em}
.uwr{margin-top:32px}.chips{display:flex;flex-wrap:wrap;gap:8px}.chips a,.chips button{display:inline-flex;gap:8px;align-items:center;min-height:44px;padding:4px 14px;border:1px solid var(--red);border-radius:6px;color:var(--red);background:var(--bg);text-decoration:none;font:inherit;font-size:15px;cursor:pointer;text-align:start}.chips b{color:inherit}
.ptm{display:flex;align-items:center;gap:10px}.ptm b{font-size:21px;font-variant-numeric:tabular-nums;color:var(--ink)}.ptm b.over{color:var(--red)}
.pask{background:light-dark(#fde3dd,#4a1c18);padding:18px var(--g);scroll-margin-top:64px}.pask p{margin:0 0 12px;font-size:17px}.pask button{min-height:46px;padding:4px 18px;border:1px solid var(--cob);border-radius:6px;background:var(--bg);color:var(--cob);font-weight:700;cursor:pointer;margin-right:10px}.pask .yes{background:var(--cob);color:var(--bg)}
.pg{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(290px,1fr);gap:clamp(18px,2vw,40px);padding:22px var(--g);border-bottom:1px solid var(--line);align-items:start}.pim .osw{padding:0;margin:0}.pim .osw img{max-width:none}.pim .osw.big img{width:1258px}.pim .ozm{margin:10px 0 0}
.pa{position:relative;align-self:stretch;display:grid;gap:14px;align-content:start}.aq{scroll-margin-top:64px}.ar{display:flex;align-items:center;gap:8px}.an{font:700 26px/1 "LXGW WenKai TC","Noto Sans TC",serif;color:var(--red);width:1.6em;flex:none}.ar button{width:54px;min-height:48px;border:1px solid var(--cob);border-radius:6px;background:var(--bg);color:var(--cob);font-weight:700;font-size:19px;cursor:pointer}.ar button:hover{background:var(--sky)}.ar button[aria-pressed=true]{background:var(--cob);color:var(--bg)}
.aq details{border-top:3px solid var(--line);padding-top:4px}.aq.ok details{border-color:light-dark(#0f6b57,#6fd6bd)}.aq.no details{border-color:var(--red)}.aq summary{display:grid;grid-template-columns:2.2em minmax(0,1fr) auto;gap:2px 8px;align-items:baseline;min-height:46px;padding:8px 0;cursor:pointer;list-style:none}.aq summary::-webkit-details-marker{display:none}.aq summary .an{width:auto}.aq summary em{font-style:normal;font-weight:700;font-size:15px}.aq.ok em{color:light-dark(#0f6b57,#6fd6bd)}.aq.no em{color:var(--red)}.aq summary i{font-style:normal;font-size:14px;color:var(--cob);text-decoration:underline}.aq summary i::before{content:"看詳解"}.aq [open] summary i::before{content:"收起"}
.js .aq .sol{display:block;margin:4px 0 12px;padding:14px 18px}.so{list-style:none;padding:0;margin:10px 0;display:grid;gap:7px}.so li{display:grid;grid-template-columns:1.6em minmax(0,1fr);margin:0;color:var(--soft)}.so .ok{color:var(--ink);font-weight:500}.sol h4 small{font-size:14px;font-weight:500;color:var(--soft);margin-left:10px}
.pno{color:var(--soft);margin:12px 0 0}.plist h4{margin:14px 0 6px}.plist .chips{margin:0}
@media(min-width:1000px){.pg:not(.dn) .pa{display:block}.pg:not(.dn) .aq{position:absolute;inset-inline:0;top:calc(var(--y) - 8px)}.dn .pim{position:sticky;top:var(--st,120px)}}
@media(max-width:999px){.pg{grid-template-columns:minmax(0,1fr)}.pg:not(.dn) .pa{grid-template-columns:repeat(auto-fill,minmax(270px,1fr))}.pim .ozm{display:inline-block}}
#v-paper .th{max-width:62em}#v-paper h2{text-wrap:pretty}
@media(max-width:700px){.pg{padding-inline:12px}#p-re:not(.sh){display:none}.pbar .qpg{display:none}.pbar{gap:6px 10px}.ptm b{font-size:18px}.ptm{gap:6px}.ulist a{grid-template-columns:minmax(0,1fr) auto}.ar button{flex:1;width:auto}}
'''

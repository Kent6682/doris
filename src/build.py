import re,html
import content as C, art, dynasty, quiz, lines, keys, home, paper
from content import L,EX,CNT,YR,icon
ICON={'sys':'M9 3h6v5H9zM3 16h6v5H3zM15 16h6v5h-6zM12 8v4M6 16v-4h12v4','war':'M4 4l13 13M20 4L7 17M4 15l5 5M20 15l-5 5','doc':'M6 3h12v18H6zM9 8h6M9 12h6M9 16h3','ship':'M3 15h18l-3 5H6zM12 3v12M12 4l6 8h-6','man':'M12 4a4 4 0 1 1 0 8 4 4 0 0 1 0-8zM4 21c0-5 4-7 8-7s8 2 8 7','book':'M4 5c3-1 6-1 8 1 2-2 5-2 8-1v14c-3-1-6-1-8 1-2-2-5-2-8-1zM12 6v14','tech':'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM16 8l-2.500 5.500L8 16l2.500-5.500z','pag':'M12 2v3M5 9l7-4 7 4zM8 9v5M16 9v5M3 14h18M6 14v7h12v-7M10 21v-4h4v4','rice':'M12 21V9M12 9c-3-1-4-3-4-6 3 1 4 3 4 6zM12 15c-3 0-5-1-6-4 3 0 5 1 6 4zM12 12c3 0 5-1 6-4-3 0-5 1-6 4zM12 18c3 0 5-1 6-4-3 0-5 1-6 4z','city':'M3 21V9h18v12zM3 9V5h4v4M10 9V5h4v4M17 9V5h4v4M9 21v-5a3 3 0 0 1 6 0v5','flag':'M5 21V3M5 4h13l-3 4 3 4H5','seal':'M4 4h16v16H4zM8 8h8v8H8zM12 8v8'}
ic=lambda n,c='':f'<svg class="ic {c}" aria-hidden="true"><use href="#i-{n}"/></svg>'
SYM='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+''.join(f'<symbol id="i-{k}" viewBox="0 0 24 24"><path d="{v}"/></symbol>' for k,v in ICON.items())+'<pattern id="hat" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path class="htp" d="M0 0V9"/></pattern><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs></svg>'
def art_(k):
    return {'street':art.street,'may4':art.may4,'gdp':art.gdp}[k]() if k in('street','may4','gdp') else open(f'maps/{k}.svg').read()
GEO={'street','may4','gdp'}
star=lambda n:3 if n>=4 else 2 if n>=2 else 1
LV={3:'最優先',2:'第二輪',1:'補強'}
def exrow(e,les=False):
    y,q,l,t,c,x=e
    return f'<li><span class="yq">{y} 年第 {q} 題</span><span class="qt">{t}'+(' <i class="x">跨科</i>' if x else '')+f'</span><span class="qc">{c}</span></li>'
def qlink(i): return f'<p><a class="go" href="#u{i}">練習這一課的題目</a></p>'
def lesson(i):
    d=L[i];ms=d['maps'];n=CNT[i]
    tabs='' if len(ms)<2 else '<div class="tabs" role="tablist">'+''.join(f'<button type="button" role="tab" data-m="{i}-{j}" aria-selected="{"true" if j==0 else "false"}">{m[1]}</button>' for j,m in enumerate(ms))+'</div>'
    figs=''.join(f'<figure class="fig{" on" if j==0 else ""}" id="f{i}-{j}"><div class="mb">{art_(k)}</div><figcaption><strong>{t}</strong>{c}'+('' if k in GEO else '<small>海岸線依今日地形，疆域與路線為示意。</small>')+('<small>資料：世界銀行，GDP 年成長率。官方統計，早年數字的可信度有學者質疑。</small>' if k=='gdp' else '')+'</figcaption></figure>' for j,(k,t,c) in enumerate(ms))
    ex=[e for e in EX if e[2]==i]
    exh=('<ul class="exl">'+''.join(exrow(e) for e in ex)+'</ul>') if ex else '<p>近 5 年沒有直接命題。袁世凱、二十一條和山東問題會連到五四運動，仍要讀。</p>'
    arts=C.arts(i);cards=''
    for a in arts:
        h=re.search(r'<h3>(.*?)</h3>',a).group(1);body=a.replace(f'<h3>{h}</h3>','')
        last='複習時' in h
        cards+=f'<article class="{"tip" if last else ""}"><h4>{ic("seal" if last else icon(h))}{"提醒與連結" if last else h}</h4>{body}</article>'
    pv=f'<a href="#l{i-1}">← {L[i-1]["nav"]}</a>' if i>1 else '<a href="#history">← 中國史</a>'
    nx=f'<a href="#l{i+1}">{L[i+1]["nav"]} →</a>' if i<12 else '<a href="#exam">考題分析 →</a>'
    return f'''<section class="view les" id="v-l{i}" data-title="{d['nav']}">
<header class="lh"><div><p class="no">{d['book']}</p><h2>{d['t']}</h2><p class="th">{d['th']}</p></div><div class="side"><p class="cnt"><strong>{n}</strong>題，近 5 年會考<span class="lv{star(n)}">{LV[star(n)]}</span></p><p class="map">課綱 {d['code']}　翰林 {d['han']}</p></div></header>
{lines.html(i,ic,EX)}
<div class="top"><div class="figs">{tabs}{figs}</div>
<div class="mid"><h3>{ic('flag')}三個必記</h3><ol class="must">{''.join(f'<li>{m}</li>' for m in d['must'])}</ol><h3>{ic('sys')}{d['dt']}</h3><div class="dia">{d['dia']}</div></div>
<div class="rt"><h3 class="rd">{ic('seal')}會考考過什麼</h3>{exh}{qlink(i)}<details class="ask"><summary><span>想一想</span>{d['q']}<em>看答案</em></summary><p>{d['a']}</p></details></div></div>
<div class="full"><div class="fh"><h3>完整重點</h3><button type="button" class="hide" aria-pressed="false">遮住關鍵詞，自我測驗</button></div><div class="cards">{cards}</div></div>
{quiz.unit(ic,L,EX,i)}
<div class="pn">{pv}<a href="#history">中國史</a>{nx}</div></section>'''
mx=max(CNT.values())
order=sorted(range(1,13),key=lambda i:(-CNT[i],i))
prio=''.join(f'<li class="s{star(CNT[i])}"><a href="#l{i}"><span class="pn1">{L[i]["nav"]}</span><span class="pb"><i style="width:{CNT[i]/mx*100:.0f}%"></i></span><span class="pv">{CNT[i]} 題</span></a></li>' for i in order)
cardsH=''.join(f'<a class="lc" href="#l{i}"><span class="tb" data-src="{i}-{2 if i==10 else 0}"></span><span class="lt"><small>{L[i]["book"]}</small><strong>{L[i]["t"]}</strong><em>{L[i]["must"][0]}</em></span><span class="lvb lv{star(CNT[i])}">{LV[star(CNT[i])]}</span></a>' for i in range(1,13))
T=[('商周','1','前 1600–前 221',-1600,-221,[[('商',-1600,-1046),('西周',-1046,-771),('春秋',-770,-476),('戰國',-475,-221)]]),
('秦漢到隋唐','1、2','前 221–960',-221,960,[[('秦',-221,-207),('西漢',-202,8),('新',9,23),('東漢',25,220),('三國',220,280),('東晉',317,420),('南北朝',420,589),('唐',618,907),('五代',907,960)],[('西晉',266,316),('隋',581,618)]]),
('宋元','3','960–1368',960,1368,[[('北宋',960,1127),('南宋',1127,1279),('元',1279,1368)],[('遼（916 起）',960,1125),('蒙古',1206,1271)],[('西夏',1038,1227)],[('金',1115,1234)]]),
('明清','4','1368–1840',1368,1840,[[('明',1368,1644),('清',1644,1840)],[('後金到清',1616,1644)]]),
('晚清','5、6','1840–1912',1840,1912,[[('晚清',1840,1912)],[('太平天國',1851,1864),('新政與立憲',1901,1911)],[('自強運動',1861,1895)]]),
('民國大陸時期','7–10','1912–1949',1912,1949,[[('北京政府',1912,1928),('國民政府（1948 年行憲）',1928,1949)],[('北伐',1926,1928),('十年建設',1928,1937),('中日戰爭',1937,1945),('內戰',1946,1949)]]),
('1949 年以後','11、12','1949–今',1949,2026,[[('中華人民共和國',1949,2026)],[('中華民國在臺灣',1949,2026)],[('韓戰',1950,1953),('大躍進',1958,1962),('文革',1966,1976),('改革開放以後',1978,2026)]])]
def tl():
    o=''
    for n,ls,y,a,b,lanes in T:
        f=re.match(r'\d+',ls).group()
        o+=f'<div class="era"><a href="#l{f}"><strong>{n}</strong><span>{y}</span><span>第 {ls} 課</span></a><div>'
        for k,l in enumerate(lanes):
            o+=f'<div class="lane{" low" if k else ""}">'+''.join(f'<span style="left:{(s-a)/(b-a)*100:.2f}%;width:{(e-s)/(b-a)*100:.2f}%{";z-index:2" if (e-s)/(b-a)<.025 else ""}">{t}</span>' for t,s,e in l)+'</div>'
        o+='</div></div>'
    return o
HOME=f'''<section class="view" id="v-history" data-title="中國史"><header class="hero"><p class="crumb"><a href="#home">首頁</a>　›　社會　›　歷史</p><h1>中國史</h1><p class="lead">八年級「中國與東亞」12 課，用地圖、圖解和近 5 年會考題整理重點。點任一時期或課次開始讀。</p><div class="tlw">{tl()}</div><p class="note">分期照 108 課綱主題與課次。每列比例尺不同，寬度依年數換算。　<a href="#dynasty">看每次改朝換代的原因</a></p></header>
<div class="wrap pr"><div><h2>先讀哪幾課？</h2><p>近 5 年（111–115 年）270 題社會科中，屬於這個範圍的有 33 題，平均每年 6 到 8 題。長條是各課題數。</p><ol class="prio">{prio}</ol></div>
<div class="find"><h2>五年考題看出的規律</h2><dl><dt>晚清占三分之一</dt><dd>晚清變革 7 題、晚清社會 4 題，共 11 題。條約、改革、租界是最值得花時間的部分。</dd><dt>統治與選才，每年都考</dt><dd>封建、郡縣、九品官人、科舉、戶籍，五年各出一題。</dd><dt>清末女性，連續三年出現</dt><dd>112、113、114 年都考了女學、參政或女權思潮。</dd><dt>給素材，考判斷</dt><dd>多半是史料、文物、圖表或歌詞，要從線索判斷時代，很少直接問年份。</dd></dl><p><a class="go" href="#quiz">到單元練習</a>　<a href="#exam">看考題分析</a></p></div></div>
<div class="wrap alt"><h2>12 課</h2><div class="lcs">{cardsH}</div></div>
<div class="wrap tools"><a href="#quiz"><strong>單元練習</strong>各課題目與作答進度，附詳解</a><a href="#keys"><strong>關鍵字速查</strong>看到什麼，想到什麼</a><a href="#dynasty"><strong>改朝換代</strong>20 次政權交替的原因</a><a href="#compare"><strong>比較表</strong>制度、條約、改革並排看</a><a href="#chron"><strong>對照年表</strong>同一時間，臺灣和世界在做什麼</a><a href="#trap"><strong>易混淆</strong>人物、事件先後、名詞</a><a href="#about"><strong>版本與來源</strong>資料出處、更新紀錄</a></div></section>'''
def exam():
    ys=range(111,116)
    m='<table class="heat"><thead><tr><th>課次</th>'+''.join(f'<th>{y}</th>' for y in ys)+'<th>合計</th></tr></thead><tbody>'
    for i in range(1,13):
        m+=f'<tr><th><a href="#l{i}">{i} {L[i]["nav"]}</a></th>'
        for y in ys:
            q=[str(e[1]) for e in EX if e[0]==y and e[2]==i and not e[5]]
            m+=f'<td class="n{min(len(q),2)}">{"第 "+"、".join(q)+" 題" if q else ""}</td>'
        m+=f'<td class="sum">{CNT[i]}</td></tr>'
    m+='<tr><th>各年題數</th>'+''.join(f'<td class="sum">{YR[y]}</td>' for y in ys)+'<td class="sum">33</td></tr></tbody></table>'
    g=''.join(f'<div class="eg"><h3><a href="#l{i}">{L[i]["nav"]}</a></h3><ul class="exl">'+''.join(exrow(e) for e in EX if e[2]==i)+'</ul></div>' for i in range(1,13) if any(e[2]==i for e in EX))
    return f'''<section class="view" id="v-exam" data-title="考題分析"><div class="wrap"><h2>近 5 年會考題分析（111–115 年）</h2><p class="intro">下表是「中國與東亞」範圍的題目。每題只寫考什麼和破題線索，完整題目請看官方試題本。</p><div class="scroll">{m}</div>
<div class="tri3"><div><h3>怎麼用這張表</h3><p>先讀題數多的課，再用下方的線索練習「看到什麼，想到什麼」。民初 0 題，宋元、新思潮、中共、當代東亞各 1 題，不代表不考，只是排在後面。</p></div><div><h3>分類方式</h3><p>一題只歸一課。跨到公民、地理或臺灣史的 3 題另標「跨科」，不列入 33 題。分類是本站整理，不是官方分類。</p></div><div><h3>要留意的地方</h3><p>111 到 115 年的題目與答案都已對照官方試題本和參考答案。</p></div></div>
{quiz.repeat()}<h2 class="mt">每一題考什麼、怎麼破題</h2><p style="margin-top:12px"><a class="go" href="#quiz">到單元練習</a></p><div class="egs">{g}</div></div></section>'''
def tool(i,n): return f'<section class="view" id="v-{i}" data-title="{n}"><div class="wrap{" alt" if i=="chron" else ""}">{C.sec(i)}</div></section>'
ABOUT='''<section class="view" id="v-about" data-title="版本與來源"><div class="wrap"><h2>版本與來源</h2><div class="tri3"><div><h3>更新紀錄</h3><dl class="ver"><dt>v3.3（2026-12-25）</dt><dd>歷屆試題加入國文科 102 到 115 年、105 年重考和 111 年參考試題本，每題都有詳解。</dd><dt>v3.2（2026-12-25）</dt><dd>把兩種練習分開。「單元練習」放在每一課最後，選完答案就看詳解；「歷屆試題」改成一年一份完整考卷，可以計時，交卷後看成績與詳解。放上社會科與自然科 102 到 115 年，以及 111 年參考試題本。</dd><dt>v3.1（2026-12-25）</dt><dd>各頁左右留白加寬。整理 102 到 115 年各科官方參考答案，供之後的線上作答計分。</dd><dt>v3.0（2026-12-25）</dt><dd>網站改名為「會考複習」。首頁分成「各科學習」和「歷屆試題」兩區，原本的中國史首頁移到「社會 › 歷史 › 中國史」。</dd><dt>v2.5（2026-12-25）</dt><dd>歷屆原題加入 106 到 109 年 30 題，共 73 題，由新到舊排列。考題分析新增「十年反覆出現的考點」。</dd><dt>v2.4（2026-12-25）</dt><dd>歷屆原題直接顯示官方題本的原版畫面，不用另外開檔案。加入 110 年 7 題，共 43 題。</dd><dt>v2.3（2026-12-25）</dt><dd>歷屆原題改為直接開官方題本，題目一字不差；作答、計分與詳解都照原題的選項。先前的 36 題改編題移到「變化題」並標明。</dd><dt>v2.2（2026-12-25）</dt><dd>新增「複習考」：依近 5 年會考 36 題的考點編寫，標明年度與題號，附答案、逐一選項說明和延伸。可依年度、課次篩選，有練習與考試兩種方式。每題加上「看到關鍵字，想到什麼」，並彙整成關鍵字速查頁。每課開頭加上分階段的時間線，標出考過的事件，並可玩「先後排一排」。</dd><dt>v2.1（2026-12-25）</dt><dd>新增「改朝換代」：20 次政權交替的遠因、導火線、換手方式，以及原因對照表與王朝循環圖。</dd><dt>v2.0（2026-12-25）</dt><dd>改成主頁加 12 課的網站。新增 22 張地圖、每課圖解、近 5 年會考題分析、遮住關鍵詞的自我測驗。時間軸改照課綱與課次分。依歷史教學審稿修正約 30 處敘述。</dd><dt>v1.0（2026-12-25）</dt><dd>12 課文字重點、比較表、對照年表。</dd></dl></div><div><h3>內容怎麼來的</h3><p>課次與課綱代碼來自課綱和 114 學年度學校課程計畫。史實細節依通行的歷史知識撰寫，沒有逐頁核對課本。標「補充」的是課程計畫沒有明列的背景。用字和課本不同時，以學校課本為準。</p></div><div><h3>地圖怎麼看</h3><p>海岸線、河流採用 Natural Earth 的今日地形資料。古代疆域、勢力範圍和路線是示意，用來看相對位置，不是精確邊界。黃河在歷史上多次改道，圖上是今日河道。</p></div></div>
<h3 class="mt">課綱與課程</h3><ul class="src"><li><a href="https://www.naer.edu.tw/upload/1/16/doc/819/十二年國民基本教育課程綱要國民中小學暨普通型高級中等校-社會領域.pdf">國家教育研究院：社會領域課程綱要</a></li><li><a href="https://course.cyc.edu.tw/upfile/course114/sub1/15936623193479713.pdf">義竹國中 114 學年度八年級歷史計畫（康軒）</a></li><li><a href="https://course.cyc.edu.tw/upfile/course114/sub1/15931731452042929.pdf">溪口國中 114 學年度八年級歷史計畫（翰林）</a></li></ul>
<h3 class="mt">會考試題</h3><ul class="src"><li><a href="https://cap.rcpet.edu.tw/exam/106/106P_Society150DPI.pdf">106 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/exam/107/107P_Society.pdf">107 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/exam/108/108P_Society150DPI.pdf">108 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/exam/109/109P_Society150DPI.pdf">109 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/exam/110/110P_Society.pdf">110 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/exam/111/111P_Society.pdf">111 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/exam/112/112P_Society.pdf">112 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/exam/113/113P_Society.pdf">113 年社會科試題本（官方）</a></li><li><a href="https://drive.google.com/file/d/1vFl3qctoBXYcCtWbAqKUqhekIMgV6q-m/view">114 年社會科試題本（官方）</a></li><li><a href="https://drive.google.com/file/d/1ITxBlFhNSIbg1u1C7FrU2ODk951wt-RT/view">115 年社會科試題本（官方）</a></li><li><a href="https://cap.rcpet.edu.tw/examination.html">歷屆試題與參考答案（官方）</a></li></ul>
<h3 class="mt">數據與其他</h3><ul class="src"><li><a href="https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=CN">世界銀行：中國 GDP 年成長率</a></li><li><a href="https://www.naturalearthdata.com/">Natural Earth 地圖資料</a></li><li><a href="https://www.taiwannews.com.tw/zh/news/6232746">Taiwan News：東帝汶加入東協</a></li></ul></div></section>'''
opts='<optgroup label="會考複習"><option value="home">首頁</option><option value="subjects">各科學習</option><option value="papers">歷屆試題</option></optgroup><optgroup label="社會　中國史"><option value="history">中國史目錄</option>'+''.join(f'<option value="l{i}">{i} {L[i]["nav"]}</option>' for i in range(1,13))+'<option value="exam">考題分析</option><option value="quiz">單元練習</option><option value="keys">關鍵字速查</option><option value="dynasty">改朝換代</option><option value="compare">比較表</option><option value="chron">對照年表</option><option value="trap">易混淆</option></optgroup><optgroup label="歷屆試題">'+''.join(f'<option value="p{pid}">{home.YN(y)}　{s}</option>' for s in ('國文','社會','自然') for y in home.YEARS for pid in [paper.P.get((y,s),('',))[0]] if pid)+'</optgroup><optgroup label="網站"><option value="about">版本與來源</option></optgroup>'
NAV=f'''<nav aria-label="主選單"><a class="br" href="#home">會考複習<small>v3.3</small></a><div class="nl nm"><a href="#subjects">各科學習</a><a href="#papers">歷屆試題</a></div><div class="nl nc"><a class="t" href="#history">中國史</a>{''.join(f'<a href="#l{i}" title="{L[i]["t"]}">{L[i]["nav"]}</a>' for i in range(1,13))}<a class="t" href="#exam">考題分析</a><a class="t" href="#quiz">單元練習</a><a class="t" href="#keys">關鍵字</a><a class="t" href="#dynasty">改朝換代</a><a class="t" href="#compare">比較表</a><a class="t" href="#chron">年表</a><a class="t" href="#trap">易混淆</a></div><label class="sel"><span>前往</span><select id="go">{opts}</select></label></nav>'''
css=open('site.css').read()+open('map.css').read()+open('late.css').read()+home.CSS+paper.CSS
js=open('site.js').read().replace('/*HOME*/',home.JS).replace('/*PAPER*/',open('paper.js').read())
STK='''<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true});document.documentElement.classList.add('js')</script>'''
out=f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<title>會考複習</title>
<meta name="claude:search" content="國中教育會考複習網站。首頁分成「各科學習」和「歷屆試題」。各科學習目前是社會科中國史 12 課，有地圖、時間線、圖解和三個必記，每課最後可直接做單元練習。歷屆試題可寫國文、社會與自然科的整份歷年考卷，看官方題本原版畫面作答、計時、交卷，並看成績和每題詳解。鈷藍、朱紅與白底配色，另有改朝換代、比較表與年表。">
<meta name="description" content="國中教育會考複習：各科學習重點與每年歷屆試題，附詳解。">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC:wght@700&family=Noto+Sans+TC:wght@400;500;700&display=swap">
<style>
{css}</style>
{STK}
</head>
<body>
{SYM}
{NAV}
<main>
{home.html()}
{HOME}
{''.join(lesson(i) for i in range(1,13))}
{exam()}
{quiz.page(ic,L,EX)}
{paper.html()}
{keys.page(ic,L,EX)}
{dynasty.page(ic,L)}
{tool('compare','比較表')}
{tool('chron','對照年表')}
{tool('trap','易混淆')}
{ABOUT}
</main>
<footer>會考複習 v3.3　2026-12-25　<a href="#about">版本與來源</a></footer>
<div id="tip" role="status" hidden></div>
<script>
{js}</script>
</body>
</html>
'''
open('../index.html','w').write(out);print(len(out.encode())//1024,'KB')

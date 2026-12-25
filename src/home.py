# 網站首頁：1 各科學習、2 歷屆試題。加新科目改 SUB；題本由 paper.py 讀 pages.json 自動列出。
import orig,paper
YEARS=[115,114,113,112,111,'111s',110,109,108,107,106,105,'105r',104,103,102]
YN=lambda y:{'111s':'111 參考','105r':'105 重考'}.get(y,f'{y} 年')
# 科目：(名稱, 已完成的單元 HTML, [準備中的單元])
def ready():
    return f'''<div class="rdy"><a class="rm" href="#history"><span class="tb" data-src="3-0"></span><span class="rt2"><small>歷史　八年級</small><strong>中國史</strong><span>12 課，有地圖、時間線和三個必記</span></span></a><p class="rl"><a href="#history">開始讀</a><a href="#quiz">單元練習</a><a href="#keys">關鍵字速查</a><a href="#dynasty">改朝換代</a><a href="#exam">考題分析</a></p></div>'''
def subs():
    SUB=[('社會',ready(),['臺灣史　七年級','世界史　九年級','地理','公民']),
         ('國文','',['國文','寫作測驗']),('英語','',['閱讀','聽力']),('數學','',['數學']),('自然','',['生物','理化','地球科學'])]
    return ''.join(f'<article class="sb{" has" if h else ""}"><h3>{n}</h3>{h}<ul>'+''.join(f'<li>{p}<span>準備中</span></li>' for p in ps)+'</ul></article>' for n,h,ps in SUB)
# 歷屆試題：(年度, 科目) → 按鈕 HTML；沒有的就是空位
def papers():
    PAPER={k:f'<a class="pon" href="#p{pid}" data-p="{pid}" data-n="{YN(k[0])}{k[1]}"><span>寫整份考卷</span><small>{n} 題</small></a>' for k,(pid,n,_) in paper.P.items()}
    S=['社會','國文','英語','數學','自然']
    rows=''.join(f'<tr><th scope="row">{YN(y)}</th>'+''.join(f'<td><span class="sn">{s}</span>{PAPER.get((y,s)) or "<span class=slot><i>還沒放上</i></span>"}</td>' for s in S)+'</tr>' for y in YEARS)
    return f'<table class="ytb"><thead><tr><th scope="col">年度</th>'+''.join(f'<th scope="col">{s}</th>' for s in S)+f'</tr></thead><tbody>{rows}</tbody></table>'
def html():
    return f'''<section class="view on" id="v-home" data-title="首頁"><header class="hero hm"><div><h1>會考複習</h1><p class="lead">平常照單元讀和練習，考前挑一個年度寫整份考卷。</p><p class="cta"><a href="#subjects">各科學習</a><a href="#papers">歷屆試題</a><a class="cont" hidden></a></p></div><p class="cd"><span>距離 116 年會考</span><strong id="cd"></strong><small>2027 年 5 月 15、16 日</small></p></header>
<div class="wrap" id="s-subjects"><h2>各科學習</h2><p class="intro">讀完一課，馬上練習那一課的題目，選完答案就看詳解。</p><div class="subs">{subs()}</div></div>
<div class="wrap alt" id="s-papers"><h2>歷屆試題</h2><p class="intro">一年一份完整考卷，題目是官方題本的原版畫面。照考試的方式寫完再交卷，交卷後每一題都有詳解。虛線格的題本還沒放上。</p>{papers()}</div></section>'''
CSS='''.hm{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px 48px;align-items:end}.hm .lead{margin-bottom:22px}.cta{display:flex;flex-wrap:wrap;gap:10px;margin:0}.cta a{color:#fff;border:2px solid #fff;border-radius:6px;min-height:46px;display:inline-flex;align-items:center;padding:0 20px;font-weight:700;text-decoration:none}.cta a:hover{background:#fff;color:#1c3fae}.cta .cont{background:#fff;color:#1c3fae}.cta [hidden]{display:none}
.cd{margin:0;text-align:end;display:grid;gap:2px}.cd span{font-size:17px}.cd strong{font:700 clamp(54px,6vw,92px)/1 "LXGW WenKai TC","Noto Sans TC",serif}.cd small{font-size:15px}
.subs{display:grid;grid-template-columns:minmax(0,2.4fr) repeat(4,minmax(0,1fr));gap:28px;margin-top:22px}.sb{border-top:4px solid var(--line);padding-top:14px}.sb.has{border-color:var(--cob)}.sb h3{font:700 30px/1.2 "LXGW WenKai TC","Noto Sans TC",serif;margin-bottom:12px;color:var(--ink)}.sb.has h3{color:var(--cob)}.sb ul{list-style:none;margin:0;padding:0}.sb li{display:flex;justify-content:space-between;gap:10px;padding:10px 0;margin:0;border-bottom:1px solid var(--line);color:var(--soft)}.sb li span{font-size:14px}
.sb.has ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 28px}
.rdy{background:var(--sky);border-radius:8px;overflow:hidden;margin-bottom:10px}.rm{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);color:var(--ink);text-decoration:none}.rm .tb{aspect-ratio:auto;min-height:190px;position:relative}.rm .tb svg{position:absolute;inset:0}.rt2{display:flex;flex-direction:column;justify-content:center;gap:4px;padding:18px 22px}.rt2 small{font-size:15px;color:var(--soft)}.rt2 strong{font:700 34px/1.2 "LXGW WenKai TC","Noto Sans TC",serif;color:var(--cob)}.rm:hover strong{color:var(--red)}
.rl{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:14px 18px}.rl a{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:1px solid var(--cob);border-radius:6px;color:var(--cob);background:var(--bg);font-weight:700;font-size:15px;text-decoration:none}.rl a:first-child{background:var(--cob);color:var(--bg)}.rl a:hover{border-color:var(--red);color:var(--red)}.rl a:first-child:hover{background:var(--red);color:var(--bg)}
.ytb{table-layout:fixed;margin-top:20px;font-size:16px}.ytb thead th{font-size:17px;border-bottom:2px solid var(--cob)}.ytb th:first-child{width:8em}.ytb tbody th{font:700 24px/1.2 "LXGW WenKai TC","Noto Sans TC",serif;vertical-align:middle;white-space:nowrap;color:var(--cob)}.ytb td{vertical-align:middle;padding:7px 8px}.ytb .sn{display:none}.pon{display:flex;min-height:46px;flex-wrap:wrap;align-items:baseline;gap:0 10px;background:var(--cob);color:var(--bg);border-radius:6px;padding:10px 14px;font-weight:700;text-decoration:none}.pon small{font-weight:500;font-size:14px}.pon:hover{background:var(--red)}.slot{display:block;border:1px dashed light-dark(#9fb2e0,#3d4f94);border-radius:6px;min-height:46px}.slot i{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.crumb{margin:0 0 8px;font-size:15px}.crumb a{color:#fff}
body:not(.inh) .nc,.inh .nm{display:none}.nm{justify-content:flex-start;gap:8px}.nm a{padding-inline:12px;font-size:16px}
@media(max-width:1660px){body:not(.inh) .nm{display:flex}body:not(.inh) .sel{margin-left:0}}
@media(max-width:1180px){.subs{grid-template-columns:repeat(4,minmax(0,1fr))}.sb.has{grid-column:1/-1}}
@media(max-width:760px){.hm{grid-template-columns:minmax(0,1fr)}.cd{text-align:start}.subs{grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}.rm{grid-template-columns:minmax(0,1fr)}.rm .tb{min-height:150px}body:not(.inh) .nm{display:none}body:not(.inh) .sel{margin-left:auto}
.ytb,.ytb tbody{display:block}.ytb thead{display:none}.ytb tr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;padding:14px 0;border-bottom:1px solid var(--line)}.ytb th:first-child{width:auto;grid-column:1/-1;padding:0;border:0}.ytb td{padding:0;border:0}.ytb td:nth-child(2){grid-column:1/-1}.ytb .sn{display:block;font-size:14px;text-align:center;color:var(--soft);border:1px dashed light-dark(#9fb2e0,#3d4f94);border-radius:6px;padding:8px 2px}.ytb .slot{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);padding:0;border:0}.ytb td:nth-child(2) .sn{display:none}}
'''
JS='''const cdE=$('#cd');if(cdE){const n=new Date(),d=Math.round((Date.UTC(2027,4,15)-Date.UTC(n.getFullYear(),n.getMonth(),n.getDate()))/864e5);if(d>0)cdE.textContent=d+' 天';else{cdE.textContent=d>-2?'今天考試':'已結束';cdE.previousElementSibling.textContent='116 年會考'}}
'''

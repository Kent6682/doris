/* 歷屆試題：一次載入一份考卷，作答和單元練習分開記錄 */
const PD={},CK='ABCD',esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),pk=id=>'hx-paper-'+id;
self.paper=d=>{PD[d.id]=d};
let pd=null,ps=null,tk=null;
const E=i=>document.getElementById('p-'+i),pn=()=>Object.keys(ps.a).length,pok=n=>ps.a[n]===CK.indexOf(pd.q[n].k),nums=()=>Array.from({length:pd.n},(_,i)=>i+1);
const psave=()=>{put(pk(pd.id),{...ps,n:pd.n,g:nums().filter(pok).length});homeP()};
const homeP=()=>{let c=null;$$('.pon').forEach(a=>{const s=get(pk(a.dataset.p)),k=s?Object.keys(s.a||{}).length:0,m=$('small',a);if(!m.dataset.d)m.dataset.d=m.textContent;m.textContent=s?.done?`答對 ${s.g}／${s.n}`:k?`已寫 ${k}／${s.n}`:m.dataset.d;if(k&&!s.done&&!c)c=[a,k,s.n]});const b=$('.cont');b.hidden=!c;if(c){b.href=c[0].hash;b.textContent=`接著寫 ${c[0].dataset.n}（${c[1]}／${c[2]}）`}};
const clock=()=>{const L=pd.min*60-(ps.t||0),x=Math.abs(L),b=E('tm');b.textContent=(L<0?'超時 ':'')+Math.floor(x/60)+':'+String(x%60).padStart(2,'0');b.classList.toggle('over',L<0);b.parentNode.hidden=!!ps.done;E('tg').textContent=tk?'暫停':ps.t?'繼續計時':'開始計時'};
const halt=()=>{if(tk){clearInterval(tk);tk=null;psave()}};
const solP=(r,n)=>{
  if(!r.w)return`<div class="sol"><h4>答案 ${r.k}</h4><p>這一題的詳解還在整理。</p></div>`;
  return`<div class="sol"><h4>答案 ${r.k}<small>${esc(r.d)}　${esc(r.t)}</small></h4><p>${esc(r.w)}</p><ol class="so">${r.n.map((t,i)=>`<li class="${CK[i]===r.k?'ok':''}"><b>${CK[i]}</b><span>${CK[i]===r.k?'正解。':''}${esc(t)}</span></li>`).join('')}</ol><div class="kws"><p><strong>看到關鍵字 → 想到什麼</strong></p><dl>${r.kw.map(([a,b])=>`<div><dt>${esc(a)}</dt><dd>${esc(b)}</dd></div>`).join('')}</dl></div><p class="ext"><strong>延伸</strong>${esc(r.e)}</p>${r.l?`<p class="org"><a href="#l${r.l}">回中國史第 ${r.l} 課複習</a></p>`:''}</div>`};
const rowP=(n,y)=>{
  const r=pd.q[n],me=ps.a[n];
  if(!ps.done)return`<div class="aq" id="p-q${n}" style="--y:${y}%"><div class="ar" role="group" aria-label="第 ${n} 題"><span class="an">${n}</span>${[...CK].map((c,i)=>`<button type="button" data-n="${n}" data-i="${i}" aria-pressed="${me===i}">${c}</button>`).join('')}</div></div>`;
  const g=pok(n);return`<div class="aq ${g?'ok':'no'}" id="p-q${n}"><details${g?'':' open'}><summary><span class="an">${n}</span><em>${g?`答對，${r.k}`:me==null?`沒有作答，正解 ${r.k}`:`你選 ${CK[me]}，正解 ${r.k}`}</em><i></i></summary>${solP(r,n)}</details></div>`};
const barP=()=>{const k=pn();E('st').textContent=ps.done?`答對 ${nums().filter(pok).length}／${pd.n} 題`:`已寫 ${k}／${pd.n} 題`;E('pr').style.width=k/pd.n*100+'%';E('sub').hidden=!!ps.done;E('re').hidden=!k&&!ps.done;E('re').classList.toggle('sh',!!ps.done);clock()};
const stick=()=>$$('.dn .pim',PV).forEach(e=>e.style.setProperty('--st',Math.min(124,innerHeight-e.offsetHeight-16)+'px'));
const drawP=()=>{
  E('t').textContent=`${pd.lb}　${pd.f}`;
  E('i').textContent=`整份 ${pd.n} 題，考試時間 ${pd.min} 分鐘。看原版題本，在題目旁邊選答案，寫完再交卷。交卷後每一題都有詳解。`;
  E('pg').innerHTML=pd.pages.map((p,i)=>`<section class="pg${ps.done?' dn':''}" aria-label="題本第 ${i+1} 頁"><div class="pim"><div class="osw"><img src="${p.src||`p/${pd.id}-${i+1}.webp`}" width="${p.w}" height="${p.h}" loading="${i<2?'eager':'lazy'}" alt="${pd.y} 年會考${pd.f}題本第 ${i+1} 頁原版畫面${p.q.length?`，第 ${p.q[0][0]} 到 ${p.q.at(-1)[0]} 題`:''}"></div><button type="button" class="ozm" aria-pressed="false">放大題目</button></div><div class="pa">${p.q.map(([n,y])=>rowP(n,y)).join('')||'<p class="pno">這一頁是題組的選文，題目在下一頁。</p>'}</div></section>`).join('');
  const R=E('res');R.hidden=!ps.done;E('ask').hidden=true;
  if(ps.done){
    const g={},bad=nums().filter(n=>!pok(n));nums().forEach(n=>{const d=pd.q[n].d||pd.s;(g[d]??=[0,0])[1]++;if(pok(n))g[d][0]++});
    const by=Object.keys(g).map(d=>[d,bad.filter(n=>(pd.q[n].d||pd.s)===d)]).filter(x=>x[1].length);
    R.innerHTML=`<div class="qrg"><div><h3>成績</h3><p class="sc">${pd.n-bad.length}／${pd.n}</p><p>${ps.t?`用時 ${Math.max(1,Math.round(ps.t/60))} 分鐘。`:''}${pn()<pd.n?`有 ${pd.n-pn()} 題沒有作答，算答錯。`:''}</p><h3>各科答對情形</h3><ul class="qrl">${Object.entries(g).map(([d,[a,b]])=>`<li class="${a<b?'lo':''}"><span>${esc(d)}</span><span class="pb"><i style="width:${a/b*100}%"></i></span><span>${a}／${b}</span></li>`).join('')}</ul></div><div class="plist"><h3>${bad.length?'答錯的考點':'全部答對'}</h3>${bad.length?'<p>點一下看那一題的詳解。</p>'+by.map(([d,q])=>`<h4>${esc(d)}</h4><p class="chips">${q.map(n=>`<button type="button" data-g="${n}"><b>${n}</b>${esc(pd.q[n].t||'')}</button>`).join('')}</p>`).join(''):'<p>可以換一個年度再試。</p>'}</div></div>`;
  }
  const sj=pd.id.split('-')[1],all=$$('.pon').map(a=>a.dataset.p).filter(i=>i.endsWith(sj)),nx=all[all.indexOf(pd.id)+1],x=E('nx');x.hidden=!nx;if(nx){x.href='#p'+nx;x.textContent=$(`.pon[data-p="${nx}"]`).dataset.n+' →'}
  E('src').innerHTML=`題目來源：國立臺灣師範大學心理與教育測驗研究發展中心，<a href="${esc(pd.src)}" target="_blank" rel="noopener">官方題本</a>、<a href="${esc(pd.ans)}" target="_blank" rel="noopener">官方參考答案</a>。答案都已和官方答案核對。詳解由本站編寫，尚未經教師審閱，有疑問請以課本和老師為準。${esc(pd.note||'')}作答紀錄只存在這台裝置的瀏覽器，和單元練習的紀錄分開。`;
  barP();stick();
};
openP=async id=>{
  halt();E('pg').replaceChildren();E('res').hidden=E('ask').hidden=true;E('t').textContent='載入考卷中';E('i').textContent='';
  if(!PD[id])await new Promise(r=>{const s=document.createElement('script');s.src=`p/${id}.js`;s.onload=s.onerror=r;document.head.append(s)});
  if(location.hash!=='#p'+id)return;
  if(!PD[id]){E('t').textContent='考卷沒有載入成功';E('i').textContent='請檢查網路，再重新整理頁面。';return}
  pd=PD[id];ps={a:{},t:0,done:false,...get(pk(id))};drawP();
};
const goQ=n=>{const q=E('q'+n),d=$('details',q);if(d)d.open=true;q.scrollIntoView()};
const submit=()=>{halt();ps.done=true;psave();drawP();E('res').scrollIntoView();E('res').focus({preventScroll:true})};
E('pg').addEventListener('click',e=>{const b=e.target.closest('.ar button');if(!b)return;const n=b.dataset.n,i=+b.dataset.i;if(ps.a[n]===i)delete ps.a[n];else ps.a[n]=i;$$('button',b.parentNode).forEach((x,j)=>x.setAttribute('aria-pressed',ps.a[n]===j));psave();barP()});
E('tg').addEventListener('click',()=>{if(tk)halt();else tk=setInterval(()=>{ps.t=(ps.t||0)+1;if(ps.t%5===0)psave();clock()},1000);clock()});
E('sub').addEventListener('click',()=>{
  const m=nums().filter(n=>!(n in ps.a));if(!m.length)return submit();
  const A=E('ask');A.innerHTML=`<p>還有 ${m.length} 題沒寫${m.length<=12?`：第 ${m.join('、')} 題`:''}。沒寫的題目算答錯，現在交卷嗎？</p><button type="button" class="yes">交卷</button><button type="button" class="bk">回去寫第 ${m[0]} 題</button>`;A.hidden=false;A.scrollIntoView();A.focus({preventScroll:true});
  $('.yes',A).addEventListener('click',submit);$('.bk',A).addEventListener('click',()=>{A.hidden=true;goQ(m[0])});
});
E('re').addEventListener('click',()=>{
  const go2=()=>{halt();ps={a:{},t:0,done:false};psave();drawP();scrollTo(0,0)};if(!pn()||ps.done)return go2();
  const A=E('ask');A.innerHTML=`<p>已經寫了 ${pn()} 題，要清除答案重新開始嗎？</p><button type="button" class="yes">清除，重新開始</button><button type="button" class="bk">繼續寫</button>`;A.hidden=false;A.scrollIntoView();$('.yes',A).addEventListener('click',go2);$('.bk',A).addEventListener('click',()=>{A.hidden=true});
});
E('res').addEventListener('click',e=>{const b=e.target.closest('[data-g]');if(b)goQ(b.dataset.g)});
addEventListener('hashchange',()=>{if(!location.hash.startsWith('#p1'))halt()});addEventListener('resize',stick);
homeP();

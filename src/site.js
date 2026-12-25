{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const go=$('#go');
const show=()=>{
  let h=location.hash.slice(1)||'home',at=$('#s-'+CSS.escape(h));let v=document.getElementById('v-'+h);if(!v){if(!at)h='home';v=$('#v-home')}
  document.body.classList.toggle('inh',!['v-home','v-about'].includes(v.id));
  $$('.view').forEach(e=>e.classList.toggle('on',e===v));
  $$('.nl a').forEach(a=>a.classList.toggle('cur',a.hash==='#'+h));
  go.value=h;if(at)at.scrollIntoView();else scrollTo(0,0);
};
/*HOME*/addEventListener('hashchange',show);
go.addEventListener('change',()=>{location.hash=go.value});
$$('.tb').forEach(b=>{const s=$('#f'+b.dataset.src+' svg');if(s){const c=s.cloneNode(true);c.removeAttribute('id');c.removeAttribute('role');c.setAttribute('aria-hidden','true');c.setAttribute('preserveAspectRatio','xMidYMid slice');b.append(c)}});
$$('.tabs button').forEach(b=>b.addEventListener('click',()=>{
  const [l]=b.dataset.m.split('-');
  $$('.tabs button',b.parentNode).forEach(x=>x.setAttribute('aria-selected',x===b));
  $$('#v-l'+l+' .fig').forEach(f=>f.classList.toggle('on',f.id==='f'+b.dataset.m));
}));
$$('.tabs').forEach(t=>t.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(!d)return;const a=$$('button',t),n=a[(a.indexOf(document.activeElement)+d+a.length)%a.length];n.focus();n.click()}));
$$('.hide').forEach(b=>b.addEventListener('click',()=>{
  const f=b.closest('.full,.tline'),on=f.classList.toggle('masked');b.setAttribute('aria-pressed',on);b.textContent=on?(b.dataset.on||'顯示全部關鍵詞'):(b.dataset.off||'遮住關鍵詞，自我測驗');
  $$('.cards b,.ty',f).forEach(x=>{x.classList.remove('shown');if(on){x.tabIndex=0;x.setAttribute('role','button')}else{x.removeAttribute('tabindex');x.removeAttribute('role')}});
}));
const rev=e=>{const b=e.target.closest('.masked .cards b,.masked .ty');if(b)b.classList.toggle('shown');return b};
document.addEventListener('click',rev);
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&rev(e))e.preventDefault()});
const tip=$('#tip');
const mv=e=>{const g=e.target.closest?.('.br[data-t]');if(!g){tip.hidden=true;return}tip.textContent=g.dataset.t;tip.hidden=false;tip.style.left=Math.min(e.clientX+12,innerWidth-170)+'px';tip.style.top=e.clientY-44+'px'};
document.addEventListener('pointermove',mv);document.addEventListener('pointerdown',mv);
const quiz=V=>{
const qz=$$('.qz',V),KEY=V.dataset.key;
$$('.ozm',V).forEach(b=>b.addEventListener('click',()=>{const w=b.previousElementSibling.classList.toggle('big');b.setAttribute('aria-pressed',w);b.textContent=w?'縮回':'放大題目'}));
let S={m:'p',b:{p:{},e:{}},done:false,y:'',l:'',w:false};
try{const t=JSON.parse(localStorage.getItem(KEY));if(t?.b?.p&&t.b.e)S={...S,...t}}catch(e){}
const A=()=>S.b[S.m];
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
const inn=q=>(!S.y||q.dataset.y===S.y)&&(!S.l||q.dataset.l===S.l);
const right=q=>A()[q.id]===+q.dataset.k;
const draw=()=>{
  const v=qz.filter(inn),ans=v.filter(q=>q.id in A()),rev=q=>S.m==='p'?q.id in A():S.done;
  qz.forEach(q=>{
    const o=rev(q);q.classList.toggle('open',o);q.hidden=!inn(q)||(S.w&&(right(q)||!o));
    $$('.op',q).forEach((b,i)=>{const me=A()[q.id]===i,ok=i===+q.dataset.k;b.setAttribute('aria-pressed',me);b.disabled=o;b.classList.toggle('right',o&&ok);b.classList.toggle('wrong',o&&me&&!ok);$('em',b)?.remove();if(o&&(ok||me)){const e=document.createElement('em');e.textContent=ok?(me?'答對':'正解'):'你的答案';b.append(e)}});
  });
  const seen=v.filter(rev),good=seen.filter(right).length;
  $('.qstat',V).textContent=S.m==='p'||S.done?`已答 ${ans.length}／${v.length} 題，答對 ${good} 題`:`已答 ${ans.length}／${v.length} 題`;
  $('.qpro',V).style.width=(v.length?ans.length/v.length*100:0)+'%';
  $('.qsub',V).hidden=S.m!=='e'||S.done;$('.qwrong',V).hidden=!seen.some(q=>!right(q));$('.qwrong',V).setAttribute('aria-pressed',S.w);$('.qwrong',V).textContent=S.w?'顯示全部':'只看錯題';
  $$('.qyear button',V).forEach(b=>b.setAttribute('aria-pressed',b.dataset.y===S.y));$$('.qmode button',V).forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===S.m));$('.qles',V).value=S.l;
  const R=$('.qres',V),fin=v.length&&(S.m==='e'?S.done:ans.length===v.length);R.hidden=!fin;
  if(fin){
    const g={};v.forEach(q=>{const k=q.dataset.l;(g[k]??=[0,0])[1]++;if(right(q))g[k][0]++});
    const name=k=>$('#v-l'+k).dataset.title,weak=Object.keys(g).filter(k=>g[k][0]<g[k][1]);
    R.innerHTML=`<div class="qrg"><div><h3>成績</h3><p class="sc">${v.filter(right).length}／${v.length}</p><p>${ans.length<v.length?`有 ${v.length-ans.length} 題沒有作答，算答錯。`:''}${weak.length?'':'全部答對。'}</p></div><div><h3>各課答對情形</h3><ul class="qrl">${Object.keys(g).map(k=>`<li class="${g[k][0]<g[k][1]?'lo':''}"><span>${name(k)}</span><span class="pb"><i style="width:${g[k][0]/g[k][1]*100}%"></i></span><span>${g[k][0]}／${g[k][1]}</span></li>`).join('')}</ul></div><div><h3>建議回頭讀</h3>${weak.length?`<ul>${weak.sort((a,b)=>g[a][0]/g[a][1]-g[b][0]/g[b][1]).map(k=>`<li><a href="#l${k}">第 ${k} 課　${name(k)}</a></li>`).join('')}</ul>`:'<p>可以換另一個年度或課次再試。</p>'}</div></div>`;
  }
  save();
  if(V.id==='v-quiz'){
    $$('.pon').forEach(a=>{const q=qz.filter(x=>x.dataset.y===a.dataset.yr),k=q.filter(x=>x.id in S.b.p).length;$('small',a).textContent=k?`已答 ${k}／${q.length} 題`:`中國史 ${q.length} 題`});
    const c=$('.cont'),k=Object.keys(S.b.p).length;c.hidden=!k||k>=qz.length;c.textContent=`接著寫中國史原題（已答 ${k}／${qz.length}）`;
  }
};
$$('.op').forEach(b=>b.addEventListener('click',()=>{A()[b.closest('.qz').id]=+b.dataset.i;draw()}));
$('.qyear',V).addEventListener('click',e=>{const b=e.target.closest('button');if(b){S.y=b.dataset.y;S.w=false;draw()}});
$('.qles',V).addEventListener('change',e=>{S.l=e.target.value;S.w=false;draw()});
const wipe=()=>{qz.filter(inn).forEach(q=>delete A()[q.id]);if(S.m==='e')S.done=false;S.w=false};
$('.qmode',V).addEventListener('click',e=>{const b=e.target.closest('button');if(b&&b.dataset.m!==S.m){S.m=b.dataset.m;S.w=false;draw()}});
$('.qsub',V).addEventListener('click',()=>{S.done=true;draw();$('.qres',V).scrollIntoView({block:'start'});$('.qres',V).focus({preventScroll:true})});
$('.qwrong',V).addEventListener('click',()=>{S.w=!S.w;draw()});
$('.qre',V).addEventListener('click',()=>{wipe();draw()});
if(V.id==='v-quiz')$$('a[data-q]').forEach(a=>a.addEventListener('click',()=>{S.l='';S.y='';S.w=false;draw();setTimeout(()=>$('#q'+a.dataset.q)?.scrollIntoView(),120)}));
if(V.id==='v-quiz')$$('a[data-yr]').forEach(a=>a.addEventListener('click',()=>{S.y=a.dataset.yr;S.l='';S.w=false;draw()}));
if(V.id==='v-quiz')$$('a[data-les]').forEach(a=>a.addEventListener('click',()=>{S.l=a.dataset.les;S.y='';S.w=false;draw()}));
draw();
};
const mk=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
$$('.tline').forEach(T=>{
  const btn=$('.srt',T),box=$('.sgame',T),phs=$('.phs',T),hid=$('.hide',T);
  const pool=$$('li[data-t]',T).map(l=>({t:+l.dataset.t,y:$('.ty',l).textContent,n:$('strong',l).textContent,d:$('span',l)?.textContent||''}));
  const deal=()=>{
    const s=[];for(const e of pool.map(e=>[Math.random(),e]).sort((a,b)=>a[0]-b[0]).map(e=>e[1]))if(s.length<4&&s.every(x=>Math.abs(x.t-e.t)>=.07&&x.n!==e.n))s.push(e);
    let pick=[];box.replaceChildren();
    box.append(mk('p','','依發生的先後，由早到晚點選。再點一次可以取消。'));
    const ul=mk('ul','sg1'),bs=s.map(e=>{const li=mk('li'),b=mk('button');b.type='button';b.append(mk('i'),mk('span','',e.n));b.addEventListener('click',()=>{pick=pick.includes(e)?pick.filter(x=>x!==e):[...pick,e];up()});li.append(b);ul.append(li);return b});
    const bar=mk('div','sgb'),ok=mk('button','','對答案'),nx=mk('button','','換一組');ok.type=nx.type='button';nx.addEventListener('click',deal);bar.append(ok,nx);box.append(ul,bar);
    const up=()=>{s.forEach((e,i)=>{const k=pick.indexOf(e);bs[i].setAttribute('aria-pressed',k>=0);$('i',bs[i]).textContent=k<0?'':k+1});ok.disabled=pick.length<4};up();
    ok.addEventListener('click',()=>{
      const r=[...s].sort((a,b)=>a.t-b.t),hit=r.filter((e,i)=>pick[i]===e).length;ul.replaceChildren();
      r.forEach((e,i)=>{const good=pick[i]===e,li=mk('li','res '+(good?'y':'n'));li.append(mk('b','',e.y),mk('strong','',(i+1)+'. '+e.n));if(e.d)li.append(mk('span','',e.d));li.append(mk('em','',good?'排對':'你排在第 '+(pick.indexOf(e)+1)));ul.append(li)});
      ok.remove();box.firstChild.textContent=(hit===4?'全部排對。':'排對 '+hit+' 件，上面是正確順序。'.replace('上面','下面'))+'再挑相鄰的兩件，試著說「因為……所以……」。說不出因果，就說「只是先後」。';
    });
  };
  btn.addEventListener('click',()=>{const on=box.hidden;box.hidden=!on;phs.hidden=on;hid.hidden=on;btn.setAttribute('aria-pressed',on);btn.textContent=on?'回到時間線':'先後排一排';if(on)deal()});
});
$$('.quizv').forEach(quiz);
show();
}

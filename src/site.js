{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const go=$('#go');
const PV=$('#v-paper');let openP=()=>{};
const show=()=>{
  let h=location.hash.slice(1)||'home',at=null,v=null;if(h==='vary')h='quiz';
  const u=h.match(/^u(\d+)$/),p=h.match(/^p(\d+[a-z]?-[a-z]+)$/);
  if(u){at=document.getElementById(h);h='l'+u[1]}
  if(p&&[...go.options].some(o=>o.value===h)){v=PV;openP(p[1])}
  v=v||document.getElementById('v-'+h);
  if(!v||h==='paper'){at=$('#s-'+CSS.escape(h));if(!at)h='home';v=$('#v-home')}
  document.body.classList.toggle('inh',!['v-home','v-about','v-paper'].includes(v.id));
  $$('.view').forEach(e=>e.classList.toggle('on',e===v));
  $$('.nl a').forEach(a=>a.classList.toggle('cur',a.hash==='#'+(v===PV?'papers':h)));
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
/* 單元練習：每一課自己的題目，選完就開詳解 */
const get=k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},put=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
const U=get('hx-unit-1')||{...get('hx-orig-1')?.b?.p,...get('hx-vary-1')?.b?.p},UQ=$$('.uq'),wq=new Set();
const okq=q=>U[q.id]===+q.dataset.k,isin=q=>q.id in U;
const drawU=()=>{
  let all=0;const bad=[];
  UQ.forEach(V=>{
    const qz=$$('.qz',V),W=wq.has(V);
    qz.forEach(q=>{
      const o=isin(q);q.classList.toggle('open',o);q.hidden=W&&(okq(q)||!o);
      $$('.op',q).forEach((b,i)=>{const me=U[q.id]===i,ok=i===+q.dataset.k;b.setAttribute('aria-pressed',me);b.disabled=o;b.classList.toggle('right',o&&ok);b.classList.toggle('wrong',o&&me&&!ok);$('em',b)?.remove();if(o&&(ok||me)){const e=document.createElement('em');e.textContent=ok?(me?'答對':'正解'):'你的答案';b.append(e)}});
      if(o&&!okq(q))bad.push(q);
    });
    const n=qz.filter(isin).length,g=qz.filter(okq).length,T=qz.length;all+=n;
    $('.qstat',V).textContent=n===T?`全部寫完，答對 ${g}／${T} 題`:`已答 ${n}／${T} 題，答對 ${g} 題`;$('.qpro',V).style.width=n/T*100+'%';
    const w=$('.qwrong',V);w.hidden=n===g;if(n===g&&W){wq.delete(V);qz.forEach(q=>q.hidden=false)}w.setAttribute('aria-pressed',W);w.textContent=W?'顯示全部':'只看錯題';
    const li=$(`.ulist [data-u="${V.id.slice(1)}"]`);$('.qpg i',li).style.width=n/T*100+'%';$('.ul3',li).textContent=!n?'開始練習':n<T?`已答 ${n}／${T}，答對 ${g}`:`寫完，答對 ${g}／${T}`;
  });
  $('#uall').textContent=all;$('.uwr').hidden=!bad.length;
  $('.uwr .chips').replaceChildren(...bad.map(q=>{const a=document.createElement('a');a.href='#l'+q.dataset.l;a.dataset.q=q.id;a.textContent=`第 ${q.dataset.l} 課　${q.id[0]==='q'?'會考 ':'變化 '}${q.dataset.n}`;return a}));
  put('hx-unit-1',U);
};
$$('.op').forEach(b=>b.addEventListener('click',()=>{U[b.closest('.qz').id]=+b.dataset.i;drawU()}));
UQ.forEach(V=>{
  $('.qwrong',V).addEventListener('click',()=>{wq.has(V)?wq.delete(V):wq.add(V);drawU()});
  $('.qre',V).addEventListener('click',()=>{$$('.qz',V).forEach(q=>delete U[q.id]);wq.delete(V);drawU()});
});
document.addEventListener('click',e=>{const a=e.target.closest('a[data-q]');if(!a)return;const id=a.dataset.q,q=document.getElementById(/^[qr]/.test(id)?id:'q'+id);if(q){wq.delete(q.closest('.uq'));drawU();setTimeout(()=>q.scrollIntoView(),150)}});
document.addEventListener('click',e=>{const b=e.target.closest('.ozm');if(!b)return;const w=b.previousElementSibling.classList.toggle('big');b.setAttribute('aria-pressed',w);b.textContent=w?'縮回':'放大題目'});
drawU();
/*PAPER*/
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
show();
}

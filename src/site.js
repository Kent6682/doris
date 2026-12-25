{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const go=$('#go');
const show=()=>{
  let h=location.hash.slice(1)||'home';let v=document.getElementById('v-'+h);if(!v){h='home';v=$('#v-home')}
  $$('.view').forEach(e=>e.classList.toggle('on',e===v));
  $$('.nl a').forEach(a=>a.classList.toggle('cur',a.hash==='#'+h));
  go.value=h;scrollTo(0,0);
};
addEventListener('hashchange',show);
go.addEventListener('change',()=>{location.hash=go.value});
$$('.tb').forEach(b=>{const s=$('#f'+b.dataset.src+' svg');if(s){const c=s.cloneNode(true);c.removeAttribute('id');c.removeAttribute('role');c.setAttribute('aria-hidden','true');c.setAttribute('preserveAspectRatio','xMidYMid slice');b.append(c)}});
$$('.tabs button').forEach(b=>b.addEventListener('click',()=>{
  const [l]=b.dataset.m.split('-');
  $$('.tabs button',b.parentNode).forEach(x=>x.setAttribute('aria-selected',x===b));
  $$('#v-l'+l+' .fig').forEach(f=>f.classList.toggle('on',f.id==='f'+b.dataset.m));
}));
$$('.tabs').forEach(t=>t.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(!d)return;const a=$$('button',t),n=a[(a.indexOf(document.activeElement)+d+a.length)%a.length];n.focus();n.click()}));
$$('.hide').forEach(b=>b.addEventListener('click',()=>{
  const f=b.closest('.full'),on=f.classList.toggle('masked');b.setAttribute('aria-pressed',on);b.textContent=on?'顯示全部關鍵詞':'遮住關鍵詞，自我測驗';
  $$('.cards b',f).forEach(x=>{x.classList.remove('shown');if(on){x.tabIndex=0;x.setAttribute('role','button')}else{x.removeAttribute('tabindex');x.removeAttribute('role')}});
}));
const rev=e=>{const b=e.target.closest('.masked .cards b');if(b)b.classList.toggle('shown');return b};
document.addEventListener('click',rev);
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&rev(e))e.preventDefault()});
const tip=$('#tip');
const mv=e=>{const g=e.target.closest?.('.br[data-t]');if(!g){tip.hidden=true;return}tip.textContent=g.dataset.t;tip.hidden=false;tip.style.left=Math.min(e.clientX+12,innerWidth-170)+'px';tip.style.top=e.clientY-44+'px'};
document.addEventListener('pointermove',mv);document.addEventListener('pointerdown',mv);
show();
}

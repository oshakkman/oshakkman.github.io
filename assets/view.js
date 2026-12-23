/* View controls: visitors choose motion, text size, section guide and background. Saved on this device. */
(()=>{const K='oos_view',H=document.documentElement,ar=H.lang==='ar';
const T=ar?{btn:'العرض',h:'خلّوا الموقع على راحتكم',m:'الحركة',mf:'كاملة',mc:'هادية',mo:'بدون',t:'حجم الخط',g:'دليل الأقسام',b:'الخلفية',on:'تشغيل',off:'إيقاف',reset:'رجّعوا الأصل',close:'تم',tip:'بتقدروا تختاروا الحركة وحجم الخط والدليل.',tipa:'عدّلوا العرض',tipn:'مش هلأ'}
:{btn:'View',h:'Set up your view',m:'Motion',mf:'Full',mc:'Calm',mo:'Off',t:'Text size',g:'Section guide',b:'Background',on:'On',off:'Off',reset:'Reset',close:'Done',tip:'Choose motion, text size and section guide.',tipa:'Adjust view',tipn:'Not now'};
const D={m:matchMedia('(prefers-reduced-motion: reduce)').matches?'calm':'full',t:'m',g:'on',b:'on'};
let S;try{S={...D,...JSON.parse(localStorage.getItem(K)||'{}')}}catch(e){S={...D}}
const apply=()=>{H.classList.remove('vw-m-calm','vw-m-off','vw-t-s','vw-t-l','vw-g-off','vw-b-off');
 if(S.m!=='full')H.classList.add('vw-m-'+S.m);if(S.t!=='m')H.classList.add('vw-t-'+S.t);if(S.g==='off')H.classList.add('vw-g-off');if(S.b==='off')H.classList.add('vw-b-off');
 document.querySelectorAll('.vw [data-k]').forEach(b=>b.setAttribute('aria-pressed',S[b.dataset.k]===b.dataset.v))};
const save=()=>{try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}};
apply();
addEventListener('DOMContentLoaded',()=>{
 const seg=(k,opts)=>`<div class="vw-row"><span>${T[k]}</span><div class="vw-seg" role="group" aria-label="${T[k]}">${opts.map(([v,l])=>`<button type="button" data-k="${k}" data-v="${v}">${l}</button>`).join('')}</div></div>`;
 const w=document.createElement('div');w.className='vw';
 w.innerHTML=`<button type="button" class="vw-btn" aria-expanded="false" aria-controls="vwp"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 6h9M15 6h2M3 14h3M9 14h8" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="13.5" cy="6" r="1.9" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="7.5" cy="14" r="1.9" fill="none" stroke="currentColor" stroke-width="1.6"/></svg><span>${T.btn}</span></button>
 <div class="vw-p" id="vwp" role="dialog" aria-label="${T.h}" hidden><p class="vw-h">${T.h}</p>
 ${seg('m',[['full',T.mf],['calm',T.mc],['off',T.mo]])}${seg('t',[['s','<bdi dir="ltr">A−</bdi>'],['m','A'],['l','<bdi dir="ltr">A+</bdi>']])}${seg('g',[['on',T.on],['off',T.off]])}${seg('b',[['on',T.on],['off',T.off]])}
 <div class="vw-ft"><button type="button" class="vw-rs">${T.reset}</button><button type="button" class="vw-ok">${T.close}</button></div></div>
 <div class="vw-tip" hidden><p>${T.tip}</p><div><button type="button" class="vw-ta">${T.tipa}</button><button type="button" class="vw-tn">${T.tipn}</button></div></div>`;
 document.body.appendChild(w);
 const btn=w.querySelector('.vw-btn'),pan=w.querySelector('.vw-p'),tip=w.querySelector('.vw-tip');
 const open=o=>{pan.hidden=!o;btn.setAttribute('aria-expanded',o);tip.hidden=true;if(o)pan.querySelector('button').focus()};
 btn.onclick=()=>open(pan.hidden);
 w.addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(b){S[b.dataset.k]=b.dataset.v;apply();save();dispatchEvent(new Event('resize'))}});
 w.querySelector('.vw-rs').onclick=()=>{S={...D};apply();save()};
 w.querySelector('.vw-ok').onclick=()=>{open(false);btn.focus()};
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!pan.hidden){open(false);btn.focus()}});
 document.addEventListener('click',e=>{if(!w.contains(e.target)&&!pan.hidden)open(false)});
 const seen=(()=>{try{return localStorage.getItem(K+'_tip')}catch(e){return 1}})();
 if(!seen)setTimeout(()=>{tip.hidden=false},1600);
 const done=()=>{tip.hidden=true;try{localStorage.setItem(K+'_tip','1')}catch(e){}};
 w.querySelector('.vw-ta').onclick=()=>{done();open(true)};w.querySelector('.vw-tn').onclick=done;
 const ft=document.querySelector('footer.ft');if(ft&&'IntersectionObserver' in window)new IntersectionObserver(es=>es.forEach(x=>{document.documentElement.classList.toggle('ft-on',x.isIntersecting);if(x.isIntersecting&&!tip.hidden)done()}),{rootMargin:'0px 0px -40px 0px'}).observe(ft);
 apply()})})();

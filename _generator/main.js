(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* intro: home only, once per session, skip on click/any key, auto-ends at 2.3s (ported from v1 "boot") */
const boot=$('.mcboot');
if(boot){let seen=false;try{seen=sessionStorage.getItem('mcc2-boot')}catch(e){}
 if(RM||seen){boot.remove()}else{try{sessionStorage.setItem('mcc2-boot','1')}catch(e){}
  boot.hidden=false;document.documentElement.classList.add('mcboot-on');
  let done=false;const end=()=>{if(done)return;done=true;boot.classList.add('out');document.documentElement.classList.remove('mcboot-on');setTimeout(()=>boot.remove(),420);removeEventListener('keydown',end)};
  boot.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2300)}}
const hd=$('.hd'),prog=$('.prog'),mbar=$('.mbar');
function onS(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;hd&&hd.classList.toggle('scd',y>20);prog&&prog.style.setProperty('--sp',h>0?y/h:0);
 mbar&&mbar.classList.toggle('show',y>420);
 $$('.bgword').forEach(b=>{const r=b.parentElement.getBoundingClientRect();b.style.setProperty('--p',((innerHeight-r.top)/(innerHeight+r.height)).toFixed(3))});
 $$('.proc').forEach(p=>{const r=p.getBoundingClientRect();const f=Math.min(1,Math.max(0,(innerHeight*.65-r.top)/r.height));p.style.setProperty('--fill',f.toFixed(3));
  $$('.step',p).forEach(s=>{const sr=s.getBoundingClientRect();if(sr.top<innerHeight*.65)s.classList.add('lit')})});}
addEventListener('scroll',onS,{passive:true});addEventListener('resize',onS);onS();
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
// counters
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;cio.unobserve(el);const to=+el.dataset.to,suf=el.dataset.suf||'';
 if(RM){el.textContent=to+suf;return}const t0=performance.now(),D=1400;(function f(t){const k=Math.min(1,(t-t0)/D),v=Math.round(to*(1-Math.pow(1-k,3)));el.textContent=v+suf;if(k<1)requestAnimationFrame(f)})(t0)}),{threshold:.4});
$$('[data-to]').forEach(el=>cio.observe(el));
// dropdowns
$$('.dd').forEach(dd=>{const b=$('.dd-btn',dd);let t;const set=o=>{dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
 dd.addEventListener('mouseenter',()=>{clearTimeout(t);set(true)});dd.addEventListener('mouseleave',()=>{t=setTimeout(()=>set(false),180)});
 b.addEventListener('click',e=>{e.stopPropagation();set(!dd.classList.contains('open'))});
 dd.addEventListener('focusout',e=>{if(!dd.contains(e.relatedTarget))set(false)});
 dd.addEventListener('keydown',e=>{if(e.key==='Escape'){set(false);b.focus()}})});
document.addEventListener('click',e=>$$('.dd.open').forEach(d=>{if(!d.contains(e.target)){d.classList.remove('open');$('.dd-btn',d).setAttribute('aria-expanded',false)}}));
// mobile nav
const bg=$('.burger'),mn=$('.mnav');bg&&bg.addEventListener('click',()=>{const o=!mn.classList.contains('open');mn.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':'';
 bg.querySelectorAll('span').forEach((s,i)=>s.style.transform=o?(i==0?'translateY(6px) rotate(45deg)':i==2?'translateY(-6px) rotate(-45deg)':'scaleX(0)'):'')});
$$('.mnav .acc').forEach(a=>a.addEventListener('click',()=>{const o=a.getAttribute('aria-expanded')!=='true';a.setAttribute('aria-expanded',o);$('#'+a.getAttribute('aria-controls')).hidden=!o}));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&mn&&mn.classList.contains('open'))bg.click()});
// preview tab
const pv=$('.pv');if(pv){try{if(sessionStorage.pvx)pv.remove()}catch(e){}$('button',pv)&&$('button',pv).addEventListener('click',()=>{pv.remove();try{sessionStorage.pvx=1}catch(e){}})}
// 811 decoder tabs
$$('[data-loc]').forEach(w=>{const tabs=$$('[role=tab]',w),pan=$('.lpanel',w);let auto=!RM,i=0,tm;
 const sel=(n,f)=>{i=(n+tabs.length)%tabs.length;tabs.forEach((t,k)=>{t.setAttribute('aria-selected',k===i);t.tabIndex=k===i?0:-1});const t=tabs[i];
  pan.style.setProperty('--c',t.dataset.c);$('.lw',pan).textContent=t.dataset.n;$('h3',pan).textContent=t.dataset.t;$('p',pan).textContent=t.dataset.p;if(f)t.focus()};
 tabs.forEach((t,k)=>{t.addEventListener('click',()=>{auto=false;sel(k)});t.addEventListener('keydown',e=>{const m={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(m){e.preventDefault();auto=false;sel(i+m,1)}else if(e.key==='Home'){auto=false;sel(0,1)}else if(e.key==='End'){auto=false;sel(tabs.length-1,1)}})});
 const vio=new IntersectionObserver(es=>{es.forEach(e=>{clearInterval(tm);if(e.isIntersecting&&auto)tm=setInterval(()=>auto?sel(i+1):clearInterval(tm),3200)})});vio.observe(w);sel(0)});
// lightbox
const lb=$('.tlb');if(lb){const im=$('img',lb);let list=[],k=0,last;
 const show=n=>{k=(n+list.length)%list.length;const b=list[k];im.src=b.dataset.full;im.alt=$('img',b).alt};
 const close=()=>{lb.hidden=true;im.removeAttribute('src');document.body.style.overflow='';last&&last.focus()};
 $$('.gal button').forEach(b=>b.addEventListener('click',()=>{list=$$('button',b.closest('.gal'));last=b;lb.hidden=false;document.body.style.overflow='hidden';show(list.indexOf(b));$('.x',lb).focus()}));
 $('.x',lb).onclick=close;$('.pr',lb).onclick=()=>show(k-1);$('.nx',lb).onclick=()=>show(k+1);
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 document.addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(k-1);if(e.key==='ArrowRight')show(k+1);
  if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx==null)return;const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40)show(k+(d<0?1:-1));sx=null})}
// quote forms -> FormSubmit AJAX (client-requested; sends to the business inbox)
$$('form[data-quote]').forEach(f=>{const st=$('.fstat',f),btn=$('button[type=submit]',f),lbl=btn.innerHTML;
 const q=new URLSearchParams(location.search);if(q.get('service')&&f.service){[...f.service.options].forEach(o=>{if(o.value===q.get('service'))f.service.value=o.value})}
 if(q.get('area')&&f.loc)f.loc.value=q.get('area');
 const say=(ok,h)=>{st.hidden=false;st.className='fstat '+(ok?'ok':'err');st.innerHTML=h};
 f.addEventListener('submit',e=>{e.preventDefault();if(!f.reportValidity())return;
  const v=n=>(f.elements[n]&&f.elements[n].value||'').trim();if(v('_honey'))return;
  const type=(f.querySelector('input[name=type]:checked')||{}).value||'';
  /* FormSubmit.co always appends its own "Submitted at … (UTC)" footer; no documented param changes that timezone or hides it. */
  const when=new Date().toLocaleString('en-US',{timeZone:'America/New_York',weekday:'short',month:'short',day:'numeric',year:'numeric',hour:'numeric',minute:'2-digit',timeZoneName:'short'});
  const hid=f.elements['Submitted (Florida time)'];if(hid)hid.value=when;
  const d={_subject:'Free estimate request - '+(v('service')||'General')+(v('loc')?' ('+v('loc')+')':''),_template:'table',_captcha:'false',
   'Submitted (Florida time)':when,
   'Project type':type||'-','Name':[v('fn'),v('ln')].filter(Boolean).join(' ')||'-','Phone':v('ph')||'-','Email':v('em')||'-',
   'Service needed':v('service')||'-','Project location':v('loc')||'-','Project details':v('msg')||'-','Sent from':location.href};
  if(v('em'))d._replyto=v('em');
  btn.disabled=true;btn.textContent='Sending…';st.hidden=true;
  fetch(f.action.replace('formsubmit.co/','formsubmit.co/ajax/'),{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)})
   .then(r=>r.json().then(j=>({r,j}))).then(({r,j})=>{if(!r.ok||String(j.success)==='false')throw new Error(j.message||'failed');
    f.reset();say(true,'<b>Thanks! Your request was sent.</b> McCutcheon Services will get back to you during business hours (Mon–Fri 6:30 AM–6 PM). For anything urgent, call <a href="tel:+13528433665">352-843-3665</a>.')})
   .catch(()=>say(false,'<b>Sorry, that didn&rsquo;t go through.</b> Please call <a href="tel:+13528433665">352-843-3665</a> or email <a href="mailto:Mccutcheonservicesllc@gmail.com">Mccutcheonservicesllc@gmail.com</a>.'))
   .finally(()=>{btn.disabled=false;btn.innerHTML=lbl})})});
// live open/closed badge: Mon-Fri 6:30 AM-6:00 PM, America/New_York
const ob=$$('[data-open]');if(ob.length){const upd=()=>{let p={};try{new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(new Date()).forEach(x=>p[x.type]=x.value)}catch(e){return}
 const m=(+p.hour%24)*60+(+p.minute),wd=!['Sat','Sun'].includes(p.weekday),open=wd&&m>=390&&m<1080;
 ob.forEach(b=>{b.hidden=false;b.classList.toggle('on',open);b.textContent=open?'Open now':'Closed now'})};upd();setInterval(upd,60000)}
// year
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
})();

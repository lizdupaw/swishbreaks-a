if(/[?&]coc=v1/.test(location.search))document.documentElement.classList.add('cocv1');
if(/[?&]coc=old/.test(location.search))document.documentElement.classList.add('cocold');
/* 12/18 Liz: Our Story orbit sizes to window height too; ?osz=old = previous sizing */
if(!/[?&]osz=old/.test(location.search))document.documentElement.classList.add('osz');
/* 12/17 Liz: Community + Learn follow About. Header photo gets the About notch + arrow (to the first section). ?cl=v1 = first pass, ?cl=old = before */
(()=>{const B=document.body,pg=B.classList.contains('ip-community')?'#wall':(B.classList.contains('ip-learn')&&!B.classList.contains('ip-join')?'#breaks-101':null);if(!pg||B.classList.contains('clold')||B.classList.contains('clv1'))return;B.classList.add('cl2');const par=document.querySelector('.hero .par');if(!par)return;B.classList.add('ahnotch');const n=document.createElement('div');n.className='ahn';n.innerHTML='<a href="'+pg+'" aria-label="'+(pg==='#wall'?'The Big Hits Wall':'Breaks 101')+'"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true"><path d="M6 18 16.2 7.8M8 6h10v10"/></svg></a>';par.appendChild(n)})();
/* 12/17 Liz: How to join cards: notch + arrow on the photo (About header notch); the repeated "How to join a Swish break on X" line drops (kept as the link's label) */
(()=>{if(!document.body.classList.contains('cl2'))return;document.querySelectorAll('section#join .jtiles .c').forEach(c=>{const l=c.querySelector('.jlink'),im=c.querySelector('.im');if(l)c.setAttribute('aria-label',l.textContent.replace('→','').trim());if(im&&!im.querySelector('.jn')){const n=document.createElement('span');n.className='jn';n.setAttribute('aria-hidden','true');n.innerHTML='<i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="square" aria-hidden="true"><path d="M6 18 16.2 7.8M8 6h10v10"/></svg></i>';im.appendChild(n)}})})();
/* 12/17 Liz: Big Hits Wall matches the homepage Biggest Hits pop-up: one rail of full cards, arrows + bar + counter. ?wall=grid = the two-row grid */
(()=>{const B=document.body;if(!B.classList.contains('cl2')||!B.classList.contains('ip-community'))return;if(/[?&]wall=grid/.test(location.search)){B.classList.add('wallgrid');return}B.classList.add('wallrail');
const rail=document.querySelector('#wall .wall');if(!rail)return;const sc=document.createElement('div');sc.className='wsc';sc.innerHTML='<button class="arw" type="button" aria-label="Previous hits"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M11 3L5 9l6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="trk"><b></b></div><span class="ct"></span><button class="arw" type="button" aria-label="Next hits"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M7 3l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button>';rail.after(sc);
const [pv,nx]=sc.querySelectorAll('.arw'),bar=sc.querySelector('.trk b'),ct=sc.querySelector('.ct'),cards=[...rail.children],pad=n=>String(n).padStart(2,'0');
const upd=()=>{const w=rail.clientWidth,sl=rail.scrollLeft,max=rail.scrollWidth-w;const cw=cards[0].getBoundingClientRect().width+parseFloat(getComputedStyle(rail).columnGap||0);const first=Math.round(sl/cw)+1,vis=Math.max(1,Math.floor((w+parseFloat(getComputedStyle(rail).columnGap||0)+2)/cw)),last=Math.min(cards.length,first+vis-1);ct.textContent=pad(first)+'–'+pad(last)+' / '+pad(cards.length);bar.style.width=(max>0?(w/rail.scrollWidth)*100:100)+'%';bar.style.transform='translateX('+(max>0?(sl/max)*(100/(w/rail.scrollWidth)-100):0)+'%)';pv.disabled=sl<=2;nx.disabled=sl>=max-2};
const step=d=>{const cw=cards[0].getBoundingClientRect().width+parseFloat(getComputedStyle(rail).columnGap||0);rail.scrollBy({left:d*cw*Math.max(1,Math.floor(rail.clientWidth/cw)-1),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};
pv.onclick=()=>step(-1);nx.onclick=()=>step(1);rail.addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});new ResizeObserver(upd).observe(rail);
rail.tabIndex=0;rail.setAttribute('aria-label','Big hits');rail.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();step(1)}if(e.key==='ArrowLeft'){e.preventDefault();step(-1)}});
/* mouse drag, like the homepage channel row */let dn=null;rail.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;dn={x:e.clientX,s:rail.scrollLeft,m:0}});addEventListener('pointermove',e=>{if(!dn)return;const dx=e.clientX-dn.x;if(Math.abs(dx)>4){dn.m=1;rail.classList.add('drag')}rail.scrollLeft=dn.s-dx});addEventListener('pointerup',()=>{if(dn&&dn.m)setTimeout(()=>rail.classList.remove('drag'),0);dn=null});
cards.forEach(c=>c.classList.add('in'));upd()})();

/* 12/18 Liz: Watch channels left rail + snap + video-left rows (see cl.css) */(function(){const go=()=>{const zz=document.querySelector('.zz');if(!zz||zz.querySelector('.zrail'))return;const R=document.documentElement,q=location.search;
if(/[?&]zz=alt/.test(q))R.classList.add('zzalt');
if(!/[?&]snap=off/.test(q)){R.classList.add('zsnap');if(/[?&]snap=soft/.test(q))R.classList.add('zsoft');const sec=document.getElementById('channels'),hd=sec&&sec.querySelector(':scope>.hd');if(hd){const pad=hd.getBoundingClientRect().top-sec.getBoundingClientRect().top;R.style.setProperty('--zhd',(76+Math.max(0,pad))+'px')}}
if(/[?&]rail=off/.test(q))return;
const rows=[...zz.querySelectorAll(':scope>.zr')];if(!rows.length)return;
const nav=document.createElement('nav');nav.className='zrail';nav.setAttribute('aria-label','Channels');
nav.innerHTML='<ol>'+rows.map((r,i)=>{r.id=r.id||'ch-'+(i+1);const h=r.querySelector('h2');const nm=h?[...h.childNodes].map(n=>n.textContent.trim()).filter(Boolean).join(' '):'';const ey=r.querySelector('.zey'),zn=ey&&ey.querySelector('.zn');const num=zn?zn.textContent.trim():String(i+1).padStart(2,'0');const pf=ey?ey.textContent.replace(num,'').trim():'';const cc=getComputedStyle(r).getPropertyValue('--cc').trim();return '<li style="--cc:'+cc+'"'+(r.hidden?' hidden':'')+'><a href="#'+r.id+'"><b>'+num+'</b><span>'+nm+'<small>'+pf+'</small></span></a></li>'}).join('')+'</ol>';
zz.prepend(nav);zz.classList.add('hasrail');
const links=[...nav.querySelectorAll('a')];const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
links.forEach((a,i)=>a.addEventListener('click',e=>{e.preventDefault();rows[i].scrollIntoView({behavior:RM?'auto':'smooth',block:'start'})}));
const set=i=>links.forEach((a,j)=>j===i?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting)set(rows.indexOf(x.target))}),{rootMargin:'-45% 0px -45% 0px'});rows.forEach(r=>io.observe(r));
new MutationObserver(()=>rows.forEach((r,i)=>{const li=links[i].parentNode;if(li.hidden!==r.hidden)li.hidden=r.hidden})).observe(zz,{subtree:true,attributes:true,attributeFilter:['hidden']})};
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go()})();

/* 12/18 Break formats preview options (see cl.css) */(function(){/* 12/18 Liz chose the editorial list: default. ?b101=cards = trading cards, ?b101=old = the previous boxes */const m=location.search.match(/[?&]b101=(list|cards|old)/);const v=m?m[1]:'list';if(v==='old')return;if(!document.getElementById('breaks-101'))return;document.documentElement.classList.add('b1'+v);const go=()=>{const st=document.querySelector('.b1steps');if(!st)return;new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){st.classList.add('in');o.disconnect()}},{threshold:.4}).observe(st);document.querySelectorAll('.b1c').forEach(c=>c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--sx',(120-140*(e.clientX-r.left)/r.width)+'%')}))};document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go()})();

/* 12/18 After the Hit strip preview options (see cl.css) */(function(){const m=location.search.match(/[?&]ath=([abc])/);if(m)document.documentElement.classList.add('ath'+m[1])})();

/* 12/18 After the Hit animated options d (route) + e (odometer), see cl.css */(function(){/* 12/18 Liz chose E (odometer): default. ?ath=d route, ?ath=a|b|c stills, ?ath=old = the first three-column strip */const q=location.search.match(/[?&]ath=(\w+)/);const v=q?q[1]:'e';if(v!=='d'&&v!=='e')return;if(!document.querySelector('.b1steps'))return;const m=[0,v];const R=document.documentElement;R.classList.add(m[1]==='d'?'athb':'athc','ath'+m[1]);
const go=()=>{const st=document.querySelector('.b1steps');if(!st)return;const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const lis=[...st.children];
if(m[1]==='e'){const em=st.querySelector('.b1d');if(em){const t=em.textContent;const roll=(d,dl)=>{const n=+d;let h='';for(let i=0;i<=n;i++)h+='<span>'+i+'</span>';return '<span class="odo" aria-hidden="true"><span class="odc" style="--n:'+n+';--dl:'+dl+'s">'+h+'</span></span>'};let k=0;em.innerHTML='<span class="b1vh">'+t+'</span>'+[...t].map(c=>/\d/.test(c)?roll(c,(k++)*0.2):'<span aria-hidden="true">'+c+'</span>').join('')}}
if(m[1]==='d'){const trk=document.createElement('i');trk.className='b1trk';trk.innerHTML='<i class="b1fill"></i><i class="b1car"></i>';st.appendChild(trk);
let last=0,raf=0;const upd=()=>{raf=0;const r=st.getBoundingClientRect(),vh=innerHeight;let p=RM?1:Math.min(1,Math.max(0,(vh*.85-r.top)/(vh*.45)));
const cs=lis.map(li=>{const v=li.querySelector('.b1big,.b1ic');const b=v.getBoundingClientRect();return b.left+b.width/2-r.left});
const lo=cs[0],hi=cs[cs.length-1];const x=lo+(hi-lo)*p;st.style.setProperty('--x',x+'px');const v=(x-last);last=x;trk.style.setProperty('--v',Math.max(-14,Math.min(14,v*.6)));
lis.forEach((li,i)=>li.classList.toggle('lit',x>=cs[i]-2&&p>0))};
const req=()=>{raf||(raf=requestAnimationFrame(upd))};addEventListener('scroll',req,{passive:true});addEventListener('resize',req);upd();setInterval(()=>{trk.style.setProperty('--v',0)},200)}};
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go()})();

/* 12/18 Breaks 101 to After the Hit arrow: draw on scroll. ?arrow=off removes it */(function(){if(/[?&]arrow=off/.test(location.search)){document.documentElement.classList.add('noarw');return}const go=()=>{const a=document.querySelector('.b1arw');if(!a)return;new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){a.classList.add('in');o.disconnect()}},{threshold:1,rootMargin:'0px 0px -12% 0px'}).observe(a)};document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go()})();

/* 12/18 How to Join logo tiles: ?join=old = previous cover tiles */(function(){if(/[?&]join=old/.test(location.search))document.documentElement.classList.add('joinold')})();

/* 12/18 arrow v2: one SVG path built from the arrow box's real size (redrawn on resize) */(function(){if(!/[?&]atl=old/.test(location.search))document.documentElement.classList.add('atl');const go=()=>{const a=document.querySelector('.b1arw');if(!a)return;a.classList.add('svg');const NS='http://www.w3.org/2000/svg';const draw=()=>{if(document.documentElement.classList.contains('atl')){const af=a.closest('.b1after'),p=af&&af.querySelector('.b1steps li:first-child p');if(p){const g=parseFloat(getComputedStyle(af).marginTop)||0,lh=parseFloat(getComputedStyle(p).lineHeight)||p.offsetHeight;a.style.top=(-g+1)+'px';a.style.height=Math.round(p.getBoundingClientRect().top-af.getBoundingClientRect().top+g-1+lh/2)+'px'}}const w=Math.round(a.offsetWidth),h=Math.round(a.offsetHeight);if(!w||!h)return;const r=Math.min(14,h/3),x=1,hx=w-1;const d=`M${x} 0 V${h-r} Q${x} ${h} ${x+r} ${h} H${hx}`;const t=`M${hx-7} ${h-7} L${hx} ${h} L${hx-7} ${h+7}`;a.querySelector('svg')?.remove();const s=document.createElementNS(NS,'svg');s.setAttribute('width',w+2);s.setAttribute('height',h);s.setAttribute('aria-hidden','true');s.innerHTML=`<defs><linearGradient id="b1ag" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="${Math.round(h*.45)}"><stop offset="0" stop-color="#02f0f8" stop-opacity="0"/><stop offset="1" stop-color="#02f0f8"/></linearGradient></defs><path class="ln" pathLength="1" d="${d}"/><path class="run" pathLength="1" d="${d}"/><path class="tip" pathLength="1" d="${t}"/>`;a.appendChild(s)};draw();document.fonts&&document.fonts.ready.then(draw);addEventListener('load',draw);let tm;addEventListener('resize',()=>{clearTimeout(tm);tm=setTimeout(draw,120)})};document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go()})();

/* 12/18 refresh keeps you on this page: remember it (and the scroll spot) so the homepage can reopen it; clicking through to the homepage clears it */(function(){var S;try{S=sessionStorage;S.setItem('swt','1')}catch(e){try{S=localStorage}catch(x){S=null}}if(!S)return;const pg=(location.pathname.split('/').pop()||'index.html');try{S.setItem('swlast',pg+location.hash);const y=+S.getItem('swy:'+pg);if(S.getItem('swfrom')==='reload'&&y&&!location.hash){const r=()=>scrollTo(0,y);document.readyState==='complete'?setTimeout(r,60):addEventListener('load',()=>setTimeout(r,60))}S.removeItem('swfrom')}catch(e){}let t;addEventListener('scroll',()=>{clearTimeout(t);t=setTimeout(()=>{try{S.setItem('swy:'+pg,String(Math.round(scrollY)))}catch(e){}},200)},{passive:true});document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');if(!/^#/.test(h)&&/^(\.\/)?(index\.html)?([#?].*)?$/.test(h)){try{S.setItem('swgohome','1')}catch(x){}}},true)})();

/* 12/18 Community header: vertical event clips, swipe/drag, snap, arrows; only clips on screen play. ?hero=old keeps the photo */
(function(){const go=()=>{const R=document.querySelector('body.ip-community .evr');if(!R||/[?&]hero=old/.test(location.search))return;const H=R.closest('.hero'),P=H.querySelector('.par'),T=R.querySelector('.evt'),K=[...T.children],N=R.querySelector('.evn b'),bp=R.querySelector('.evp'),bx=R.querySelector('.evx');document.documentElement.classList.add('evon');
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fit=()=>{const h=H.getBoundingClientRect(),p=P.getBoundingClientRect();const nx=innerWidth>760?Math.min(80,Math.max(32,innerWidth*.04)):0/* 12/18 Liz: nudge left */;Object.assign(R.style,{left:(p.left-h.left-nx)+'px',top:(p.top-h.top)+'px',height:p.height+'px',right:'0px'})};
fit();addEventListener('resize',fit);document.fonts&&document.fonts.ready.then(fit);addEventListener('load',fit);
const io=new IntersectionObserver(es=>es.forEach(x=>{const f=x.target,v=f.querySelector('video'),inn=x.intersectionRatio>.75;f.classList.toggle('on',inn);if(inn&&!RM){if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})}else v.pause()}),{root:T,threshold:[0,.75,1]});K.forEach(k=>io.observe(k));
const step=()=>K[0].getBoundingClientRect().width+parseFloat(getComputedStyle(T).columnGap||14);
const idx=()=>Math.round(T.scrollLeft/step());
const upd=()=>{const i=idx();N.textContent=String(i+1).padStart(2,'0');bp.disabled=T.scrollLeft<4;bx.disabled=T.scrollLeft>=T.scrollWidth-T.clientWidth-4};
T.addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});upd();
bp.onclick=()=>T.scrollBy({left:-step(),behavior:RM?'auto':'smooth'});bx.onclick=()=>T.scrollBy({left:step(),behavior:RM?'auto':'smooth'});
T.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();bx.click()}if(e.key==='ArrowLeft'){e.preventDefault();bp.click()}});
let d=null;T.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;d={x:e.clientX,s:T.scrollLeft,m:0};T.setPointerCapture(e.pointerId)});
T.addEventListener('pointermove',e=>{if(!d)return;const dx=e.clientX-d.x;if(Math.abs(dx)>4){d.m=1;T.classList.add('drag')}T.scrollLeft=d.s-dx});
const up=()=>{if(!d)return;const m=d.m;d=null;if(!m)return;const s=step(),t=Math.round(T.scrollLeft/s)*s;T.classList.remove('drag');T.scrollTo({left:t,behavior:RM?'auto':'smooth'})};T.addEventListener('pointerup',up);T.addEventListener('pointercancel',up);
};document.readyState==='loading'?addEventListener('DOMContentLoaded',go):go()})();
/* 12/18 Our Story layout options: ?st2=a|b|c */
/* 12/18 Liz: orbit (d) is the default; ?st2=old = the vertical timeline, ?st2=a|b|c the other layouts */(function(){const m=location.search.match(/[?&]st2=(\w+)/),v=m?m[1]:'d';if(/^[abcd]$/.test(v))document.documentElement.classList.add('st2'+v)})();

/* 12/18 Our Story ?st2=d: orbit carousel */
(function(){const go=()=>{const O=document.querySelector('.orb');if(!O||!document.documentElement.classList.contains('st2d'))return;const C=[...O.querySelectorAll('.oc')],n=C.length,N=O.querySelector('.evn b'),RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let cur=0,rot=0,tgt=0,raf=0;
const lay=()=>{const W=O.clientWidth,ph=innerWidth<=760,cw=C[0].offsetWidth,OSZ=document.documentElement.classList.contains('osz'),SS=OSZ?.56:.72,PW=OSZ?((O.querySelector('.oph')||{}).offsetWidth||100):0,Rx=ph?W*1.1:OSZ?Math.min(cw*.5+cw*SS*.5+PW*.95+12,innerWidth/2-cw*SS*.5-20):Math.min(cw*.5+cw*SS*.5+Math.min(60,W*.03),innerWidth/2-cw*SS*.5-24),Ry=ph?0:26;C.forEach((c,i)=>{let a=((i-rot)%n+n)%n;if(a>n/2)a-=n;const th=a*2*Math.PI/n,z=Math.cos(th),x=Math.sin(th)*Rx,y=(z-1)*Ry,s=SS+(1-SS)*Math.max(z,0)-.2*Math.max(-z,0),op=z<-.2?0:(ph&&Math.abs(a)>.3?0:Math.min(1,(z+.2)*6));c.style.transform=`translate(-50%,-50%) translate(${x.toFixed(1)}px,${y.toFixed(1)}px) scale(${s.toFixed(3)})`;c.style.opacity=Math.abs(a)<.02?1:op.toFixed(3);c.style.zIndex=Math.round((z+1)*10);c.style.pointerEvents=op<.1?'none':'';c.querySelector('.ocb').style.filter=Math.abs(a)<.5?'':'brightness(.42)'})};
const anim=()=>{const d=tgt-rot;if(Math.abs(d)<.002){rot=tgt;lay();raf=0;return}rot+=d*.12;lay();raf=requestAnimationFrame(anim)};
const set=i=>{const k=((i%n)+n)%n;let d=k-((Math.round(tgt)%n)+n)%n;if(d>n/2)d-=n;if(d<-n/2)d+=n;tgt=Math.round(tgt)+d;cur=k;C.forEach((c,j)=>{c.classList.toggle('on',j===k);c.setAttribute('aria-hidden',j===k?'false':'true')});N.textContent=String(k+1).padStart(2,'0');if(RM){rot=tgt;lay()}else if(!raf)raf=requestAnimationFrame(anim)};
C.forEach((c,i)=>c.addEventListener('click',()=>{if(i!==cur)set(i)}));
O.querySelector('.orp').onclick=()=>set(cur-1);O.querySelector('.orx').onclick=()=>set(cur+1);
O.addEventListener('keydown',e=>{if(e.key==='ArrowRight')set(cur+1);if(e.key==='ArrowLeft')set(cur-1)});
addEventListener('resize',lay);lay();
const io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();O.classList.add('in');set(0)}},{threshold:.35});io.observe(O);
};document.readyState==='loading'?addEventListener('DOMContentLoaded',go):go()})();

/* 12/18 team names on one line like the streamer cards: shrink a name only if it doesn't fit */
(function(){const fit=()=>{if(innerWidth<901)return;document.querySelectorAll('body.ip-about #tmrail .tcard>h3').forEach(h=>{h.style.removeProperty('--nf');const b=parseFloat(getComputedStyle(h).fontSize),w=h.clientWidth,s=h.scrollWidth;if(s>w+1)h.style.setProperty('--nf',Math.max(12,b*w/s*.98).toFixed(2)+'px')})};const go=()=>{fit();document.fonts&&document.fonts.ready.then(fit);addEventListener('resize',fit)};document.readyState==='loading'?addEventListener('DOMContentLoaded',go):go()})();
/* 12/18 Code of Conduct finishing pass (?cocfx=off = static) */
(()=>{const c=document.querySelector('#conduct .cocb');if(!c||/[?&]cocfx=off/.test(location.search))return;const R=matchMedia('(prefers-reduced-motion:reduce)').matches;document.documentElement.classList.add('cocfx');
const g=[...c.querySelectorAll('.cbg')],bars=[...c.querySelectorAll('.cbt i')],n=c.querySelector('.cbn b');
if(R)g.forEach(x=>x.classList.add('in'));else{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=g.indexOf(e.target);setTimeout(()=>e.target.classList.add('in'),i===0?0:60);io.unobserve(e.target)}}),{threshold:.2,rootMargin:'0px 0px -8% 0px'});g.forEach(x=>io.observe(x))}
let cur=-1;const upd=()=>{const m=innerHeight*.5;let k=0;g.forEach((x,i)=>{if(x.getBoundingClientRect().top<m)k=i});if(k===cur)return;cur=k;g.forEach((x,i)=>x.classList.toggle('act',i===k));bars.forEach((b,i)=>b.classList.toggle('on',i<=k));if(n)n.textContent='0'+(k+1)};
addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});upd()})();
/* 12/18 FAQ topic tabs, glossary search, Team Sheets toggle (?ts=on) */
(()=>{if(/[?&]ts=on/.test(location.search))document.body.classList.add('tson');
const f=document.getElementById('faq');if(f){const tabs=[...f.querySelectorAll('.fqt .tab')],gs=[...f.querySelectorAll('.fqg')];f.querySelector('.fqt').addEventListener('click',e=>{const b=e.target.closest('.tab');if(!b)return;tabs.forEach(t=>t.setAttribute('aria-selected',t===b));gs.forEach(g=>g.hidden=g.dataset.f!==b.dataset.f);b.scrollIntoView({block:'nearest',inline:'nearest'})})}
const g=document.getElementById('glossary');if(g){const inp=g.querySelector('input'),it=[...g.querySelectorAll('.gi')],ne=g.querySelector('.gne');const gm=g.querySelector('.gmore');if(gm)gm.onclick=()=>{g.classList.add('gall');gm.remove()};inp.addEventListener('input',()=>{const q=inp.value.trim().toLowerCase();let n=0;g.classList.toggle('gall',!!q||!gm.isConnected);it.forEach(x=>{const on=!q||x.textContent.toLowerCase().includes(q);x.hidden=!on;if(on)n++});ne.hidden=n>0})}})();
/* 12/18 FAQ: ?faq=split shows the earlier tabbed split; default is the simple list. First question starts open. */
(()=>{if(/[?&]faq=split/.test(location.search))document.documentElement.classList.add('faqsplit');/* 12/18 Liz: keep accordions collapsed */})();
/* ?faqgrp=open: every FAQ topic open */
if(/[?&]faqgrp=open/.test(location.search))document.querySelectorAll('#faq .fqlg').forEach(d=>d.open=true);
/* ?faqal=center: centered FAQ heading/list */
if(/[?&]faqal=center/.test(location.search))document.documentElement.classList.add('faqctr');
/* 12/18 Liz: Code of Conduct open/close rows, now ?coc=rows (bento is the default). ?coc=cards = the B card version */
(()=>{if(!/[?&]coc=rows/.test(location.search))return;const c=document.querySelector('#conduct .cocb');if(!c)return;document.documentElement.classList.add('cocacc');
c.querySelectorAll('.cbg').forEach((g,i)=>{const s=g.querySelector('small'),h=g.querySelector('h3'),u=g.querySelector('ul');const b=document.createElement('button');b.type='button';b.setAttribute('aria-expanded',false);b.append(s,h);b.insertAdjacentHTML('beforeend','<i aria-hidden="true"></i>');const x=document.createElement('div');x.className='cbx';x.append(u);g.prepend(b);g.append(x);
b.onclick=()=>{const on=!g.classList.contains('open');g.classList.toggle('open',on);b.setAttribute('aria-expanded',on)}})})();
/* ?sms=band mock: slim Text Swish strip */
(()=>{if(/[?&]sms=panels/.test(location.search)){document.documentElement.classList.add('smspanels');return}document.documentElement.classList.add('smsband');const b=document.getElementById('text-swish-band');if(b)new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){b.classList.add('on');o.disconnect()}},{threshold:.3}).observe(b)})();

/* 12/18 Glossary A: index + definition panel. ?gl=grid = card grid */
(()=>{const g=document.getElementById('glossary');if(!g)return;if(/[?&]gl=grid/.test(location.search)){document.documentElement.classList.add('glgrid');return}
const D=JSON.parse(document.getElementById('gldata').textContent),T=[...g.querySelectorAll('.glt')],P=g.querySelector('.gld'),B=g.querySelector('.gldb'),N=P.querySelector('small b');let cur=0;
const show=(i,tap)=>{cur=(i+D.length)%D.length;T.forEach((t,k)=>t.setAttribute('aria-pressed',k===cur));N.textContent=String(cur+1).padStart(2,'0');B.innerHTML='';const h=document.createElement('h3'),p=document.createElement('p');h.textContent=D[cur][0];p.textContent=D[cur][1];B.append(h,p);B.classList.remove('sw');void B.offsetWidth;B.classList.add('sw');
if(tap&&matchMedia('(max-width:900px)').matches){const r=P.getBoundingClientRect();if(r.top<70||r.bottom>innerHeight)P.scrollIntoView({block:'start',behavior:'smooth'})}};
const hov=matchMedia('(hover:hover)').matches;T.forEach((t,i)=>{t.onclick=()=>show(i,1);if(hov)t.onmouseenter=()=>show(i)});
g.querySelector('.glp').onclick=()=>show(cur-1);g.querySelector('.gln').onclick=()=>show(cur+1)})();
if(/[?&]faqcol=1/.test(location.search))document.documentElement.classList.add('faqone');

/* 12/18 Liz: bento Code of Conduct + FAQ cards are the default on Community. ?coc=rows|cards = older versions, ?faq=list = topic list. FAQ cards start closed */
(()=>{const q=location.search,h=document.documentElement;if(/[?&]coc=(rows|cards|v1|old)/.test(q))h.classList.add('cocalt');if(/[?&]faq=list/.test(q))h.classList.add('faqlist');
document.querySelectorAll('#faq .fqcq>button').forEach(b=>b.addEventListener('click',()=>{const c=b.parentElement,on=!c.classList.contains('open');c.classList.toggle('open',on);b.setAttribute('aria-expanded',on)}))})();

/* 12/18 Liz: FAQ cards in 3 columns. ?faqcol=2 = the two-column version (8 + 8, doc order down then across) */
(()=>{if(!/[?&]faqcol=2/.test(location.search))return;const g=document.querySelector('#faq .fqcg');if(!g)return;document.documentElement.classList.add('faqc2');const cards=[...g.querySelectorAll('.fqcq')],h=Math.ceil(cards.length/2);g.innerHTML='';[cards.slice(0,h),cards.slice(h)].forEach(L=>{const c=document.createElement('div');c.className='fqccol';L.forEach(x=>c.appendChild(x));g.appendChild(c)})})();
/* 12/18 FAQ mocks: ?faqv=grid (even grid, answer panel under the row), ?faqv=lines (plain divider rows) */
(()=>{const m=(location.search.match(/[?&]faqv=(grid|lines)/)||[])[1];if(!m)return;const h=document.documentElement,g=document.querySelector('#faq .fqcg');if(!g)return;
if(m==='lines'){h.classList.add('faqlines');return}
h.classList.add('faqgrid');const cards=[...g.querySelectorAll('.fqcq')];g.innerHTML='';cards.forEach(c=>g.appendChild(c));let pan=null,cur=null;
const close=()=>{if(pan)pan.remove();pan=null;if(cur){cur.classList.remove('act');cur.querySelector('button').setAttribute('aria-expanded','false')}cur=null};
cards.forEach((c,i)=>{const b=c.querySelector('button');b.addEventListener('click',e=>{e.stopImmediatePropagation();c.classList.remove('open');const same=cur===c;close();if(same)return;
 const n=getComputedStyle(g).gridTemplateColumns.split(' ').length,end=Math.min(Math.ceil((i+1)/n)*n,cards.length)-1;
 pan=document.createElement('div');pan.className='fqcp';pan.setAttribute('role','region');pan.innerHTML='<small>'+c.querySelector('small').textContent+'</small><b>'+b.querySelector('span').lastChild.textContent+'</b>'+c.querySelector('.fqca>div').innerHTML;
 cards[end].after(pan);cur=c;c.classList.add('act');b.setAttribute('aria-expanded','true')},true)});
const x=document.querySelector('#faq .fqcx');if(x){x.classList.add('ingrid');g.appendChild(x)}let lw=innerWidth;addEventListener('resize',()=>{if(innerWidth!==lw){lw=innerWidth;close()}})})();
/* 12/18 Liz: FAQ one column with topic pills (All first, questions start closed). ?faqv=cols = 3 columns */
(()=>{if(/[?&](faqv=(?!pills)|faqcol=)/.test(location.search))return;const g=document.querySelector('#faq .fqcg');if(!g)return;document.documentElement.classList.add('faqpills');
const cards=[...g.querySelectorAll('.fqcq')];g.innerHTML='';cards.forEach(c=>g.appendChild(c));
const tops=[];cards.forEach(c=>{const t=c.querySelector('small').textContent;if(!tops.includes(t))tops.push(t)});
const bar=document.createElement('div');bar.className='fqpl';bar.setAttribute('role','group');bar.setAttribute('aria-label','Filter questions by topic');
const mk=(t,n)=>{const b=document.createElement('button');b.type='button';b.innerHTML=t+' <small>'+n+'</small>';b.setAttribute('aria-pressed',t==='All'?'true':'false');b.onclick=()=>{bar.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));cards.forEach(c=>{c.hidden=!(t==='All'||c.querySelector('small').textContent===t)})};bar.appendChild(b)};
mk('All',cards.length);tops.forEach(t=>mk(t,cards.filter(c=>c.querySelector('small').textContent===t).length));g.before(bar)
/* 12/18 Liz reference: topic tabs stacked on the left with the contact box under them, questions on the right. ?faqv=pills = pills row above */
if(!/[?&]faqv=pills/.test(location.search)){document.documentElement.classList.add('faqtabs');const lay=document.createElement('div');lay.className='fqlay';const side=document.createElement('div');side.className='fqside';g.before(lay);side.appendChild(bar);const x=document.querySelector('#faq .fqcx');if(x)side.appendChild(x);lay.appendChild(side);lay.appendChild(g);bar.setAttribute('aria-orientation','vertical')}
})();
/* 12/18 Text Swish mocks: ?smsv=card | ?smsv=line */
/* 12/18 Liz: thin Text Swish strip is the default. ?smsv=band = earlier band */
/* 12/18 Liz: Text Swish as a text on a phone is the default. ?smsv=mini = slim strip */
(()=>{const m=(location.search.match(/[?&]smsv=(card|line|band|mini)/)||[])[1];if(m!=='band')document.documentElement.classList.add('sms'+(m||'phone'))})();
if(/[?&]fqx=old/.test(location.search))document.documentElement.classList.add('fqxold');
(()=>{const b=document.getElementById('text-swish-band');if(!b||!document.documentElement.classList.contains('smsphone'))return;b.classList.add('js-sph');if(!('IntersectionObserver' in window)){b.classList.add('on');return}const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){b.classList.add('on');o.disconnect()}}),{threshold:.35});o.observe(b)})();
(()=>{if(/[?&]cbbtn=old/.test(location.search))document.documentElement.classList.add('cbbtnold')})();
(()=>{if(/[?&]clean=old/.test(location.search))document.documentElement.classList.add('cleanold')})();

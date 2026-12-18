/* 12/17 Liz asked for more micro-interactions + scroll effects. Preview only: all off until switched on in the Motion panel (bottom left) or with ?mi=all / ?mi=words,drift,... Choices are remembered across pages. Everything stays off under Reduce Motion. */
(()=>{
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion:reduce)').matches,FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;
const FX=[['words','Headlines rise word by word'],['drift','Photos drift as you scroll'],['wipe','Photos wipe in'],['line','Timeline fills as you scroll (About)'],['mag','Buttons pull to the cursor'],['count','Numbers count up']];
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
/* 12/17 Liz: 4, 5 and 6 on by default (closest to the homepage: scroll-driven fill like the globe, tilt like Big Hits, count-up like the trust bar). 1-3 stay switchable. ?mi=off = none */
/* 12/17 Liz "i like all the motion stuff": all six on by default (new storage key so earlier saved picks don't hold them back). Panel still switches each one */
/* 12/17 Liz kept 03-06; 01 words + 02 drift off by default (still switchable) */let on=new Set(['wipe','line','count']/* 12/18 Liz: button pull off by default */);
try{const sv=localStorage.getItem('swmi5');if(sv)on=new Set(JSON.parse(sv))}catch(e){}
const q=location.search.match(/[?&]mi=([\w,]+)/);if(q)on=new Set(q[1]==='all'?FX.map(f=>f[0]):q[1]==='off'?[]:q[1].split(','));
const inView=el=>{const r=el.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight};
const above=el=>el.getBoundingClientRect().bottom<=0;
const once=(els,fn,th=.3)=>{const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){io.unobserve(x.target);fn(x.target)}}),{threshold:th});els.forEach(e=>above(e)?fn(e,1):io.observe(e));return io};

/* 1 words */
const H=()=>$$('#page h2.d');
function split(h){if(h.dataset.mis)return;h.dataset.mis=1;let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const parts=c.textContent.split(/(\s+)/);if(parts.length===1&&!parts[0].trim())return;const f=document.createDocumentFragment();parts.forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p));return}const o=document.createElement('span');o.className='miw';const w=document.createElement('span');w.className='miwi';w.style.setProperty('--wi',i++);w.textContent=p;o.appendChild(w);f.appendChild(o)});c.replaceWith(f)}else if(c.nodeType===1&&c.tagName!=='BR'&&!c.classList.contains('need'))walk(c)})};walk(h)}
let wio;const words={on(){H().forEach(split);wio=once(H(),(h,now)=>{if(now)h.classList.add('minow');h.classList.add('miin')},.35)},off(){wio&&wio.disconnect();H().forEach(h=>h.classList.remove('miin','minow'))}};

/* 2 drift (parallax) */
const DR='.pband,.wfr,#mph';let raf=0;
const dtick=()=>{raf=0;const vh=innerHeight;$$(DR).forEach(el=>{const r=el.getBoundingClientRect();if(r.bottom<-50||r.top>vh+50)return;const p=((r.top+r.height/2)-vh/2)/vh;el.style.setProperty('--py',(Math.max(-1,Math.min(1,p))*-6).toFixed(2)+'%')})};
const dreq=()=>{if(!raf)raf=requestAnimationFrame(dtick)};
const drift={on(){addEventListener('scroll',dreq,{passive:true});addEventListener('resize',dreq);dtick()},off(){removeEventListener('scroll',dreq);removeEventListener('resize',dreq);$$(DR).forEach(el=>el.style.removeProperty('--py'))}};

/* 3 wipe */
const WP='.wfr,#mph,.pband';let pio;
const wipe={on(){$$(WP).forEach(el=>{if(!inView(el)&&!above(el))el.classList.add('miwp')});pio=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){pio.unobserve(x.target);x.target._mi.classList.add('miwpin')}}),{threshold:.2});$$(WP).forEach(el=>{if(above(el)){el.classList.add('miwpin');return}const w=el.classList.contains('pband')?el:el.parentElement;w._mi=el;pio.observe(w)})},off(){pio&&pio.disconnect();$$(WP).forEach(el=>el.classList.remove('miwp','miwpin'))}};

/* 4 timeline fill (About, vertical layout) */
let fl,ch,lt=0;
const ltick=()=>{lt=0;if(!fl)return;const r=ch.getBoundingClientRect(),cs=getComputedStyle(ch,'::before'),t=parseFloat(cs.top)||0,b=parseFloat(cs.bottom)||0,len=r.height-t-b;Object.assign(fl.style,{left:cs.left,top:t+'px',width:cs.width,height:len+'px'});const k=Math.max(0,Math.min(1,(innerHeight*.94-(r.top+t))/len));fl.style.transform='scaleY('+k.toFixed(4)+')';const y=r.top+t+len*k;$$('li',ch).forEach(li=>{const lr=li.getBoundingClientRect(),hit=y>=lr.top+12;if(hit&&!li.classList.contains('mion')){li.classList.add('mion');const yr=li.querySelector('.yr:not(.ym)');if(yr&&on.has('count'))countYr(yr)}else if(!hit)li.classList.remove('mion')})};
const lreq=()=>{if(!lt)lt=requestAnimationFrame(ltick)};
const line={on(){ch=document.querySelector('body.stv #story2 .chap');if(!ch)return;fl=document.createElement('i');fl.className='mifl';fl.setAttribute('aria-hidden','true');ch.prepend(fl);R.classList.add('mi-lineok');addEventListener('scroll',lreq,{passive:true});addEventListener('resize',lreq);ltick()},off(){removeEventListener('scroll',lreq);removeEventListener('resize',lreq);fl&&fl.remove();fl=null;R.classList.remove('mi-lineok');ch&&$$('li',ch).forEach(li=>li.classList.remove('mion'))}};

/* 5 magnetic buttons + card tilt */
const MB='#page .btn,nav.top .live',TC='.tcard,#chs .c,.wfr';
const mm=e=>{const b=e.currentTarget,r=b.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height/2);b.style.translate=(dx*.12).toFixed(1)+'px '+(dy*.16).toFixed(1)+'px'/* 12/18 Liz "weird bounce": softer pull, no overshoot on release */};
const ml=e=>{e.currentTarget.style.translate=''};
const tm=e=>{const c=e.currentTarget;if(c.classList.contains('open'))return;const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.rotate=(-y).toFixed(3)+' '+x.toFixed(3)+' 0 '+(Math.hypot(x,y)*9).toFixed(2)+'deg';c.style.setProperty('--mx',(x+.5)*100+'%');c.style.setProperty('--my',(y+.5)*100+'%')};
const tl=e=>{e.currentTarget.style.rotate=''};
const mag={on(){if(!FINE)return;$$(MB).forEach(b=>{b.addEventListener('pointermove',mm);b.addEventListener('pointerleave',ml)});/* 12/18 Liz: remove the tilt on hover photos. ?tilt=on brings it back */if(/[?&]tilt=on/.test(location.search))$$(TC).forEach(c=>{c.parentNode.style.perspective='1100px';c.addEventListener('pointermove',tm);c.addEventListener('pointerleave',tl)})},off(){$$(MB).forEach(b=>{b.removeEventListener('pointermove',mm);b.removeEventListener('pointerleave',ml);b.style.translate=''});$$(TC).forEach(c=>{c.removeEventListener('pointermove',tm);c.removeEventListener('pointerleave',tl);c.style.rotate='';c.parentNode.style.perspective=''})}};

/* 6 count up */
const run=(el,from,to,pad,ms)=>{if(!el.dataset.mio)el.dataset.mio=el.textContent;const t0=performance.now(),f=t=>{const k=Math.min(1,(t-t0)/ms),v=Math.round(from+(to-from)*(1-Math.pow(1-k,3)));el.textContent=String(v).padStart(pad,'0');if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
function countYr(el){const v=parseInt(el.dataset.mio||el.textContent,10);if(v)run(el,v-14,v,4,1100)}
let cio;const NS='.jsteps .n,.hxstk .n';
const count={on(){cio=once($$(NS),(el,now)=>{if(now)return;const t=el.dataset.mio||el.textContent.trim(),v=parseInt(t,10);if(isNaN(v))return;run(el,0,v,t.length,900+v*120)},.6);if(!on.has('line'))once($$('#story2 .yr:not(.ym)'),(el,now)=>{if(!now)countYr(el)},.6)},off(){cio&&cio.disconnect();$$('[data-mio]').forEach(el=>el.textContent=el.dataset.mio)}};

const API={words,drift,wipe,line,mag,count};
function set(k,v){if(v){on.add(k);R.classList.add('mi-'+k);API[k].on()}else{on.delete(k);R.classList.remove('mi-'+k);API[k].off()}try{localStorage.setItem('swmi5',JSON.stringify([...on]))}catch(e){}paint()}

/* panel */
const P=document.createElement('div');P.id='mip';P.innerHTML='<button type="button" class="mipt" aria-expanded="false" aria-controls="mipb">Motion preview <b></b></button><div class="mipb" id="mipb" hidden><p>03, 04 and 06 are on by default. Switch any on or off to compare.'+(RM?'<br><em>Your device has Reduce Motion on, so these stay off.</em>':'')+'</p><ul>'+FX.map((f,i)=>'<li><button type="button" data-k="'+f[0]+'" aria-pressed="false"'+(RM?' disabled':'')+'><i></i><span><small>0'+(i+1)+'</small>'+f[1]+'</span></button></li>').join('')+'</ul><div class="mipa"><button type="button" data-all="1"'+(RM?' disabled':'')+'>All on</button><button type="button" data-all="0"'+(RM?' disabled':'')+'>All off</button></div><div class="mipm"><button type="button" data-mock aria-pressed="false"><i></i><span><small>NEW</small>Homepage-style sections (Big Hits ring, Meet the Crew band)</span></button></div></div>';
document.body.appendChild(P);
const T=P.querySelector('.mipt'),B=P.querySelector('.mipb');
function paint(){const mb=P.querySelector('[data-mock]');if(mb)mb.setAttribute('aria-pressed',document.documentElement.classList.contains('mock'));T.querySelector('b').textContent=on.size+'/'+FX.length;$$('[data-k]',P).forEach(b=>b.setAttribute('aria-pressed',on.has(b.dataset.k)))}
T.onclick=()=>{const o=B.hidden;B.hidden=!o;T.setAttribute('aria-expanded',o)};
P.addEventListener('click',e=>{if(e.target.closest('[data-mock]')){const v=!document.documentElement.classList.contains('mock');document.documentElement.classList.toggle('mock',v);try{localStorage.setItem('swmock',v?'1':'0')}catch(x){}dispatchEvent(new Event('scroll'));paint();return}const b=e.target.closest('[data-k]');if(b)set(b.dataset.k,!on.has(b.dataset.k));const a=e.target.closest('[data-all]');if(a)FX.forEach(f=>{if(on.has(f[0])!==(a.dataset.all==='1'))set(f[0],a.dataset.all==='1')})});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!B.hidden){B.hidden=true;T.setAttribute('aria-expanded','false')}});
if(RM)on.clear();
const start=[...on];on.clear();
if(document.readyState==='complete')start.forEach(k=>set(k,1));else addEventListener('load',()=>start.forEach(k=>set(k,1)));
paint();
})();

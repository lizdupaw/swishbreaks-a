# Option B for the globe section (boss/Liz request 12/9): cities light up on scroll and
# small vertical "live stream" tiles pop in over them, more and more as you scroll.
# Builds globe-b.html from index.html; the working prototype (index.html) is NOT changed.
# Run after build.py:  python3 build.py && python3 build_globe_b.py
orig = open('index.html').read()
if 'GLOBE OPTION B' in orig: raise SystemExit('index.html already has Option B: run build.py first')
open('globe-a.html','w').write(orig)  # Option A (original globe) kept as its own page
s = orig

def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

CSS = r"""
/* ===== GLOBE OPTION B: cities light up + live tiles populate on scroll ===== */
.size{height:260vh}html.glong .size{height:360vh}/* 12/15 Steven: took too long to scroll; 360vh -> 260vh. ?globe=long = old */
.globe .city text{display:none}
.globe .city circle{fill:#E6EEF566}
.live{position:absolute;inset:0;pointer-events:none;z-index:1}/* 12/10: NYC box sits in front of the live tiles */.nycbox{z-index:5}
.ldot{position:absolute;width:7px;height:7px;margin:-3.5px;border-radius:50%;background:var(--lime);box-shadow:0 0 0 0 #C6FF4F88,0 0 12px var(--lime);opacity:0;transform:scale(.2);transition:opacity .35s,transform .45s cubic-bezier(.3,1.6,.5,1)}
.ldot.on{opacity:1;transform:none;animation:lping 2.2s infinite}
@keyframes lping{0%{box-shadow:0 0 0 0 #C6FF4F99,0 0 12px var(--lime)}100%{box-shadow:0 0 0 16px #C6FF4F00,0 0 12px var(--lime)}}
.ltile{position:absolute;width:var(--tw);aspect-ratio:9/16;margin-left:calc(var(--tw)/-2);border-radius:10px;overflow:hidden;background:#000;
 box-shadow:0 0 0 2px var(--blue),0 14px 34px #000a;opacity:0;transform:translateY(14px) scale(.6);transform-origin:50% 100%;transition:opacity .35s,transform .5s cubic-bezier(.3,1.5,.5,1)}
.ltile.on{opacity:1;transform:none}
.ltile video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ltile::after{content:"";position:absolute;inset:0;background:linear-gradient(#0000 55%,#000c)}
.ltile b{position:absolute;left:6px;top:6px;z-index:2;padding:3px 6px 2px;border-radius:4px;background:#E5252B;font:700 8px/1 var(--f-b);letter-spacing:.12em;color:#fff}
.ltile b::before{content:"";display:inline-block;width:5px;height:5px;margin:0 4px 1px 0;border-radius:50%;background:#fff;animation:lblink 1.2s infinite}
@keyframes lblink{50%{opacity:.25}}
.ltile i{position:absolute;left:7px;right:6px;bottom:6px;z-index:2;font:600 8px/1.1 var(--f-b);font-style:normal;letter-spacing:.14em;text-transform:uppercase;color:#fff}
.lstem{position:absolute;width:1.5px;margin-left:-.75px;background:linear-gradient(var(--blue),#C6FF4F);opacity:0;transform-origin:50% 100%;transform:rotate(var(--a,0rad)) scaleY(0);transition:opacity .3s,transform .4s}
.lstem.on{opacity:.9;transform:rotate(var(--a,0rad))}
.lcount{margin-top:28px;display:flex;align-items:center;gap:14px;font:600 13px var(--f-b);letter-spacing:.16em;text-transform:uppercase;color:#cfd6dd}
.lcount b{font:900 clamp(28px,2.6vw,52px)/1 var(--f-d);color:var(--lime);letter-spacing:.02em;min-width:2.2ch}
.lcount em{font-style:normal;color:#ffffff66;font-size:11px}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){.size{height:auto}.ltile b{font-size:9px;padding:3px 5px 2px;left:4px;top:4px}.ltile i{font-size:9px;letter-spacing:.04em;left:5px;right:3px;bottom:5px}}
"""
rep('</style>', CSS + '</style>')

# counter under the copy (counts tiles that are live on screen right now; it is a prototype counter, not real data)
rep('<p class="rv d1">Collectors tune in from everywhere. Every break, every hit and every order runs through one room in New York.</p>',
    '<p class="rv d1">Collectors tune in from everywhere. Every break, every hit and every order runs through one room in New York.</p>'
    '')  # 12/9: 'cities live now' counter removed at Liz's request

rep('<div class="nycbox" id="nycbox">', '<div class="live" id="live"></div><div class="nycbox" id="nycbox">')

rep('Globe · pinned: globe turns as you scroll, arcs draw in to NYC, HQ label lands.',
    'Globe OPTION B · as you scroll, cities light up and live-stream tiles pop in over them, more and more until it feels like everywhere is live. '
    'Tiles reuse Swish clips already in the prototype (Big Hits rips, channel clips) — NOT real streams from those cities. Option A (original globe) = globe-a.html.')

JS = r"""
/* GLOBE OPTION B — cities light up on scroll; vertical live tiles populate over them */
{const LIVE=[ // [city, lat, lon, clip or '', tile offset x, tile offset y (in tile widths)] — ILLUSTRATIVE cities
 ['Dallas',32.78,-96.8,'assets/rips/wemby.mp4',-.2,-1.2],
 ['Toronto',43.65,-79.38,'assets/ch/breaks.mp4',.9,-1.5],
 ['Los Angeles',34.05,-118.24,'assets/rips/kobe.mp4',-.6,-1.1],
 ['Miami',25.76,-80.19,'assets/rips/flagg.mp4',-1.3,-.2],
 ['Chicago',41.88,-87.63,'assets/rips/clark.mp4',-.5,-2.2],
 ['Atlanta',33.75,-84.39,''],['Phoenix',33.45,-112.07,''],['Boston',42.36,-71.06,''],
 ['São Paulo',-23.55,-46.63,'assets/rips/elly.mp4',.4,-1.3],
 ['Seattle',47.61,-122.33,'assets/rips/steph.mp4',-.3,-1.6],
 ['Mexico City',19.43,-99.13,'assets/rips/brunson.mp4',-1.1,-.6],
 ['Houston',29.76,-95.37,''],['Denver',39.74,-104.99,''],['Montreal',45.5,-73.57,''],
 ['Bogotá',4.71,-74.07,''], // 12/9: tile removed (sat behind Lima)
 ['London',51.51,-0.13,'assets/rips/leclerc.mp4',-.4,-1.3],
 ['Philadelphia',39.95,-75.17,''],['Nashville',36.16,-86.78,''],['Vancouver',49.28,-123.12,''],
 ['Lima',-12.05,-77.04,'assets/ch/bats.mp4',-1.0,-.9],
 ['Buenos Aires',-34.6,-58.38,'assets/rips/sga.mp4',.7,-.8],
 ['Madrid',40.42,-3.7,'assets/who-reel.mp4',.6,-1.0],
 ['Minneapolis',44.98,-93.27,''],['Las Vegas',36.17,-115.14,''],['Charlotte',35.23,-80.84,''],
 ['Caracas',10.48,-66.9,''],['San Juan',18.47,-66.1,''],['Santiago',-33.45,-70.67,''],['Dublin',53.35,-6.26,''],['Lisbon',38.72,-9.14,'']];
 // 12/9: extra lit dots only (no video) across populated land, so the sphere reads busier — ILLUSTRATIVE
 const DOTS_ALL=[[47.6,-117.4],[45.5,-122.7],[37.8,-122.4],[38.6,-121.5],[32.7,-117.2],[33.4,-111.9],[35.1,-106.6],[40.8,-111.9],[39.1,-94.6],
  [41.3,-96.0],[44.9,-93.2],[43.0,-87.9],[42.3,-83.0],[39.8,-86.2],[39.1,-84.5],[38.3,-85.8],[35.1,-90.0],[29.9,-90.1],[30.3,-97.7],
  [29.4,-98.5],[35.5,-97.5],[36.2,-95.9],[32.3,-90.2],[33.5,-86.8],[30.3,-81.7],[28.5,-81.4],[27.9,-82.5],[32.1,-81.1],[35.8,-78.6],
  [37.5,-77.4],[38.9,-77.0],[39.3,-76.6],[40.4,-80.0],[41.5,-81.7],[43.0,-78.9],[42.7,-73.8],[41.8,-71.4],[44.0,-79.5],[45.4,-75.7],
  [46.8,-71.2],[51.0,-114.1],[53.5,-113.5],[49.9,-97.1],[44.6,-63.6],[20.7,-103.3],[25.7,-100.3],[21.2,-86.8],[14.6,-90.5],[9.0,-79.5],
  [18.0,-76.8],[18.5,-69.9],[10.4,-75.5],[6.2,-75.6],[-0.2,-78.5],[-2.2,-79.9],[-12.0,-77.0],[-16.5,-68.1],[-22.9,-43.2],[-19.9,-43.9],
  [-15.8,-47.9],[-25.4,-49.3],[-30.0,-51.2],[-34.9,-56.2],[-31.4,-64.2],[-8.1,-34.9],[-3.7,-38.5],[53.5,-2.2],[52.5,-1.9],[55.9,-3.2],
  [48.9,2.4],[50.8,4.4],[52.4,4.9],[43.3,-2.9],[41.4,2.2],[37.4,-6.0],[45.8,-1.6],[64.1,-21.9],[14.7,-17.4],[6.5,3.4],[5.6,-0.2],[33.6,-7.6]];/* 12/9: 20% fewer green dots overall (111 to 89), taken evenly from dot-only cities; every live city kept. ?dots=all restores */const DROP=Math.round((LIVE.length+DOTS_ALL.length)*.2),DOTS=/[?&]dots=all/.test(location.search)?DOTS_ALL:DOTS_ALL.filter((_,j)=>Math.floor((j+1)*DROP/DOTS_ALL.length)===Math.floor(j*DROP/DOTS_ALL.length));
 DOTS.forEach(([la,lo],j)=>LIVE.push(['',la,lo,'',0,0,.08+((j*37)%DOTS.length)/DOTS.length*.84]));
 /* 12/10 mobile: tiles piled up on a phone-width globe, so phones show 4 spread-out tiles (every lit dot stays) */
 const MOB=['Seattle','Mexico City','London','Lima'];
 const N0=LIVE.length-DOTS.length,host=$('#live'),N=N0,items=LIVE.map(([n,la,lo,clip,dx,dy,at],i)=>{
  const d=document.createElement('span');d.className='ldot';host.appendChild(d);let t=null,st=null;
  if(clip){st=document.createElement('span');st.className='lstem';host.appendChild(st);
   t=document.createElement('div');t.className='ltile';t.innerHTML=`<video muted loop playsinline preload="none" data-src="${clip}"></video><b>LIVE</b><i>${esc(n)}</i>`;host.appendChild(t);}
  return {la,lo,dx:dx||0,dy:dy||-1.2,d,t,st,m:MOB.includes(n),mdx:n==='Lima'?-.3:(dx||0),at:at??(.06+i*(.78/N))};});
 const base=drawGlobe;
 drawGlobe=function(p){base(p);
  const W=gEl.clientWidth,sc=W/600*1.24,c=W/2,mob=PHONE(),tw=mob?Math.max(54,W*.15):Math.max(46,Math.min(92,W*.105));host.style.setProperty('--tw',tw+'px');let live=0;
  items.forEach(o=>{const [x,y,z]=proj(rot(o.la,o.lo));const vis=z>.12,on=vis&&p>=o.at,X=c+x*sc,Y=c+y*sc;
   o.d.style.left=X+'px';o.d.style.top=Y+'px';o.d.classList.toggle('on',on);o.d.style.visibility=vis?'':'hidden';
   if(o.t){const hideT=mob&&!o.m,von=on&&!hideT,vvis=vis&&!hideT;const th=tw*16/9,tx=mob?Math.max(tw/2+2,Math.min(W-tw/2-2,X+o.mdx*tw)):X+o.dx*tw,ty=Y+o.dy*tw-th;o.t.style.left=tx+'px';o.t.style.top=ty+'px';o.t.style.visibility=vvis?'':'hidden';
    // 12/9: connector runs from the dot straight to its own tile's bottom-centre (no lines that miss a video)
    const vx=tx-X,vy=(ty+th-6)-Y,len=Math.hypot(vx,vy);o.st.style.left=X+'px';o.st.style.top=(Y-len)+'px';o.st.style.height=len+'px';
    o.st.style.setProperty('--a',Math.atan2(vx,-vy)+'rad');o.st.classList.toggle('on',von&&len>4);o.st.style.visibility=vvis?'':'hidden';
    const v=o.t.querySelector('video');
    if(von&&!o.t.classList.contains('on')){o.t.classList.add('on');if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{});}
    else if(!von&&o.t.classList.contains('on')){o.t.classList.remove('on');v.pause();}}
   if(on)live++;});
  };
 drawGlobe(0);}
"""
rep('onScroll();\n}\n</script>', JS + 'onScroll();\n}\n</script>')
open('index.html', 'w').write(s)  # 12/9 Liz: lit cities applied to the main prototype
open('globe-b.html', 'w').write(s.replace('<title>', '<title>Globe Option B · ', 1))
print('index.html = Option B, globe-a.html = original, globe-b.html written')

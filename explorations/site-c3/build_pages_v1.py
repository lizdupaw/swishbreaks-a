# C3 12/16 FIRST PASS (kept as an option: writes watch-v1.html etc., ?pages=v1 on the new pages). Builds the inner pages (watch, about, community, learn, join-*) from template.html's
# shared parts (head fonts, the whole homepage <style>, nav, footer) + page bodies below.
# Copy source: Google Doc "Page Copy: Watch, About, Community, Learn" (12/16). Anything the doc leaves
# blank is shown as a lime "needed" chip, never invented.
import re, html
T = open('template.html').read()
LOGO = open('logo.svgfrag').read()
css = T[T.index('<style>') + 7:T.index('</style>')]
fonts = re.search(r'<link rel="preconnect".*?display=swap" rel="stylesheet">', T, re.S).group(0)
icons = re.search(r'<link rel="icon".*?apple-touch-icon.png">', T, re.S).group(0)
footer = T[T.index('<footer id="footer">'):T.index('</footer>') + 9]
footer = (footer.replace('<a href="#ch">Watch</a><a href="#who">About</a><a href="#crew">Swish Community</a><a href="#">Learn</a><a href="#">Help</a>',
                         '<a href="watch.html">Watch</a><a href="about.html">About</a><a href="community.html">Swish Community</a><a href="learn.html">Learn</a><a href="#" data-soon>Help</a>'))
e = html.escape
NEED = lambda t='Copy needed': f'<span class="need">{e(t)}</span>'
CHEV = '<svg class="chev" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'

def nav(cur):
    def a(href, label, key, cls=''):
        on = ' aria-current="page"' if key == cur else ''
        return f'<a href="{href}"{on}{(" class=\"" + cls + "\"") if cls else ""}>{label} {CHEV}</a>'
    return f'''<nav class="top" aria-label="Main">
  <a class="ltab" href="index.html" aria-label="Swish Breaks home">{LOGO}</a>
  <div class="links">
    {a('about.html', 'About', 'about', 'hide-md')}
    {a('community.html', 'Swish Community', 'community')}
    {a('learn.html', 'Learn', 'learn', 'hide-md')}
    <a href="#" data-soon class="hide-md">Help {CHEV}</a>
    <a class="pill" href="watch.html"{' aria-current="page"' if cur == 'watch' else ''}><span class="dot"></span>WATCH LIVE <span class="badge" aria-label="9 live">9</span></a>
    <button class="burger" id="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><i></i><i></i></button>
  </div>
</nav>
<div id="mnav" aria-hidden="true"><div class="mi">
  <a href="watch.html">Watch</a><a href="about.html">About</a><a href="community.html">Swish Community</a><a href="learn.html">Learn</a><a href="#" data-soon>Help</a>
  <div class="mf"><span>Follow</span><a href="#" data-soon>Whatnot ↗</a><a href="#" data-soon>TikTok ↗</a><a href="#" data-soon>Fanatics Live ↗</a></div>
</div></div>'''

PCSS = r'''
/* ---------- C3 inner pages ---------- */
body.ip{clip-path:none!important;transform:none!important;opacity:1!important}
.ip main{padding:calc(76px + clamp(48px,7vw,120px)) var(--pad) clamp(60px,8vw,140px)}
.ip .phd{max-width:1100px;margin-bottom:clamp(36px,4.5vw,80px)}
.ip .phd h1{font:900 clamp(28px,8.2vw,128px)/.95 var(--f-d);text-transform:uppercase;margin:0}
.ip .phd p{font-size:clamp(16px,1.25vw,22px);font-weight:300;opacity:.85;max-width:780px;margin:22px 0 0}
.ip section{margin-top:clamp(70px,9vw,160px)}
.ip section:first-of-type{margin-top:0}
.ip h2.d{font-size:clamp(26px,6.4vw,84px);line-height:.98}
@media (min-width:761px){.ip h2.d{font-size:clamp(34px,4.6vw,84px)}}
.ip h3{font:900 clamp(20px,1.6vw,28px)/1.05 var(--f-d);text-transform:uppercase;margin:0 0 12px}
.ip .lede{font-size:clamp(16px,1.15vw,20px);font-weight:300;opacity:.85;max-width:760px;margin:18px 0 0}
.need{display:inline-block;padding:2px 10px;border:1px dashed var(--lime);border-radius:99px;color:var(--lime);font:600 11px/1.6 var(--f-b);letter-spacing:.1em;text-transform:uppercase;vertical-align:middle}
.ip .row{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.ip .sub{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 clamp(30px,3vw,50px);position:sticky;top:76px;z-index:5;padding:12px 0;background:var(--char)}
.ip .sub a{padding:9px 18px;border:1px solid #ffffff2e;border-radius:99px;font:600 12px var(--f-b);letter-spacing:.1em;text-transform:uppercase}
.ip .sub a:hover,.ip .sub a.on{border-color:var(--cyan);color:var(--cyan)}
nav.top a[aria-current="page"]:not(.pill){color:var(--cyan)}
/* Watch */
.wf{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:34px}
.wf button{height:44px;padding:0 22px;border-radius:99px;border:1.5px solid #ffffff40;background:none;cursor:pointer;font:600 12px var(--f-b);letter-spacing:.12em;text-transform:uppercase;color:#fff}
.wf button[aria-pressed="true"]{background:#fff;color:var(--ink);border-color:#fff}
.wgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,470px),1fr));gap:clamp(18px,1.8vw,34px)}
.wc{display:grid;grid-template-columns:min(40%,250px) 1fr;gap:clamp(16px,2vw,30px);padding:clamp(14px,1.4vw,22px);border-radius:16px;background:var(--card);border:1px solid #ffffff12;transition:border-color .3s,box-shadow .3s}
.wc:hover{border-color:color-mix(in srgb,var(--cc) 60%,transparent);box-shadow:0 0 40px -12px var(--cc)}
.wc[hidden]{display:none}
.wc .wim{position:relative;aspect-ratio:9/16;border-radius:10px;overflow:hidden;background:#000;align-self:start}
.wc .wim img,.wc .wim video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.wc .wim video{left:3.4%;top:2.1%;width:93.2%;height:95.8%;border-radius:4px;opacity:0;transition:opacity .4s}
.wc.vplay .wim video{opacity:1}
.wc .wbd{display:flex;flex-direction:column;gap:14px;padding-top:4px}
.wc .plat{font:700 11px var(--f-b);letter-spacing:.16em;text-transform:uppercase;color:var(--cc)}
.wc h3{margin:0}
.wc dl{margin:0;display:grid;gap:12px}
.wc dt{font:700 10.5px var(--f-b);letter-spacing:.16em;text-transform:uppercase;opacity:.55;margin-bottom:4px}
.wc dd{margin:0;font-size:14px;line-height:1.45}
.wc .faces{display:flex;flex-wrap:wrap;gap:6px 4px}
.wc .chip{display:flex;align-items:center;gap:6px;padding:3px 10px 3px 3px;border-radius:99px;background:#ffffff10;font:600 12px var(--f-b)}
.wc .chip img,.wc .chip b{width:26px;height:26px;border-radius:50%;object-fit:cover;flex:none}
.wc .chip b{display:grid;place-items:center;background:#ffffff1f;font:700 10px var(--f-b)}
.wc .btn{height:46px;padding:0 22px;margin-top:auto;align-self:flex-start;font-size:11.5px}
@media (max-width:520px){.wc{grid-template-columns:1fr}.wc .wim{width:52%;max-width:200px}}
.cta-band{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:24px;padding:clamp(28px,3.4vw,56px);border-radius:20px;background:linear-gradient(120deg,#0a2a55,#0A0A0C 70%);border:1px solid #0182FD55}
.cta-band p{margin:8px 0 0;opacity:.85;font-weight:300}
/* About */
.letter{max-width:820px;font-size:clamp(17px,1.2vw,21px);line-height:1.7;font-weight:300}
.letter h3{font-family:var(--f-b);font-style:italic;text-transform:none;font-weight:600;font-size:clamp(22px,1.8vw,30px);margin:46px 0 14px;color:var(--cyan)}
.letter h3:first-child{margin-top:0}
.letter .sig{margin-top:34px;font-weight:500}
.ppl{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:16px;margin-top:30px}
.ppl .p{display:flex;align-items:center;gap:14px;padding:16px;border-radius:14px;background:var(--card);border:1px solid #ffffff12}
.ppl .av{width:54px;height:54px;border-radius:50%;flex:none;display:grid;place-items:center;background:linear-gradient(135deg,#0182FD,#02F0F8);color:var(--ink);font:900 16px var(--f-d)}
.ppl b{display:block;font-weight:600}
.ppl span{font-size:13px;opacity:.7}
.ppl h4{grid-column:1/-1;margin:14px 0 0;font:700 12px var(--f-b);letter-spacing:.18em;text-transform:uppercase;color:var(--lime)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:clamp(18px,2vw,40px)}
@media (max-width:900px){.two{grid-template-columns:1fr}}
.panel{padding:clamp(28px,3vw,52px);border-radius:20px;background:var(--card);border:1px solid #ffffff12}
.panel p{opacity:.85;font-weight:300}
/* Community */
.wall{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:clamp(16px,1.6vw,28px);margin-top:36px}
.hc{border-radius:14px;overflow:hidden;background:var(--card);border:1px solid #ffffff12;transition:transform .4s var(--ease),border-color .3s}
.hc:hover{transform:translateY(-6px);border-color:var(--cyan)}
.hc .hm{position:relative;aspect-ratio:4/5;background:#000}
.hc .hm img,.hc .hm video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hc .hm video{opacity:0;transition:opacity .35s}
.hc.vplay .hm video{opacity:1}
.hc .t{padding:16px 18px 20px;display:grid;gap:6px}
.hc .t b{font:900 16px/1.1 var(--f-d);text-transform:uppercase}
.hc .t i{font-style:normal;font-size:13px;opacity:.75}
.hc .t small{font-size:12px;opacity:.85;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.form{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:28px;max-width:860px}
.form label{display:grid;gap:6px;font:600 11px var(--f-b);letter-spacing:.14em;text-transform:uppercase;opacity:.85}
.form label.w{grid-column:1/-1}
.form input,.form select{height:52px;padding:0 18px;border-radius:12px;border:1px solid #ffffff2e;background:#0A0A0C;color:#fff;font:400 15px var(--f-b);letter-spacing:0;text-transform:none}
.form input:focus,.form select:focus{outline:2px solid var(--cyan);outline-offset:1px}
.form .fine{grid-column:1/-1;font-size:13px;opacity:.7;margin:0}
@media (max-width:640px){.form{grid-template-columns:1fr}}
/* Learn */
.steps{counter-reset:s;display:grid;gap:14px;margin:28px 0 0;padding:0;list-style:none;max-width:860px}
.steps li{counter-increment:s;display:flex;gap:18px;align-items:flex-start;padding:20px 22px;border-radius:14px;background:var(--card);border:1px solid #ffffff12;font-size:clamp(15px,1.1vw,19px)}
.steps li::before{content:counter(s);flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#0182FD,#02F0F8);color:var(--ink);font:900 17px var(--f-d)}
.fmts{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,240px),1fr));gap:16px;margin-top:26px}
.fmts div{padding:24px;border-radius:14px;background:var(--card);border:1px solid #ffffff12}
.fmts b{display:block;font:900 18px/1.05 var(--f-d);text-transform:uppercase;color:var(--cyan);margin-bottom:10px}
.fmts p{margin:0;opacity:.85;font-weight:300;font-size:15px}
.joins{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:16px;margin-top:28px}
.joins a{display:flex;flex-direction:column;gap:10px;padding:26px;border-radius:16px;background:var(--card);border:1px solid #ffffff12;transition:border-color .3s,transform .4s var(--ease)}
.joins a:hover{border-color:var(--cyan);transform:translateY(-4px)}
.joins b{font:900 22px/1 var(--f-d);text-transform:uppercase}
.joins span{font:600 12px var(--f-b);letter-spacing:.12em;text-transform:uppercase;color:var(--cyan)}
.crumb{font:600 12px var(--f-b);letter-spacing:.14em;text-transform:uppercase;opacity:.7;margin-bottom:18px;display:inline-block}
.crumb:hover{opacity:1;color:var(--cyan)}
'''

JS = r'''<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
window.PHONE=window.PHONE||(()=>innerWidth<=760);
(()=>{const b=$('#burger'),m=$('#mnav');if(!b)return;const set=on=>{document.body.classList.toggle('mopen',on);document.body.classList.toggle('lock',on);b.setAttribute('aria-expanded',on);m.setAttribute('aria-hidden',!on)};b.onclick=()=>set(!document.body.classList.contains('mopen'));m.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});addEventListener('keydown',e=>{if(e.key==='Escape')set(false)})})();
(()=>{const s=$('#soon');let t;document.addEventListener('click',e=>{const a=e.target.closest('[data-soon]');if(!a)return;e.preventDefault();s.textContent=(a.dataset.soon||'Page to come')+' · prototype';s.classList.add('on');clearTimeout(t);t=setTimeout(()=>s.classList.remove('on'),1800)})})();
(()=>{const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12});$$('.rv').forEach(el=>io.observe(el))})();
/* hover (touch: on screen) plays the clip */
(()=>{const touch=matchMedia('(hover:none)').matches;$$('[data-v]').forEach(c=>{const v=c.querySelector('video');if(!v)return;const on=()=>{if(!v.src)v.src=c.dataset.v;v.play().then(()=>c.classList.add('vplay')).catch(()=>{})},off=()=>{c.classList.remove('vplay');v.pause()};
 if(touch){new IntersectionObserver(es=>es.forEach(x=>x.intersectionRatio>.6?on():off()),{threshold:[0,.6]}).observe(c)}else{c.addEventListener('mouseenter',on);c.addEventListener('mouseleave',off)}})})();
</script>'''

def page(slug, title, body, extra_js=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Swish Breaks Site C3</title>{icons}
<meta name="robots" content="noindex,nofollow">
{fonts}
<style>{css}{PCSS}</style>
</head>
<body class="ip ip-{slug}">
{nav(slug)}
<div id="page">
<main>
{body}
</main>
{footer}
</div>
<div id="soon" role="status" aria-live="polite"></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="sgrad" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#02F0F8"/><stop offset="1" stop-color="#0182FD"/></linearGradient></defs></svg>
{JS}{extra_js}
</body>
</html>'''

def tag(txt, pos='right:var(--pad);top:110px'):
    return f'<div class="tag" style="position:absolute;{pos};max-width:380px">{txt}</div>'

# ---------------- WATCH ----------------
# name -> face file (assets/faces3). None = no headshot yet (initials).
FACE = {'Zuck': 'zuck', 'Lese': 'lese', 'Splatt': 'splat', 'Chef': 'chef', 'Smalls': 'smalls', 'Rosey': 'rosey', 'Coop': 'coop',
        'Country': 'big-country', 'Witz': 'witz', 'Vandy': 'vandy', 'Will': None, 'Amaan': 'amaan', 'Vin': 'vin', 'Mr.C': 'mr-c', 'RC': 'rc',
        'Zeus': 'zeus', 'Slice': 'slice', 'BT': 'bt', 'JB': 'jb', 'Kenny': 'kenny', 'Squintz': None, 'Fife': 'fife', 'Donzy': 'donzy',
        'Deuce': 'deuce', 'Mads': 'mads', 'Moose': 'moose', 'Jayo': None, 'Cowboy': 'cowboy', 'Lasky': 'lasky', 'Trix': 'trix',
        'Jordan': None, 'Jay': None, 'Clover': 'clover', 'Nate': 'nate-dawg', 'Joey': 'joey', 'Breezy': 'breezy', 'Zone': 'zone',
        'Mintz': 'mintz', 'BtOmZz': 'btomz', 'T-rose': 't-rose', 'Saint': None, 'Mikey': 'mikey', 'ChiChi': 'chichi'}
CC = {'breaks': '#04a5fe', 'hits': '#df7d00', 'poke': '#fbed00', 'smash': '#f84602', 'bats': '#57fc05', 'rips': '#5d34f3', 'grails': '#e4eac8'}
WN, FL, TT = 'Whatnot', 'Fanatics Live', 'TikTok'
# [channel name, key, platform, cover, clip, breakers, what we break, usually live]  (all copy verbatim from the doc)
CARDS = [
 ['Swish Breaks', 'breaks', WN, 'breaks-wn', 'breaks.mp4', 'Zuck, Lese, Splatt, Chef, Smalls, Rosey, Coop', 'Sports - team breaks, player breaks.', '11am ET - 2am ET'],
 ['Swish Hits', 'hits', WN, 'hits-wn', 'hits.mp4', 'Country, Witz, Vandy', 'Condensed player breaks and team breaks of every new release to hit the market, Basketball, Football, College Football, Baseball, Tennis, and so much more!', '10 AM ET - 1:00 AM ET.'],
 ['Swish Poke', 'poke', WN, 'poke-wn', 'poke.mp4', 'Will, Amaan, Vin', 'Pokemon Team Type breaks 33-Spots', '10 AM ET - 1:00 AM ET.'],
 ['Swish Smash', 'smash', WN, 'smash-wn', 'smash.mp4', 'Mr.C, RC', 'Condensed character breaks and movie breaks of all entertainment products in the hobby; Disney, Marvel, Spongebob and so much more.', '6PM ET - 2 AM ET'],
 ['Swish Bats', 'bats', FL, 'bats-fl', 'bats.mp4', 'Zeus, Slice, BT, JB, Kenny, Squintz', 'Team breaks and condensed player breaks of the biggest and newest product releases specializing in Baseball.', '8am ET - 2 AM ET'],
 ['Swish Breaks', 'breaks', FL, 'breaks-fl', 'breaks.mp4', 'Fife, Donzy, Deuce, Mads, Moose, Jayo', None, '11 AM ET - 3:30 AM ET.'],
 ['Swish Breaks', 'breaks', TT, 'breaks-tt', 'breaks.mp4', 'Cowboy, Lasky, Trix, Jordan, Jay', 'Team breaks of the biggest/newest product releases specializing in Basketball, Football, and Baseball', '10 AM ET - 3:30 AM ET.'],
 ['Swish Rips', 'rips', TT, 'rips-tt', 'rips.mp4', 'Clover, Nate, Joey', 'Condensed player breaks of the biggest/newest product releases specializing in Basketball, Football, and Baseball', '10 AM ET - 3:30 AM ET.'],
 ['Swish Grails', 'grails', TT, 'grails-tt', None, 'Breezy, Zone, Mintz, BtOmZz', None, '10 AM ET - 3:30 AM ET.'],
 ['Swish Poke', 'poke', TT, 'poke-tt', 'poke.mp4', 'T-rose, Saint, Mikey, ChiChi', '250-spot character breaks featuring sets like 151, Prismatic Evolutions, Ascended Heores, 30th Anniversary + more', '10 AM ET - 3:30 AM ET.'],
]
def chip(n):
    f = FACE.get(n)
    inner = f'<img src="assets/faces3/{f}.jpg" alt="" loading="lazy">' if f else f'<b aria-hidden="true">{e(re.sub("[^A-Za-z]", "", n)[:2].upper())}</b>'
    return f'<span class="chip" title="{"" if f else "Headshot needed"}">{inner}{e(n)}</span>'
def wcard(c):
    n, k, pf, cov, vid, br, what, live = c
    names = [x.strip() for x in br.split(',')]
    pfk = {'Whatnot': 'wn', 'Fanatics Live': 'fl', 'TikTok': 'tt'}[pf]
    return f'''<article class="wc rv" data-pf="{pfk}" style="--cc:{CC[k]}"{f' data-v="assets/ch/{vid}"' if vid else ''}>
  <div class="wim"><img src="assets/ch/cover/{cov}.webp" alt="{e(n)} crew, live on {pf}" loading="lazy">{'<video muted loop playsinline preload="none"></video>' if vid else ''}</div>
  <div class="wbd"><div><div class="plat">{pf}</div><h3>{e(n)}</h3></div>
  <dl><div><dt>Breakers</dt><dd class="faces">{''.join(chip(x) for x in names)}</dd></div>
  <div><dt>What we break</dt><dd>{e(what) if what else NEED()}</dd></div>
  <div><dt>Usually live</dt><dd>{e(live)}</dd></div></dl>
  <a class="btn" href="#" data-soon="Opens {e(n)} on {pf}">Watch on {pf}</a></div>
</article>'''
watch = f'''{tag('C3 12/16 · Watch. All copy from the client doc “Page Copy: Watch, About, Community, Learn”. Doc has the Breaks Fanatics card titled “Swish Poke” (typo, shown as Swish Breaks). Blank in the doc: Breaks Fanatics + Grails “What we break”. No headshot yet: Will, Squintz, Jayo, Jordan, Jay, Saint (initials). Kenny, Breezy, Zone, Mintz, BtOmZz: from the 12/15 Headshots folder. Grails has no hover clip.')}
<div class="phd"><div class="eye rv"><b>WATCH</b></div><h1 class="rv">Watch Swish <span class="cy">Live</span></h1><p class="rv d1">55+ breakers across Whatnot, Fanatics Live and TikTok.<br>There’s a stream for every type of collector.</p></div>
<div class="wf rv" role="group" aria-label="Filter by platform"><button type="button" aria-pressed="true" data-f="all">All</button><button type="button" aria-pressed="false" data-f="wn">Whatnot</button><button type="button" aria-pressed="false" data-f="fl">Fanatics Live</button><button type="button" aria-pressed="false" data-f="tt">TikTok</button></div>
<div class="wgrid" id="wgrid">{''.join(wcard(c) for c in CARDS)}</div>
<section><div class="cta-band rv"><div><h2 class="d">What’s a break?</h2><p>Learn how a break works before you jump in.</p></div><a class="btn blue" href="learn.html#breaks-101">Breaks 101</a></div></section>'''
watch_js = '''<script>$$('.wf button').forEach(b=>b.onclick=()=>{$$('.wf button').forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;$$('.wc').forEach(c=>c.hidden=f!=='all'&&c.dataset.pf!==f)});</script>'''

# ---------------- ABOUT ----------------
LEAD = [('Andrew Rimland', 'CEO'), ('Jesse Rimland', 'Co-Founder'), ('Steve Flisler', 'COO'), ('Jacob Edri', 'Chief Product Officer'),
        ('Jared Kranz', None), ('Rob Aberman', None), ('Brett', 'Director of VIP Experience'), ('Zach Scarpa', 'Head of Pokémon Operations'),
        ('Cael Hamel', 'Head of Content and Community')]
MGMT = [('Will Sanchez', 'Lead Software Engineer'), ('Simran Juneja', 'Lead Data & Analytics Engineer'), ('Nick Famularo', 'Sr Manager Fulfillment Operations'),
        ('Madi Dean', 'Lead Customer Success Manager'), ('James Holland', 'Broadcast Production Manager')]
def person(n, t):
    ini = ''.join(w[0] for w in n.split()[:2]).upper()
    return f'<div class="p rv"><span class="av" aria-hidden="true">{ini}</span><div><b>{e(n)}</b><span>{e(t) if t else NEED("Title needed")}</span></div></div>'
about = f'''{tag('C3 12/16 · About. Copy from the client doc. Blank in the doc: the Our Story headline (the letter’s two italic lines are used as its headings), titles for Jared Kranz and Rob Aberman, Brett’s last name, the Open Roles link, the press kit. Initials stand in for photos.')}
<div class="phd"><div class="eye rv"><b>ABOUT</b></div><h1 class="rv">Built by Collectors.<br><span class="cy">For Collectors.</span></h1></div>
<section id="story"><div class="eye rv"><b>OUR STORY</b></div><p class="rv" style="margin:0 0 30px">{NEED('Headline needed')}</p>
<div class="letter rv"><h3>Every collection starts with a feeling.</h3>
<p>For our co-founders, brothers Drew and Jesse Rimland, that feeling began in 2006. They were two kids with binders full of trading cards, spending afternoons sorting through pages, trading with friends, and debating who had the better collection. Jesse was all Kobe. Drew was all LeBron. Those binders held more than cards. They held memories, friendships, and a love for the game that never faded.</p>
<p>In 2020, Drew and Jesse turned that childhood passion into Swish. What began in a small town in New Jersey has grown into the largest collecting community in New York City. Through it all, our purpose has stayed the same: to share the joy of collecting with as many people as possible.</p>
<h3>A place for every collector</h3>
<p>Collecting has always been about more than what’s on the card. It’s the player who made you fall in love with the game. It’s the memory of opening packs with a parent, a sibling, or a best friend. It’s the conversations, the stories, and the people you meet along the way.</p>
<p>That’s what Swish is built around. Our streams are a place to gather, learn about the players and products you love, and connect with people who share your passion. Whether you’ve been collecting your whole life or you’re just getting started, you belong here.</p>
<p class="sig">See you on stream,<br>Andrew, CEO and Co-founder</p></div></section>
<section id="team"><div class="eye rv"><b>THE TEAM</b></div><h2 class="d rv">Leadership and<br><span class="cy">management.</span></h2>
<div class="ppl"><h4>Leadership</h4>{''.join(person(*p) for p in LEAD)}<h4>Management</h4>{''.join(person(*p) for p in MGMT)}</div></section>
<section class="two">
<div class="panel rv" id="careers"><div class="eye"><b>CAREERS</b></div><h2 class="d">Join the Team</h2><p>We're building the best team in collecting: breakers, content, operations and more. If you love the hobby and want to help bring collectors together, we want to hear from you.</p><div class="row"><a class="btn blue" href="#" data-soon="Open roles link needed">See Open Roles</a></div></div>
<div class="panel rv d1" id="press"><h2 class="d">Partners &amp; Press</h2><p>Some of our favorite moments started with a simple conversation. Have a partnership idea or a story to tell? Reach out.</p><div class="row"><a class="btn blue" href="#" data-soon="Partner contact needed">Partner With Us</a><a class="btn" href="#" data-soon="Press contact needed">Press Inquiries</a></div><p style="margin-top:22px">Press kit (logos, founder photos, fast facts): {NEED('Needed')}</p></div>
</section>'''

# ---------------- COMMUNITY ----------------
HITS = [('ae', 'Anthony Edwards', 'Eminence Logoman Patch Auto 1/1'), ('kobe', 'Kobe Bryant', 'Prizm Gold'), ('elly', 'Elly De La Cruz', 'Topps Dynasty Patch Auto RC 1/1'),
        ('clark', 'Caitlin Clark', 'Panini Royalty Green Kaboom RC 1/1'), ('steph', 'Stephen Curry', 'Flawless Star Swatches Patch Auto 1/1'),
        ('wemby', 'Victor Wembanyama', 'Flawless Star Swatches Patch RC 1/1'), ('flagg', 'Cooper Flagg', '’25 Topps Midnight Rookie Patch Auto 1/1'),
        ('brunson', 'Jalen Brunson', '25–26 Topps Chrome Ultraviolet 1/1 Superfractor'), ('leclerc', 'Charles Leclerc', 'Topps Dynasty F1 · Ferrari 1/1'),
        ('sga', 'Dončić · SGA · Trae Young', 'Flawless Triple Logoman 1/1')]
def hcard(h):
    k, n, s = h
    return f'''<article class="hc rv" data-v="assets/rips/{k}.mp4"><div class="hm"><img src="assets/hits/card-{k}.jpg" alt="{e(n)}, {e(s)}" loading="lazy"><video muted loop playsinline preload="none"></video></div>
<div class="t"><b>{e(n)}</b><i>{e(s)}</i><small>Pulled by {NEED('@streamer')} · Breaker {NEED('Needed')} · {NEED('Date')}</small></div></article>'''
community = f'''{tag('C3 12/16 · Swish Community. Copy from the client doc. Big Hits Wall uses the 10 hits already on the homepage (Dropbox card photos + rip clips); who pulled each, breaker and date are not supplied yet. Code of Conduct: heading only in the doc. Swish Reserve body copy: doc says “Need copy here”. The form does not send anywhere.')}
<div class="phd"><div class="eye rv"><b>SWISH COMMUNITY</b></div><h1 class="rv">Swish<br><span class="cy">Community</span></h1></div>
<nav class="sub" aria-label="On this page"><a href="#wall">Big Hits Wall</a><a href="#conduct">Code of Conduct</a><a href="#reserve">Swish Reserve</a></nav>
<section id="wall"><h2 class="d rv">The Big Hits Wall</h2><p class="lede rv d1"><b style="font-weight:600">Pulled live. Celebrated together.</b><br>The best pulls from our streams, relive the moment.</p>
<div class="wall">{''.join(hcard(h) for h in HITS)}</div>
<div class="row rv"><a class="btn blue" href="watch.html">Catch the Next One Live</a></div></section>
<section id="conduct"><div class="panel rv"><h2 class="d">Code of Conduct</h2><p style="margin-top:18px">{NEED()}</p></div></section>
<section id="reserve"><h2 class="d rv">Swish Reserve</h2><p class="lede rv d1"><b style="font-weight:600">By invitation only.</b></p><p class="rv d1">{NEED()}</p>
<form class="form rv" id="rform">
<label>Name<input name="name" autocomplete="name" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
<label>Platform<select name="platform"><option>Whatnot</option><option>Fanatics Live</option><option>TikTok</option></select></label>
<label class="w">Username on that platform<input name="user" required></label>
<label class="w">What you collect<input name="collect"></label>
<label class="w">Who referred you (optional)<input name="ref"></label>
<div class="row" style="grid-column:1/-1;margin-top:8px"><button class="btn blue" type="submit">Request an Introduction</button></div>
<p class="fine">We'll be in touch if it's a fit.</p></form></section>'''
community_js = '''<script>$('#rform').addEventListener('submit',e=>{e.preventDefault();const s=$('#soon');s.textContent='Request sent · prototype (nothing is submitted)';s.classList.add('on');setTimeout(()=>s.classList.remove('on'),2200)});</script>'''

# ---------------- LEARN ----------------
PLAT = [('whatnot', 'Whatnot'), ('fanatics', 'Fanatics Live'), ('tiktok', 'TikTok')]
learn = f'''{tag('C3 12/16 · Learn. Copy from the client doc. Team Sheets: no sheets supplied yet. How to Join: one page per platform (doc), Swish handle left blank in the doc.')}
<div class="phd"><div class="eye rv"><b>LEARN</b></div><h1 class="rv">Breaks,<br><span class="cy">Explained</span></h1><p class="rv d1">New to breaks or new to Swish? Start here.</p></div>
<nav class="sub" aria-label="On this page"><a href="#breaks-101">Breaks 101</a><a href="#team-sheets">Team Sheets</a><a href="#join">How to Join a Break</a></nav>
<section id="breaks-101"><div class="eye rv"><b>BREAKS 101</b></div><h2 class="d rv">What Is a<br><span class="cy">Card Break?</span></h2>
<p class="lede rv d1">A break is when a breaker opens a sealed product live on stream, and every card goes to whoever owns the matching spot: a team, a player or a random slot.</p>
<h3 class="rv" style="margin-top:56px">Break Formats</h3>
<div class="fmts"><div class="rv"><b>Team breaks</b><p>Buy a team and get every card of that team pulled in the break.</p></div><div class="rv d1"><b>Player breaks</b><p>Buy a player and get every card of that player.</p></div><div class="rv d2"><b>Random team breaks</b><p>Teams are assigned at random once every spot is filled.</p></div><div class="rv d3"><b>Pokémon breaks</b><p>Buy a character or type and get every card of that character or type pulled in the break.</p></div></div>
<h3 class="rv" style="margin-top:56px">After the Hit</h3><p class="lede rv" style="margin-top:0">Your cards ship within 3-5 business days. When base cards don't ship, we donate them.<br>Questions about an order? Head to <a href="#" data-soon style="color:var(--cyan)">Help</a>.</p></section>
<section id="team-sheets"><div class="panel rv"><div class="eye"><b>TEAM SHEETS</b></div><h2 class="d">Team Sheets</h2><p>Know what's in play before you grab a spot. Each team sheet shows the key cards for every team in the product we're breaking.</p><p>{NEED('Team sheets needed')}</p></div></section>
<section id="join"><div class="eye rv"><b>HOW TO JOIN</b></div><h2 class="d rv">How to Join<br><span class="cy">a Swish Break</span></h2>
<div class="joins">{''.join(f'<a class="rv" href="join-{k}.html"><span>Step by step</span><b>{n}</b><span style="color:#fff;opacity:.7">How to join on {n} →</span></a>' for k, n in PLAT)}</div></section>'''

def join(k, n):
    steps = [f'Download {n} and create an account.', None, 'Turn on notifications so you know when we go live.',
             'Join the stream, pick your spot and check out.', 'Watch your cards get opened live.']
    li = ''.join(f'<li class="rv">{e(s)}</li>' if s else f'<li class="rv"><span>Follow Swish: @{NEED("Handle needed")}</span></li>' for s in steps)
    return f'''{tag(f'C3 12/16 · How to Join on {n}. Copy from the client doc (one page per platform). The Swish handle is blank in the doc.')}
<a class="crumb" href="learn.html#join">← Learn</a>
<div class="phd"><div class="eye rv"><b>HOW TO JOIN</b></div><h1 class="rv">How to Join a Swish Break on <span class="cy">{n}</span></h1></div>
<ol class="steps">{li}</ol>
<section><div class="cta-band rv"><div><h2 class="d">First break?</h2><p>Say hi in chat and let us know. We’ll answer your questions.</p></div><a class="btn blue" href="watch.html">Watch Swish Live</a></div></section>'''

PAGES = {'watch.html': page('watch', 'Watch', watch, watch_js), 'about.html': page('about', 'About', about),
         'community.html': page('community', 'Swish Community', community, community_js), 'learn.html': page('learn', 'Learn', learn)}
for k, n in PLAT:
    PAGES[f'join-{k}.html'] = page('learn', f'How to Join on {n}', join(k, n))
for f, h in PAGES.items():
    open(f.replace('.html', '-v1.html'), 'w').write(h.replace('<title>', '<title>v1 · '))
print('pages:', ', '.join(PAGES))

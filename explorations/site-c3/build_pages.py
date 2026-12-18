import json, os
# C3 12/16: builds the inner pages (watch, about, community, learn, join-*) from template.html's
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

# ---------------------------------------------------------------------------------------------
# 12/16 v2 (Liz: "these dont feel designed like the home page at all"): every block below reuses the
# homepage's own components and classes: framed photo hero (.hero), stats bar (.stats), Who We Are
# framed photos (.mm), channel tiles (.chs/.c/.pft), crew cards (.card/.well), hit cards (.hit/.by),
# Big Hits ring (.ring) + lime CTA (.hgo), Meet the Crew photo band with the blue fade (.crew .band).
# v1 (first pass) is kept: build_pages_v1.py -> watch-v1.html etc., or ?pages=v1 on any page.
# ---------------------------------------------------------------------------------------------
PCSS = r'''/* 12/17 Liz: heading sizes were all over the place. One scale on the subpages: hero h1 44px @1440, section h2 52px @1440, small in-section h2 24px. ?hs=old = previous *//* 12/17 heading audit: Watch channel list title stays panel size (52px is clipped in the narrow rail) */body.ip:not(.hsold) #page .drail h2{font-size:clamp(18px,1.67vw,32px)!important;line-height:1.05!important}/* 12/17 heading audit: desktop fit uses the real (narrow-letter weighted) line width so every hero h1 lands on 44px at 1440 */@media (min-width:1100px){html body.ip:not(.hsold) .hero h1.d{font-size:min(clamp(28px,3.05vw,60px),calc(100cqw / (var(--nd,var(--n)) * .87)))!important}}@media (min-width:761px){html body.ip-join.hra:not(.hsold) .hero .par{left:52.5%}html body.ip-join.hra:not(.hsold) .hero .cnt{right:48.5%}}body.ip:not(.hsold) .hero h1.d{font-size:min(clamp(28px,3.05vw,60px),calc(100cqw / (var(--n) * .87)))!important}body.ip:not(.hsold) #page h2,body.ip:not(.hsold) footer h2{font-size:clamp(30px,3.6vw,72px)!important;line-height:.96!important}@media (max-width:760px){body.ip:not(.hsold) #page h2,body.ip:not(.hsold) footer h2{font-size:clamp(28px,8.4vw,36px)!important}body.ip:not(.hsold) .hero h1.d{font-size:min(clamp(21px,7.4vw,30px),calc(100cqw / (var(--n) * .87)))!important}}

/* ---------- C3 inner pages (v2: homepage components) ---------- */
/* 12/16 v2.1 (Liz: body copy is massive): --bt = body text, --bl = intro/lead text. ?type=big = previous sizes */
.ip{--bt:clamp(14px,.88vw,17px);--bl:clamp(14px,.98vw,18px)}
body.ip{clip-path:none!important;transform:none!important;opacity:1!important}
.need{display:inline-block;padding:3px 11px;border:1px dashed var(--lime);border-radius:99px;color:var(--lime);font:600 11px/1.5 var(--f-b);letter-spacing:.1em;text-transform:uppercase;vertical-align:middle;font-style:normal}
/* page hero = the homepage hero, one photo, shorter */
.ip .hero{height:82vh;min-height:600px}
.ip .hero .cnt{bottom:15%}
.ip .hero h1{font-size:clamp(34px,4.6vw,100px)}
.ip .hero h1 span{white-space:normal}
.ip .hero h1 span:last-child{color:var(--cyan)}
.ip .hero p.sub{font-size:var(--bl);margin:20px 0 28px}
.ip .hero .slide .ph{background-position:center 35%}
.ip .hero .cta .btn{border-color:var(--blue);box-shadow:inset 0 0 0 1px var(--blue)}
.ip .hero .cta .btn.lime{background:var(--lime);border-color:var(--lime);box-shadow:none;color:var(--ink)}
.ip .hero .cta .btn.lime:hover{color:#fff}
.ip .hero .ptab{position:absolute;right:var(--pad);bottom:15%;display:flex;gap:10px;flex-wrap:wrap;justify-content:flex-end;max-width:44%;animation:fade 1s 1.2s both}
/* generic section, head like the Channels head (title left, cyan line + copy + button right) */
.sec{position:relative;overflow-x:clip;padding:clamp(70px,7vw,130px) var(--pad);background:var(--char)}
.sec.ink{background:var(--ink)}
.sec .hd{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,26vw);column-gap:4vw;align-items:start;margin-bottom:clamp(40px,4.5vw,90px)}
.sec .hd h2{font-size:clamp(28px,3.21vw,72px)}
.sec .side{padding-top:2.95vw}
.sec .side b{display:block;font:ultra-condensed 700 clamp(16px,1.16vw,26px) var(--f-c);color:var(--cyan);letter-spacing:.04em;text-transform:uppercase}
.sec .side span,.sec .side p{display:block;opacity:.85;font-weight:300;font-size:var(--bl);line-height:1.6;margin:8px 0 clamp(18px,1.6vw,30px)}
.tg{font:ultra-condensed 700 clamp(18px,1.5vw,30px) var(--f-c);color:var(--cyan);letter-spacing:.03em;text-transform:uppercase;margin:18px 0 0}
.dt{display:flex;align-items:center;gap:12px;color:var(--cyan);font:ultra-condensed 700 clamp(12px,.85vw,15px) var(--f-c);letter-spacing:.08em;text-transform:uppercase;margin:0 0 6px}.dt::after{content:"";width:28px;height:2px;background:var(--cyan)}
/* lime CTA = homepage "See all big hits" */
.hgo{display:inline-flex;align-items:center;gap:14px;height:56px;padding:0 26px 0 30px;border-radius:999px;border:2px solid var(--lime);background:var(--lime);color:var(--ink);font:600 13px var(--f-b);letter-spacing:.14em;text-transform:uppercase;cursor:pointer;transition:background .25s,color .25s}
.hgo i{font-style:normal;font-size:18px;transition:transform .3s var(--ease)}.hgo:hover,.hgo:focus-visible{background:transparent;color:var(--lime)}.hgo:hover i{transform:translateX(5px)}
/* photo band = Meet the Crew band (photo, dark fade left, Swish blue at the bottom) */
.pband{position:relative;overflow:hidden;background:var(--ink)}
.pband .band{position:absolute;inset:0;background:center 30%/cover}
.pband .band::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0A0A0Cee 0%,#0A0A0C99 55%,#0A0A0C66 100%),linear-gradient(180deg,#0A0A0C88 0%,#0A0A0C99 45%,#0182FDcc 88%,#0182FD 100%)}
.pband .bwrap{position:relative;padding:clamp(80px,8vw,150px) var(--pad)}
.pband h2.big{font-size:clamp(40px,5.6vw,120px);line-height:.95}
.pband p.lead{max-width:560px;font-size:var(--bl);font-weight:300;opacity:.92;margin:22px 0 34px}
.pband .row{display:flex;flex-wrap:wrap;align-items:center;gap:16px 26px}
/* framed photo = Who We Are .mm */
.fm{position:relative;border-radius:24px;overflow:hidden;background:#000;box-shadow:0 30px 80px #0008}
.fm img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s var(--ease)}
.fm:hover img{transform:scale(1.04)}
.fm::after{content:"";position:absolute;inset:16px;border:3px solid var(--blue);border-radius:14px;mix-blend-mode:hard-light;pointer-events:none}
.fcap{margin-top:18px;font:ultra-condensed 700 clamp(15px,1.2vw,24px)/1.15 var(--f-c);letter-spacing:.04em;text-transform:uppercase}
/* reveal for homepage components */
.ip .hit{opacity:0;transform:translateY(30px)}.ip .hit.in{opacity:1;transform:none}
.ip .card{cursor:default}
/* ---- WATCH: channel tiles ---- */
html:not(.chold) .ip .chs{display:grid;overflow:visible;grid-template-columns:repeat(5,minmax(0,1fr));row-gap:clamp(40px,4vw,80px)}
.ip .c[hidden]{display:none}
.ip .c .plat{font:ultra-condensed 700 clamp(11px,.75vw,14px) var(--f-c);letter-spacing:.1em;color:var(--cc,var(--cyan));text-transform:uppercase;margin:18px 0 -12px}
.ip .c h3{white-space:normal}
.ip .crewrow{margin-bottom:10px;flex-wrap:wrap;row-gap:6px}
.ip .crewrow span{font:700 10px var(--f-b);color:#fff;background:#2f2f34}
.ip .c .names{font:ultra-condensed 700 clamp(12px,.8vw,15px)/1.35 var(--f-c);letter-spacing:.05em;text-transform:uppercase;opacity:.8;margin:0 0 18px}
.ip .c .names i{font-style:normal;color:var(--lime)}
.ip .c dl{margin:0 0 14px}.ip .c dd{margin:0 0 16px;font-size:clamp(12px,.78vw,14px);font-weight:300;line-height:1.45;opacity:.9}

/* ---- WATCH: live board (12/16) · ?watch=grid = the tile grid ---- */
body.lbv .ip .chs.gridv,html body.lbv .chs.gridv{display:none!important}
.gridw .lbv-only{display:none}
.lbbar{display:flex;align-items:center;justify-content:space-between;gap:16px 30px;flex-wrap:wrap;margin:0 0 clamp(22px,2vw,40px)}
.lbbar .pfbar{margin:0}
.nyc{display:flex;align-items:center;gap:12px;font:ultra-condensed 700 clamp(12px,.85vw,15px) var(--f-c);letter-spacing:.14em;text-transform:uppercase;color:#ffffffb3}
.nyc b{font:700 clamp(20px,1.6vw,30px)/1 var(--f-b);letter-spacing:-.01em;color:#fff;text-transform:none}
.lbw{display:grid;grid-template-columns:minmax(0,46fr) minmax(0,54fr);gap:clamp(24px,3vw,64px);align-items:start}
/* stage: the selected channel */
.stage{position:sticky;top:96px}
.sp{display:grid;grid-template-columns:clamp(190px,15.5vw,330px) minmax(0,1fr);gap:clamp(18px,2vw,40px);align-items:start}
.sp[hidden]{display:none}
.sp.go{animation:spIn .5s var(--ease) both}
@keyframes spIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.sp .c{margin:0}
.sp .c .im{box-shadow:0 0 0 1px color-mix(in srgb,var(--cc) 55%,transparent),0 0 46px -8px var(--cc)}
.sp .c .im video{opacity:1}
.sp .plat{font:ultra-condensed 700 clamp(11px,.75vw,14px) var(--f-c);letter-spacing:.12em;color:var(--cc);text-transform:uppercase}
.sp h3{font:900 clamp(26px,2.4vw,52px)/1 var(--f-d);text-transform:uppercase;margin:10px 0 16px}
.st{display:inline-flex;align-items:center;gap:10px;height:34px;padding:0 16px;border-radius:99px;border:1px solid #ffffff33;font:ultra-condensed 700 12px var(--f-c);letter-spacing:.14em;text-transform:uppercase;margin-bottom:22px}
.st .stu{font-weight:500;opacity:.75;letter-spacing:.1em}
.st.on{border-color:#ff3b3b88;background:#ff3b3b1f}
.ldot{position:relative;width:8px;height:8px;border-radius:50%;background:#ffffff55;flex:0 0 auto}
.on .ldot{background:#ff3b3b}
.on .ldot::after{content:"";position:absolute;inset:-4px;border-radius:50%;border:2px solid #ff3b3b;animation:ldp 1.6s ease-out infinite}
@keyframes ldp{from{transform:scale(.5);opacity:1}to{transform:scale(1.6);opacity:0}}
.sp .crewrow{margin-bottom:10px}
.sp .names{font:ultra-condensed 700 clamp(12px,.8vw,15px)/1.35 var(--f-c);letter-spacing:.05em;text-transform:uppercase;opacity:.8;margin:0 0 20px}
.sp .names i{font-style:normal;color:var(--lime)}
.sp dl{margin:0 0 24px}.sp dd{margin:0 0 16px;font-size:var(--bt);font-weight:300;line-height:1.5;opacity:.9;max-width:420px}
/* schedule: one row per channel, bars = usual hours */
.sched{position:relative}
.axis{padding-left:12px}
.lr,.axis{display:grid;grid-template-columns:42px minmax(0,clamp(120px,10vw,190px)) minmax(0,1fr) clamp(92px,7vw,128px);align-items:center;gap:clamp(10px,1vw,18px)}
.axis{height:30px;border-bottom:1px solid #ffffff1f}
.axis .ax{grid-column:3;position:relative;height:100%}
.axis .ax span{position:absolute;bottom:8px;transform:translateX(-50%);font:ultra-condensed 700 11px var(--f-c);letter-spacing:.1em;color:#ffffff80;white-space:nowrap}
.lr{width:100%;padding:9px 10px 9px 12px;border:0;border-bottom:1px solid #ffffff14;background:none;color:#fff;text-align:left;cursor:pointer;position:relative;transition:background .25s}
.lr[hidden]{display:none}
.lr:hover{background:#ffffff0a}
.lr[aria-pressed=true]{background:linear-gradient(90deg,color-mix(in srgb,var(--cc) 22%,transparent),transparent 70%)}
.lr[aria-pressed=true]::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--cc)}
.lr>img{width:42px;height:42px;object-fit:cover;object-position:50% 22%;border-radius:8px;display:block}
.sp .hgo{white-space:nowrap;height:52px;padding:0 22px;gap:12px;font-size:12px;letter-spacing:.12em}
.lr .ln b{display:block;font:900 clamp(13px,.95vw,17px)/1.1 var(--f-d);text-transform:uppercase}
.lr .ln em{display:block;margin-top:4px;font:ultra-condensed 700 11px var(--f-c);font-style:normal;letter-spacing:.1em;text-transform:uppercase;color:var(--cc)}
.tk{position:relative;height:12px;border-radius:99px;background:#ffffff0f}
.tk i{position:absolute;top:0;bottom:0;border-radius:99px;background:color-mix(in srgb,var(--cc) 45%,#0A0A0C);transition:background .3s}
.lr.on .tk i,.lr[aria-pressed=true] .tk i{background:var(--cc)}
.lr .ls{display:flex;align-items:center;justify-content:flex-end;gap:8px;font:ultra-condensed 700 11px var(--f-c);letter-spacing:.1em;text-transform:uppercase;color:#ffffffa6;text-align:right}
.lr.on .ls{color:#fff}
.nowl{position:absolute;top:22px;bottom:0;width:2px;margin-left:-1px;background:#ff3b3b;pointer-events:none;z-index:2}
.nowl span{position:absolute;top:-22px;left:50%;transform:translateX(-50%);padding:3px 7px;border-radius:4px;background:#ff3b3b;font:ultra-condensed 700 10px var(--f-c);letter-spacing:.12em;white-space:nowrap}
.lbnote{margin:18px 0 0;font:ultra-condensed 700 11px var(--f-c);letter-spacing:.12em;text-transform:uppercase;color:#ffffff80}
@media (max-width:1100px){.lbw{grid-template-columns:1fr}.stage{position:relative;top:auto}}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){
 .sp{grid-template-columns:38vw minmax(0,1fr);gap:16px}.sp h3{font-size:clamp(20px,6vw,28px);margin:6px 0 12px}.st{height:30px;padding:0 12px;font-size:10px;margin-bottom:14px}
 .sp dl{display:none}.sp .hgo{white-space:normal;height:auto;min-height:46px;padding:10px 16px;font-size:11px;letter-spacing:.1em;gap:10px;max-width:100%;line-height:1.3}
 .lr,.axis{grid-template-columns:34px minmax(0,1fr) auto;row-gap:8px}
 .lr>img{width:34px;height:34px}.lbbar{display:grid;gap:14px}.lbbar .pfbar{flex-wrap:nowrap;justify-content:flex-start;margin:0 calc(var(--pad)*-1);padding:0 var(--pad)}.lr .tk{grid-column:1/-1;order:9}.axis .ax{grid-column:1/-1}.axis>span:not(.ax){display:none}
 .axis .ax span:nth-child(even){display:none}
}
/* live board, surf mode (default 12/16): no hours, no clock; hover or tap a channel to put it on the stage · ?board=sched = schedule version */
body:not(.bsched) .tk,body:not(.bsched) .ls,body:not(.bsched) .axis,body:not(.bsched) .nowl,body:not(.bsched) .nyc,body:not(.bsched) .lbnote,body:not(.bsched) .sp .st{display:none!important}
.bsched .lf,.bsched .la{display:none}
body:not(.bsched) .lr{grid-template-columns:52px minmax(0,1fr) auto 24px;padding-top:12px;padding-bottom:12px}
body:not(.bsched) .lr>img{width:52px;height:52px}
body:not(.bsched) .lr .ln b{font-size:clamp(15px,1.15vw,21px)}
.lr .lf{margin:0;flex-wrap:nowrap}
.lr .lf img,.lr .lf span{width:34px;height:34px;margin-left:-9px;border-radius:50%;border:2px solid var(--char);object-fit:cover}
.lr .lf>:first-child{margin-left:0}
.lr .la{font-size:18px;color:var(--cc);opacity:0;transform:translateX(-8px);transition:opacity .25s,transform .25s}
.lr:hover .la,.lr[aria-pressed=true] .la{opacity:1;transform:none}
body:not(.bsched) .lr:hover{background:linear-gradient(90deg,color-mix(in srgb,var(--cc) 14%,transparent),transparent 70%)}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){body:not(.bsched) .lr{grid-template-columns:44px minmax(0,1fr) 20px}body:not(.bsched) .lr>img{width:44px;height:44px}.lr .lf{display:none}}
/* Watch 12/16 v3 (default; ?stage=plain = without): the board takes the selected channel's colour + photo, channel-switch flash, bigger stage */
body:not(.splain) #channels{position:relative;isolation:isolate;overflow:clip;transition:--x 0s}
.amb{display:none}
body:not(.splain):not(.gridw) .amb{display:block;position:absolute;left:0;right:0;top:clamp(300px,24vw,420px);bottom:0;z-index:-1;pointer-events:none}
.amb i{position:absolute;inset:-12% -6%;background:center 30%/cover;filter:blur(80px) saturate(1.5);opacity:0;transition:opacity 1s ease}
.amb i.on{opacity:.42}
.amb::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,var(--char) 0%,#0000 22%,#0000 75%,var(--char) 100%),linear-gradient(90deg,#0000 40%,var(--char) 100%)}
@media (min-width:1101px){body:not(.splain) .lbw{grid-template-columns:minmax(0,56fr) minmax(0,44fr)}}
body:not(.splain) .sp{grid-template-columns:clamp(240px,19vw,400px) minmax(0,1fr)}
body:not(.splain) .sp h3{font-size:clamp(36px,3.9vw,86px);line-height:.92;margin:12px 0 22px}
body:not(.splain) .sp .c .im{box-shadow:0 0 0 2px var(--cc),0 0 90px -6px var(--cc),0 40px 80px #000b}
.zp{display:none}
body:not(.splain) .zp{display:block;position:absolute;inset:0;z-index:4;pointer-events:none;opacity:0;background:repeating-linear-gradient(0deg,#ffffff30 0 2px,#0000 2px 5px),var(--cc);mix-blend-mode:screen}
body:not(.splain) .sp.zap .zp{animation:zap .5s steps(7) both}
body:not(.splain) .sp.zap .c{animation:zjit .38s steps(5) both}
@keyframes zap{0%{opacity:1;transform:scaleY(.03)}18%{opacity:1;transform:scaleY(1)}55%{opacity:.5}100%{opacity:0}}
@keyframes zjit{0%{transform:translate(4px,-2px)}25%{transform:translate(-5px,2px)}50%{transform:translate(3px,1px)}75%{transform:translate(-2px,-1px)}100%{transform:none}}
body:not(.splain) .sp.zap h3{animation:zname .5s cubic-bezier(.16,.8,.2,1) both}
@keyframes zname{from{opacity:0;transform:translateX(-24px);letter-spacing:.08em}to{opacity:1;transform:none}}
body:not(.splain) .lr{transition:background .25s,padding .3s cubic-bezier(.16,.8,.2,1)}
body:not(.splain):not(.bsched) .lr[aria-pressed=true]{padding-left:22px}
/* Watch closing CTA: homepage ring around the Swish Live reel (?cta=band = photo band) */
.wcta{position:relative;overflow:clip;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:clamp(40px,6vw,120px);padding:clamp(100px,10vw,190px) var(--pad);background:radial-gradient(55% 75% at 78% 50%,#0182FD3d,#0182FD00 70%),var(--ink)}
.wcta>div:first-child{container-type:inline-size;justify-self:stretch}.wcta h2{font-size:clamp(28px,min(4.6vw,11.5cqw),104px);line-height:.92;margin-top:18px;white-space:nowrap}
.wcta p{max-width:520px;font-size:var(--bl);font-weight:300;opacity:.9;margin:24px 0 34px}
.wring{position:relative;width:clamp(220px,21vw,400px);aspect-ratio:1;margin-right:clamp(20px,6vw,130px)}
.wring video,.wring img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:50%;box-shadow:0 0 0 3px var(--blue),0 0 90px #0182FD77}
.wring .ring{opacity:1!important;width:158%;left:50%;top:50%;transform:translate(-50%,-50%)!important}
.wring .ring text{font-size:24px}
.wcta .hgo{height:64px;padding:0 30px 0 34px;font-size:14px}
.ctab .wcta,.ctab-w .pband{display:none}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){
 .wcta{grid-template-columns:1fr;justify-items:start;padding:80px var(--pad) 90px}.wring{order:-1;justify-self:center;width:52vw;margin:40px 0 30px}.wcta h2{font-size:clamp(28px,min(8.6vw,11.5cqw),60px)}
 body:not(.splain) .sp{grid-template-columns:38vw minmax(0,1fr)}body:not(.splain) .sp h3{font-size:clamp(22px,6.6vw,32px)}
 body:not(.splain) .amb{top:330px}}
/* ---- ABOUT ---- */
.ip .stats{padding-top:clamp(60px,5vw,96px)}
.story{display:grid;grid-template-columns:minmax(0,clamp(300px,31vw,640px)) minmax(0,1fr);gap:clamp(30px,5vw,120px);align-items:start}
.story .l{position:sticky;top:120px}
.story h2{font-size:clamp(26px,2.5vw,58px);line-height:1.02}
.story .letter{font-size:var(--bt);line-height:1.7;font-weight:300;max-width:640px}
.story .letter p{margin:0 0 1.2em;opacity:.92}
.story .letter .tg{margin:2em 0 .8em}
.story .sig{font:extra-condensed 800 clamp(26px,1.9vw,38px)/1.05 var(--f-n);margin-top:1.4em;letter-spacing:.01em}
.story .sig small{display:block;font:600 12px var(--f-b);letter-spacing:.14em;text-transform:uppercase;color:var(--cyan);margin-top:8px}
.reel{display:flex;gap:clamp(16px,1.6vw,34px);overflow-x:auto;scrollbar-width:none;margin-top:clamp(60px,6vw,110px);padding-bottom:10px;scroll-snap-type:x mandatory}.reel::-webkit-scrollbar{display:none}
.reel figure{margin:0;flex:0 0 clamp(220px,22vw,420px);scroll-snap-align:start}.reel .fm{aspect-ratio:439/674}
.pgrid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.5vw,34px)}
.pgrid .card .h{white-space:normal;line-height:1.4;min-height:2.8em}
.pgrid .well .ph{font-size:12px}
.pgrid .well .ph b{display:block;font:extra-condensed 800 clamp(44px,4vw,80px)/1 var(--f-n);color:#ffffff22;letter-spacing:.02em;margin-bottom:4px}
.crew .bar .tabs{margin:0}
.ip .crew h2{font-size:clamp(28px,5.4vw,118px)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:clamp(16px,1.6vw,34px)}
.ppan{position:relative;min-height:clamp(440px,36vw,640px);border-radius:24px;overflow:hidden;display:flex;align-items:flex-end;box-shadow:0 30px 80px #0008}
.ppan>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s var(--ease)}
.ppan:hover>img{transform:scale(1.04)}
.ppan::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0A0A0C40 0%,#0A0A0Cd0 42%,#0A0A0C 78%)}
.ppan::after{content:"";position:absolute;inset:16px;border:3px solid var(--blue);border-radius:14px;mix-blend-mode:hard-light;pointer-events:none}
.ppan::before{z-index:1}.ppan::after{z-index:3}
.ppan .pwrap{position:relative;z-index:2;padding:clamp(34px,3.4vw,64px)}
.ppan h2{font-size:clamp(28px,2.8vw,60px);line-height:1}
.ppan p{font-weight:300;opacity:.9;max-width:480px;margin:16px 0 26px;font-size:var(--bt);line-height:1.6}
.ppan .row{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.ppan small{display:block;margin-top:20px;font:ultra-condensed 700 13px var(--f-c);letter-spacing:.08em;text-transform:uppercase;opacity:.85}
/* ---- COMMUNITY ---- */
.wallhd{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4vw;align-items:center;margin-bottom:clamp(50px,5vw,100px)}
.wallhd h2{font-size:clamp(46px,5.3vw,112px);line-height:.95}
.wallhd p{font-weight:300;max-width:420px;font-size:var(--bl);color:#ffffffe6;margin:18px 0 30px}
.wslot{position:relative;width:clamp(180px,16vw,300px);aspect-ratio:5/7;margin:clamp(70px,7vw,130px) auto}
.wslot .ring{opacity:1;width:190%;left:50%;top:50%;transform:translate(-50%,-50%)!important}.wslot .ring text{font-size:26px}
.wslot img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:12px;box-shadow:0 0 0 2px #ffffff22,0 30px 60px #000a}
.ip .wall{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(30px,2.6vw,50px) clamp(14px,1.4vw,28px)}
.ip .wall .hit{cursor:default}
.cocd{display:flex;justify-content:space-between;align-items:center;gap:30px;flex-wrap:wrap;border-top:1px solid #ffffff22;border-bottom:1px solid #ffffff22;padding:clamp(40px,4vw,70px) 0}
.cocd h2{font-size:clamp(30px,2.9vw,62px);line-height:1}
.rform{display:grid;grid-template-columns:1fr 1fr;gap:14px;max-width:900px;margin-top:10px}
.rform label{display:grid;gap:8px;font:ultra-condensed 700 12px var(--f-c);letter-spacing:.12em;text-transform:uppercase}
.rform label.w{grid-column:1/-1}
.rform input,.rform select{height:60px;width:100%;border-radius:99px;border:1px solid #ffffff55;background:#141418cc;color:#fff;padding:0 26px;font:15px var(--f-b);appearance:none;-webkit-appearance:none}
.rform input:focus,.rform select:focus{outline:none;border-color:var(--cyan)}
.rform .sel{position:relative}.rform .sel::after{content:"";position:absolute;right:26px;top:50%;width:8px;height:8px;margin-top:-6px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg);pointer-events:none}
.rform .go{grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;gap:14px 24px;margin-top:14px}
.rform .go small{font-size:var(--bt);opacity:.85;font-weight:300}
/* ---- LEARN ---- */
.fmts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.fmts>div{padding:0 clamp(16px,2vw,40px)}
.fmts>div+div{border-left:1px solid #ffffff1f}
.fmts>div:first-child{padding-left:0}
.fmts .n,.jsteps .n{font:700 clamp(44px,4.6vw,104px)/1 var(--f-b);letter-spacing:-.03em;color:#fff}
.fmts .n{-webkit-text-stroke:1.5px var(--cyan);color:transparent}
.fmts h3{font:900 clamp(15px,1.2vw,24px)/1.1 var(--f-d);text-transform:uppercase;margin:22px 0 12px}
.fmts p{margin:0;font-weight:300;opacity:.88;font-size:var(--bt);line-height:1.6}
.after{display:grid;grid-template-columns:auto minmax(0,1fr);gap:clamp(30px,5vw,110px);align-items:center;margin-top:clamp(70px,7vw,130px);padding-top:clamp(50px,5vw,90px);border-top:1px solid #ffffff1f}
.after .stat{padding:0;justify-items:start;text-align:left}.after .stat .n{font-size:clamp(70px,7vw,140px)}.after .stat .l{font-size:clamp(12px,.85vw,16px)}
.after h3{font:900 clamp(22px,2vw,40px)/1 var(--f-d);text-transform:uppercase;margin:0 0 16px}
.after p{margin:0;font-weight:300;font-size:var(--bt);line-height:1.65;opacity:.9;max-width:560px}
.after a{color:var(--cyan);text-decoration:underline;text-underline-offset:4px}
.jtiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,1.6vw,34px)}
.jtiles .c{display:block}
.jtiles .c .im{aspect-ratio:4/5}
.jtiles .c h3{font-size:clamp(18px,1.6vw,34px);margin-top:22px}
.jlink{display:inline-flex;gap:6px;font-weight:600;font-size:clamp(12px,.85vw,15px);letter-spacing:.04em}.jlink i{font-style:normal;color:var(--cyan);transition:transform .25s}.c:hover .jlink i{transform:translateX(4px)}
/* join pages */
.ip-join .hero h1{font-size:clamp(30px,3.7vw,84px)}
.jwrap{display:grid;grid-template-columns:minmax(0,clamp(240px,24vw,460px)) minmax(0,1fr);gap:clamp(30px,6vw,140px);align-items:start}
.jwrap .c{position:sticky;top:120px}
.jsteps{list-style:none;margin:0;padding:0;counter-reset:s}
.jsteps li{display:grid;grid-template-columns:clamp(64px,5.5vw,120px) minmax(0,1fr);align-items:center;gap:20px;padding:clamp(18px,1.6vw,30px) 0;border-bottom:1px solid #ffffff1f}
.jsteps li:first-child{border-top:1px solid #ffffff1f}
.jsteps .n{font-size:clamp(36px,3.2vw,68px);-webkit-text-stroke:1.5px var(--cyan);color:transparent}
.jsteps span{font:500 clamp(15px,1.05vw,19px)/1.45 var(--f-b)}
.crumb{display:inline-flex;gap:8px;font:600 12px var(--f-b);letter-spacing:.14em;text-transform:uppercase;opacity:.8;margin-bottom:clamp(30px,3vw,50px)}.crumb:hover{opacity:1;color:var(--cyan)}
/* ?type=big: the v2 sizes before 12/16 v2.1 */
.ip.tbig{--bt:clamp(16px,1.15vw,21px);--bl:clamp(15px,1.15vw,20px)}.ip.tbig .hero p.sub{font-size:clamp(15px,1.15vw,22px)}
.ip.tbig .story .letter{line-height:1.75;max-width:760px}.ip.tbig .jsteps span{font:900 clamp(17px,1.6vw,32px)/1.15 var(--f-d);text-transform:uppercase}.ip.tbig .jsteps .n{font-size:clamp(40px,4vw,88px)}
/* Reserve form: compact (default) · ?form=big restores the full-width version */
.ip:not(.fbig) #reserve .bwrap{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(32px,5vw,110px);align-items:center}
.ip:not(.fbig) #reserve h2.big{font-size:clamp(36px,4.2vw,88px)}
.ip:not(.fbig) #reserve p.lead{margin-bottom:0}
.ip:not(.fbig) .rform{max-width:620px;width:100%;justify-self:end;gap:12px;margin:0;padding:clamp(22px,2vw,34px);border-radius:18px;background:#0A0A0Cb3;border:1px solid #ffffff1f;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.ip:not(.fbig) .rform label{gap:6px;font-size:11px}
.ip:not(.fbig) .rform label.w2{grid-column:auto}
.ip:not(.fbig) .rform input,.ip:not(.fbig) .rform select{height:44px;padding:0 18px;font-size:14px}
.ip:not(.fbig) .rform .sel::after{right:18px;width:7px;height:7px;margin-top:-5px}
.ip:not(.fbig) .rform .go{margin-top:6px;gap:10px 18px}
.ip:not(.fbig) .rform .go small{font-size:13px}
/* phones: same breakpoint as the homepage */
@media (max-width:760px),(pointer:coarse) and (max-height:500px){
.ip:not(.fbig) #reserve .bwrap{grid-template-columns:1fr}.ip:not(.fbig) .rform{justify-self:stretch}.ip:not(.fbig) .rform label.w2{grid-column:1/-1}
 .ip .hero{height:78svh;min-height:520px}.ip .hero h1{font-size:clamp(21px,7.4vw,30px)}.ip-join .hero h1{font-size:clamp(19px,6.4vw,26px)}.ip .crew h2{font-size:clamp(22px,6.6vw,34px)}.ip .hero .ptab{display:none}
 .sec .hd,.wallhd,.story,.jwrap{grid-template-columns:1fr}.sec .side{padding-top:20px}
 .story .l,.jwrap .c{position:relative;top:0}.jwrap .c{max-width:62%}
 html:not(.chold) .ip .chs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));overflow:visible;margin-inline:0;padding-inline:0;column-gap:14px}.ip .c{flex:none}
 .pgrid,.ip .wall{grid-template-columns:repeat(2,minmax(0,1fr))}
 .two,.jtiles{grid-template-columns:1fr}.jtiles .c .im{aspect-ratio:16/10}
 .fmts{grid-template-columns:1fr 1fr;row-gap:40px}.fmts>div{padding:0 14px}.fmts>div:nth-child(odd){padding-left:0;border-left:0}
 .after{grid-template-columns:1fr}
 .rform{grid-template-columns:1fr}
 .wslot{width:34vw;margin:90px auto 100px}.wslot .ring{width:200%}.ip .hero h1+.cta{margin-top:22px}
 .cocd{flex-direction:column;align-items:flex-start}
 .reel figure{flex-basis:62%}
}
/* ======== FX layer (12/16 “wow” pass) · rejected 12/16 · ?fx=on ======== */
/* hero: photo settles in, headline lines rise out of a mask, photo drifts on scroll */
@keyframes kbz{from{transform:scale(1.22)}to{transform:scale(1.04)}}
@keyframes lnUp{from{clip-path:inset(-20% -5% 100% -5%);transform:translateY(55%)}to{clip-path:inset(-20% -5% -20% -5%);transform:none}}
.fx .hero .slide .ph{animation:kbz 2.8s cubic-bezier(.16,.8,.2,1) both;transition:none}
.fx .hero h1.d{animation:none}
.fx .hero h1 span{animation:lnUp 1.15s cubic-bezier(.16,.8,.2,1) both .35s}
.fx .hero h1 span+span{animation-delay:.5s}
.fx .hero .cnt .over{animation-delay:.15s}.fx .hero .cnt .sub{animation-delay:.75s}.fx .hero .cnt .cta{animation-delay:.9s}
/* section headlines wipe up out of a mask (same reveal trigger as the homepage) */
.fx .sec h2.d.rv,.fx .pband h2.d.rv,.fx .crew h2.d.rv,.fx .wallhd h2.d.rv,.fx .cocd h2.d.rv{opacity:1;clip-path:inset(-10% -5% 100% -5%);transform:translateY(.45em);transition:clip-path 1.1s cubic-bezier(.16,.8,.2,1),transform 1.1s cubic-bezier(.16,.8,.2,1)}
.fx .sec h2.d.rv.in,.fx .pband h2.d.rv.in,.fx .crew h2.d.rv.in,.fx .wallhd h2.d.rv.in,.fx .cocd h2.d.rv.in{clip-path:inset(-10% -5% -25% -5%);transform:none}
/* marquee: outlined display type, speeds up with scroll */
.mq{display:none}
body:not(.tick) #conduct{padding-top:0}
.fx.tick .mq{display:block;overflow:hidden;padding:clamp(26px,3vw,60px) 0;border-block:1px solid #ffffff14;background:var(--ink);user-select:none}
.mq .mqt{display:flex;width:max-content;will-change:transform}
.mq span{font:900 clamp(54px,8.4vw,190px)/1 var(--f-d);text-transform:uppercase;white-space:nowrap;padding-right:.35em;color:transparent;-webkit-text-stroke:1.5px #ffffff55}
.mq span:nth-child(odd) em{color:var(--cyan);-webkit-text-stroke:0}
.mq em{font-style:normal}
.mq i{display:inline-block;width:.42em;height:.42em;margin:0 .32em;border-radius:50%;background:var(--blue);vertical-align:middle;-webkit-text-stroke:0}
/* pinned horizontal scene (the homepage Who We Are mechanic) */
.hs .pin{position:relative}
.hs .win{overflow-x:auto;scrollbar-width:none}.hs .win::-webkit-scrollbar{display:none}
.hs .hprog{display:none}
.fx .hs{position:relative;background:var(--char)}
.fx .hs .pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;overflow:hidden;padding-top:60px}
.fx .hs .win{overflow:visible}
.fx .hs .reel{margin:0;padding:0 var(--pad);overflow:visible;scroll-snap-type:none;width:max-content;will-change:transform}
.fx .hs .reel figure{flex:0 0 calc(min(66vh,680px)*439/674)}
.fx .hs .reel .fm{transition:transform 1.2s var(--ease)}
.fx .hs .reel figure:hover .fm{transform:scale(1.02)}
.fx .hs .hprog{display:block;margin:clamp(24px,3vh,40px) var(--pad) 0}
.fx .hs .fcap{font-size:clamp(15px,1.2vw,24px)}
/* About: Our Story letter lights up word by word as you scroll */
.fx .letter .w{opacity:.16;transition:opacity .35s ease}
.fx .letter .w.on{opacity:1}
/* About: team as a typographic roster (no headshots yet) · ?team=cards = headshot cards */
.roster{display:none}
.fx:not(.tcards) .pgrid{display:none!important}
.fx:not(.tcards) .roster:not([hidden]){display:block}
.roster{margin-top:clamp(20px,2vw,40px);border-bottom:1px solid #ffffff26}
.rr{position:relative;isolation:isolate;display:grid;grid-template-columns:clamp(44px,4.4vw,90px) minmax(0,1fr) auto;align-items:center;gap:16px;padding:clamp(14px,1.3vw,26px) clamp(10px,1vw,20px);border-top:1px solid #ffffff26;overflow:hidden}
.rr::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,var(--blue),var(--cyan));transform:scaleY(0);transform-origin:50% 100%;transition:transform .55s cubic-bezier(.16,.8,.2,1)}
.rr:hover::before{transform:none}
.rr .ri{font:ultra-condensed 700 clamp(12px,.9vw,16px) var(--f-c);letter-spacing:.14em;color:var(--cyan);transition:color .3s}
.rr .rn{font:900 clamp(26px,3.5vw,76px)/1 var(--f-d);text-transform:uppercase;transition:transform .55s cubic-bezier(.16,.8,.2,1)}
.rr .rt{font:ultra-condensed 700 clamp(12px,.95vw,17px)/1.2 var(--f-c);letter-spacing:.12em;text-transform:uppercase;text-align:right;opacity:.85}
.rr:hover .rn{transform:translateX(clamp(8px,1vw,22px))}
.rr:hover .ri{color:#fff}
/* Learn: break formats stack up as you scroll · Join: the step in view lights up */
.stack{display:none}
.fx .fmts{display:none}
.fx .stack{display:block;margin-top:30px}
.sk{position:sticky;top:calc(96px + var(--i)*18px);display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:clamp(24px,5vw,110px);min-height:clamp(240px,40vh,420px);margin-bottom:clamp(20px,4vh,46px);padding:clamp(26px,4vw,80px);border-radius:24px;border:1px solid #ffffff1c;background:radial-gradient(120% 140% at 100% 0%,#0182FD40 0%,#0182FD00 55%),linear-gradient(160deg,#18181d,#0c0c0f);box-shadow:0 -24px 70px #000a;transform-origin:50% 0;will-change:transform}
.sk::after{content:"";position:absolute;inset:14px;border:2px solid var(--blue);border-radius:14px;opacity:.55;pointer-events:none}
.sk .n{font:700 clamp(110px,14vw,300px)/.8 var(--f-b);letter-spacing:-.05em;color:transparent;-webkit-text-stroke:2px var(--cyan)}
.sk h3{font:900 clamp(24px,3vw,62px)/1 var(--f-d);text-transform:uppercase;margin:0 0 18px}
.sk p{margin:0;max-width:520px;font-size:var(--bl);font-weight:300;line-height:1.55;opacity:.9}
.fx .jsteps li{opacity:.26;position:relative;padding-top:clamp(28px,5vh,58px);padding-bottom:clamp(28px,5vh,58px);padding-left:22px;transition:opacity .45s ease}
.fx .jsteps li::after{content:"";position:absolute;left:0;top:18%;bottom:18%;width:3px;border-radius:3px;background:var(--cyan);transform:scaleY(0);transition:transform .45s cubic-bezier(.16,.8,.2,1)}
.fx .jsteps li.act{opacity:1}
.fx .jsteps li.act::after{transform:none}
.fx .jsteps li.act .n{color:var(--cyan)}
.fx .jsteps .n{transition:color .45s}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){
 .fx .hs .pin{position:relative;height:auto;padding:70px 0 40px}
 .fx .hs .win{overflow-x:auto}
 .fx .hs .reel figure{flex-basis:66vw}
 .rr{grid-template-columns:34px minmax(0,1fr);row-gap:6px}.rr .rt{grid-column:2;text-align:left}
 .sk{grid-template-columns:1fr;gap:10px;top:calc(76px + var(--i)*12px);min-height:0}
 .sk .n{font-size:clamp(84px,26vw,130px)}
}
@media (prefers-reduced-motion:reduce){.fx .letter .w{opacity:1}.fx .jsteps li{opacity:1}.fx .hs .pin{position:relative;height:auto}.fx .hs .win{overflow-x:auto}.sk{position:relative;top:auto}}
'''

JS = r'''<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
if(/[?&]pages=v1/.test(location.search)&&!/-v1\.html/.test(location.pathname))location.replace(location.pathname.replace(/([^/]*?)(\.html)?$/,(m,a)=>(a||'index')+'-v1.html'));
if(/[?&]type=big/.test(location.search))document.body.classList.add('tbig');if(/[?&]form=big/.test(location.search))document.body.classList.add('fbig');
const nav=$('nav.top');addEventListener('scroll',()=>nav.classList.toggle('solid',scrollY>60),{passive:true});nav.classList.toggle('solid',scrollY>60);
(()=>{const b=$('#burger'),m=$('#mnav');if(!b)return;const set=on=>{document.body.classList.toggle('mopen',on);document.body.classList.toggle('lock',on);b.setAttribute('aria-expanded',on);m.setAttribute('aria-hidden',!on)};b.onclick=()=>set(!document.body.classList.contains('mopen'));m.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});addEventListener('keydown',e=>{if(e.key==='Escape')set(false)})})();
(()=>{const s=$('#soon');let t;document.addEventListener('click',e=>{const a=e.target.closest('[data-soon]');if(!a)return;e.preventDefault();s.textContent=(a.dataset.soon||'Page to come')+' · prototype';s.classList.add('on');clearTimeout(t);t=setTimeout(()=>s.classList.remove('on'),1800)})})();
/* reveal: same classes the homepage reveals */
(()=>{const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');(x.target._t||[]).forEach(t=>t.classList.add('in'));io.unobserve(x.target)}}),{threshold:.12});$$('.rv,.c,.card,.hit,.stats').forEach(el=>{if(el.matches('h2.d')){const p=el.parentNode;(p._t=p._t||[]).push(el);io.observe(p)}else io.observe(el)})})();/* masked headlines are watched through their parent: a fully clipped element never reports as on screen */
/* stats count up, as on the homepage */
(()=>{const st=$('.stats');if(!st)return;new IntersectionObserver((es,o)=>es.forEach(x=>{if(!x.isIntersecting)return;o.disconnect();$$('.stat .n[data-v]').forEach(n=>{const v=+n.dataset.v,s=n.dataset.s||'',dec=String(v).includes('.')?1:0,t0=performance.now();const f=t=>{const k=Math.min(1,(t-t0)/1400),e=1-Math.pow(1-k,3);n.textContent=(v*e).toFixed(dec)+s;if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)})}),{threshold:.4}).observe(st)})();
/* hover (touch: on screen) plays the clip: channel tiles use .vplay, hit cards use .play (homepage classes) */
(()=>{const touch=matchMedia('(hover:none)').matches;$$('[data-v]').forEach(c=>{const v=c.querySelector('video');if(!v)return;const cls=c.classList.contains('hit')?'play':'vplay';const on=()=>{if(!v.src)v.src=c.dataset.v;v.play().then(()=>c.classList.add(cls)).catch(()=>{})},off=()=>{c.classList.remove(cls);v.pause()};
 if(touch){new IntersectionObserver(es=>es.forEach(x=>x.intersectionRatio>.6?on():off()),{threshold:[0,.6]}).observe(c)}else{c.addEventListener('mouseenter',on);c.addEventListener('mouseleave',off)}})})();
/* ======== FX layer · ?fx=off = v2.1 · ?team=cards = headshot cards ======== */
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches,PH=()=>matchMedia('(max-width:760px),(pointer:coarse) and (max-height:500px)').matches;
if(/[?&]fx=on/.test(location.search))document.body.classList.add('fx');/* 12/16: FX pass rejected (“feels super Claude”), kept as an option */
if(/[?&]team=cards/.test(location.search))document.body.classList.add('tcards');if(/[?&]ticker=on/.test(location.search))document.body.classList.add('tick');
const FX=document.body.classList.contains('fx');
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
if(FX&&!RM){
 /* hero drifts slower than the page and the copy lifts away */
 (()=>{const par=$('.hero .par'),cnt=$('.hero .cnt');if(!par)return;const f=()=>{const y=scrollY,h=innerHeight;if(y>h*1.2)return;par.style.transform=`translate3d(0,${y*.32}px,0)`;cnt.style.transform=`translate3d(0,${-y*.12}px,0)`;cnt.style.opacity=1-cl(y/(h*.75))};addEventListener('scroll',()=>requestAnimationFrame(f),{passive:true});f()})();
 /* marquees: drift left, faster while scrolling */
 (()=>{const ms=$$('.mq .mqt');if(!ms.length||!document.body.classList.contains('tick'))return;let ly=scrollY,v=0;const st=ms.map(()=>({x:0,on:false}));
  ms.forEach((m,i)=>new IntersectionObserver(es=>st[i].on=es[0].isIntersecting).observe(m.parentNode));
  const t=()=>{const d=scrollY-ly;ly=scrollY;v=v*.9+Math.min(60,Math.abs(d))*.1;ms.forEach((m,i)=>{if(!st[i].on)return;const w=m.scrollWidth/2;st[i].x-=(.55+v*.9)*(i%2?-1:1);if(st[i].x<-w)st[i].x+=w;if(st[i].x>0)st[i].x-=w;m.style.transform=`translate3d(${st[i].x}px,0,0)`});requestAnimationFrame(t)};requestAnimationFrame(t)})();
 /* pinned horizontal reel */
 $$('.hs').forEach(sec=>{const tr=sec.querySelector('.reel'),bar=sec.querySelector('.hprog b');let dist=0;
  const size=()=>{if(PH()){sec.style.height='';tr.style.transform='';return}dist=Math.max(0,tr.scrollWidth-innerWidth);sec.style.height=(innerHeight+dist+innerHeight*.25)+'px';move()};
  const move=()=>{if(PH()){const w=sec.querySelector('.win'),m=w.scrollWidth-w.clientWidth;bar.style.transform=`scaleX(${Math.max(.04,m>0?w.scrollLeft/m:1)})`;return}const r=sec.getBoundingClientRect(),k=cl(-r.top/Math.max(1,sec.offsetHeight-innerHeight));tr.style.transform=`translate3d(${-k*dist}px,0,0)`;bar.style.transform=`scaleX(${Math.max(.04,k)})`};
  addEventListener('scroll',()=>requestAnimationFrame(move),{passive:true});addEventListener('resize',size);addEventListener('load',size);size();sec.querySelector('.win').addEventListener('scroll',()=>requestAnimationFrame(move),{passive:true});
  sec.querySelectorAll('figure.rv').forEach(f=>f.classList.add('in'))});
 /* Our Story letter: words light up as it scrolls through */
 (()=>{const L=$('.letter');if(!L)return;L.querySelectorAll('p').forEach(p=>{const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w))f.append(w);else{const s=document.createElement('span');s.className='w';s.textContent=w;f.append(s)}});c.replaceWith(f)}else walk(c)})};walk(p)});
  const ws=[...L.querySelectorAll('.w')];let last=-1;const f=()=>{const r=L.getBoundingClientRect(),k=cl((innerHeight*.82-r.top)/(r.height+innerHeight*.1)),n=Math.round(k*ws.length);if(n===last)return;last=n;ws.forEach((w,i)=>w.classList.toggle('on',i<n))};addEventListener('scroll',()=>requestAnimationFrame(f),{passive:true});f()})();
 /* Learn: each format card eases back as the next one stacks over it */
 (()=>{const cs=$$('.sk');if(!cs.length)return;const f=()=>{cs.forEach((c,i)=>{const nx=cs[i+1];if(!nx){c.style.transform='';c.style.filter='';return}const a=c.getBoundingClientRect(),b=nx.getBoundingClientRect(),k=cl(1-(b.top-a.top)/a.height);c.style.transform=`scale(${1-k*.06})`;c.style.filter=`brightness(${1-k*.45})`})};addEventListener('scroll',()=>requestAnimationFrame(f),{passive:true});f()})();
}
/* Join: the step nearest the middle of the screen lights up */
if(FX){const li=$$('.jsteps li');if(li.length){const f=()=>{let b=null,bd=1e9;li.forEach(l=>{const r=l.getBoundingClientRect(),d=Math.abs(r.top+r.height/2-innerHeight*.5);if(d<bd){bd=d;b=l}});li.forEach(l=>l.classList.toggle('act',l===b))};addEventListener('scroll',()=>requestAnimationFrame(f),{passive:true});f()}}
</script>'''

HDCSS = r'''
/* 12/16 Liz: "repeating headers from the home page feel dated". Tried C as default 12/16, Liz reverted: default = original homepage-style headers. Options kept: ?hd=a broadcast, ?hd=b editorial, ?hd=c mixed. Footer left as is (shared with the homepage). */
:is(.hda,.hdb,.hdc) .eye b::before,:is(.hda,.hdb,.hdc) .eye b::after{background:none;width:auto;height:auto}
.hda .eye b{background:var(--lime);color:#0A0A0C;padding:6px 10px 5px;border-radius:2px;font:ultra-condensed 700 13px/1 var(--f-c);letter-spacing:.16em}
.hda .eye b::before,.hda .eye b::after{display:none}
.hda .d:not(#footer .d){font-stretch:50%;font-weight:900;letter-spacing:0;line-height:.88}
.hdb .eye b{color:#ffffffa6;font:ultra-condensed 600 13px var(--f-c);letter-spacing:.2em;gap:14px}
.hdb .eye b::before{content:"";display:block;width:32px;height:1px;background:currentColor}.hdb .eye b::after{display:none}
.hdb .d:not(#footer .d){font-family:var(--f-b);font-weight:600;text-transform:none;letter-spacing:-.04em;line-height:1.02}
.hdb .d:not(#footer .d) .cy,.hdb .hero h1 span+span{color:#ffffff6b}
.hdc .eye b{color:#fff;font:ultra-condensed 700 13px var(--f-c);letter-spacing:.2em;gap:10px}
.hdc .eye b::before{content:"";display:block;width:8px;height:8px;border-radius:50%;background:var(--lime);box-shadow:0 0 12px var(--lime)}.hdc .eye b::after{display:none}
.hdc .d:not(#footer .d){font-family:var(--f-b);font-weight:600;text-transform:none;letter-spacing:-.035em;line-height:1}
.hdc .d:not(#footer .d) .cy,.hdc .hero h1.d span+span{display:inline-block;font-family:var(--f-d);font-stretch:50%;font-weight:900;text-transform:uppercase;letter-spacing:0;font-size:1.22em;line-height:.9}
'''
HXCSS = r'''
/* HERO OPTIONS round 2 (12/16, Liz: "more cool but not abstract"). Real Swish material only.
   12/17 Liz: D = DEFAULT on Watch only; A (rounded split panel) = DEFAULT on every other inner page. ?hero=old = original homepage-style hero.
   ?hero=d stream wall (real channel clips) . ?hero=e the pull (real hit cards from the homepage) . ?hero=f card wall */
body:not(.hrd) .hxd,body:not(.hre) .hxe,body:not(.hrf) .hxf{display:none!important}
.hrd .hero,.hre .hero,.hrf .hero{background:var(--ink)}/* 12/17 Liz "watch live head needs to be the lighter black": Watch header to --char like About. ?hbg=ink = darker */body.hrd:not(.hbgink) .hero,body.hrd:not(.hbgink) nav.top:not(.solid){background:var(--char)}
.hrd .hero .par,.hre .hero .par,.hrf .hero .par,.hrd .hero .wash,.hre .hero .wash,.hrf .hero .wash,.hrd .hero svg.border,.hre .hero svg.border,.hrf .hero svg.border,.hrd .hero .kick,.hre .hero .kick,.hrf .hero .kick,.hrd .hero .sh,.hre .hero .sh{display:none}
.hrd .hero h1 span:last-child,.hre .hero h1 span:last-child,.hrf .hero h1 span:last-child{padding-left:0}
.hrd .hero h1 span:last-child::before,.hre .hero h1 span:last-child::before,.hrf .hero h1 span:last-child::before{display:none}
.hrd .hero h1,.hre .hero h1{font-size:clamp(30px,3.2vw,72px)}.ip-join.hrd .hero h1,.ip-join.hre .hero h1{font-size:clamp(28px,3vw,64px)}
.hrd .hero .cnt,.hre .hero .cnt{right:58%;bottom:auto;top:52%;transform:translateY(-40%)!important;opacity:1!important}
/* D stream wall */
.hrd .hero{height:86vh;min-height:620px}
.hxd{position:absolute;top:96px;bottom:5%;right:calc(var(--pad) - 1vw);width:48%}.hrd .hero .cnt,.hre .hero .cnt{z-index:5}
.hxd::before{content:"";position:absolute;inset:10% 0 0 10%;background:radial-gradient(closest-side,#0182fd55,#0182fd00);filter:blur(20px)}
.hxd .row{position:absolute;inset:0}
.hxd figure{position:absolute;left:50%;top:50%;margin:0;aspect-ratio:9/16;height:var(--h);z-index:var(--z);border-radius:16px;overflow:hidden;background:#111;box-shadow:0 0 0 1px #ffffff1f,0 24px 60px -20px #000;transform:translate(-50%,-50%) translateX(calc(var(--o)*7.2vw)) translateY(var(--y)) rotate(calc(var(--o)*6deg));animation:hxUp 1.1s calc(var(--i)*.12s + .2s) cubic-bezier(.16,.8,.2,1) both,hxBob 7s calc(var(--i)*-1.3s) ease-in-out infinite}
.hxd figure.big{box-shadow:0 0 0 2px var(--blue),0 0 60px #0182fd88}
.hxd video,.hxd img{width:100%;height:100%;object-fit:cover;display:block}
.hxd figcaption{position:absolute;left:0;right:0;bottom:0;padding:28px 10px 10px;background:linear-gradient(#0000,#000c);font:900 clamp(9px,.62vw,12px)/1.25 var(--f-d);letter-spacing:.06em;text-transform:uppercase}
.hxd figcaption em{display:block;font:600 clamp(8px,.5vw,10px) var(--f-b);letter-spacing:.14em;color:var(--cyan);font-style:normal;margin-top:3px}
@keyframes hxUp{from{opacity:0;translate:0 60px}to{opacity:1;translate:0 0}}
@keyframes hxBob{0%,100%{margin-top:0}50%{margin-top:-14px}}
/* E the pull */
.hre .hero{height:86vh;min-height:620px}
.hxe{position:absolute;top:96px;bottom:4%;right:var(--pad);width:46%;perspective:1400px}
.hxe::before{content:"";position:absolute;inset:0;background:radial-gradient(closest-side,#0182fd66,#0182fd00 70%)}
.hxe .hxstk{position:absolute;left:50%;top:47%;height:82%;aspect-ratio:640/891;translate:-50% -50%}
.hxe .hxbk{position:absolute;inset:0;border-radius:12px;background-size:cover;filter:brightness(.45);box-shadow:0 30px 60px -20px #000}
.hxe .hxbk.l{transform:rotate(-11deg) translate(-26%,4%)}.hxe .hxbk.r{transform:rotate(10deg) translate(26%,5%)}
.hxe .card{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .25s ease-out;animation:hxIn 1.2s .2s cubic-bezier(.16,.8,.2,1) both}
.hxe .card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:12px;opacity:0;transform:translateX(-6%) rotateY(-28deg) scale(.94);transition:transform .7s cubic-bezier(.5,0,.2,1),opacity .5s;box-shadow:0 0 0 1px #ffffff26,0 40px 90px -20px #000,0 0 80px #0182fd55}
.hxe .card img.on{opacity:1;transform:none;transition:transform .8s .15s cubic-bezier(.2,.8,.3,1),opacity .5s .15s}
.hxe .foil{position:absolute;inset:0;border-radius:12px;pointer-events:none;background:radial-gradient(circle at var(--mx,30%) var(--my,20%),#ffffffaa,#ffffff00 38%),linear-gradient(115deg,#0000 30%,#02f0f840 45%,#c4f50040 52%,#0182fd40 60%,#0000 75%);background-size:100% 100%,240% 240%;background-position:0 0,var(--mx,30%) var(--my,20%);mix-blend-mode:overlay;transform:translateZ(1px)}
.hxe .lbl{position:absolute;left:0;right:0;top:calc(100% + 64px);text-align:center;font:900 clamp(10px,.75vw,14px)/1.3 var(--f-d);letter-spacing:.08em;text-transform:uppercase}
.hxe .lbl em{display:block;font:600 clamp(9px,.62vw,12px) var(--f-b);letter-spacing:.12em;color:var(--cyan);font-style:normal;margin-top:4px}
@keyframes hxIn{from{opacity:0;transform:translateY(80px) rotateX(30deg) rotateY(-25deg)}}
/* F card wall */
.hrf .hero{height:86vh;min-height:620px;overflow:hidden}
.hxf{position:absolute;inset:-20% -10% -20% 28%;transform:rotate(-9deg);display:flex;gap:18px;justify-content:flex-end}
.hxf .col{flex:0 0 auto;width:clamp(120px,10.5vw,200px);display:flex;flex-direction:column;gap:18px;animation:hxCol var(--d) linear infinite;animation-direction:var(--dir)}
.hxf img{width:100%;aspect-ratio:640/891;object-fit:cover;border-radius:10px;display:block;box-shadow:0 0 0 1px #ffffff1a}
@keyframes hxCol{to{transform:translateY(-50%)}}
.hrf .hero .sh{display:block;z-index:1;background:linear-gradient(90deg,var(--ink) 0%,var(--ink) 30%,#0A0A0Cd0 48%,#0A0A0C30 75%,#0A0A0C80 100%),linear-gradient(0deg,var(--ink),#0A0A0C00 30%)}
.hrf .hero .cnt{z-index:2;right:45%}
.hrf .hero h1{font-size:clamp(30px,4vw,88px)}
@media (max-width:760px){
 .hrd .hero,.hre .hero{height:auto;min-height:0;padding:84px var(--pad) 40px;display:flex;flex-direction:column}
 .hrd .hero .cnt,.hre .hero .cnt{position:relative;left:auto;right:auto;top:auto;bottom:auto;transform:none!important}
 .hxd,.hxe{position:relative;top:auto;bottom:auto;right:auto;width:auto;order:-1;margin:0 calc(var(--pad)*-1) 26px}
 .hxd{height:40svh}.hxd figure{transform:translate(-50%,-50%) translateX(calc(var(--o)*21vw)) translateY(var(--y)) rotate(calc(var(--o)*6deg))}
 .hxe{height:44svh;margin-bottom:56px}
 .hrf .hero{height:80svh}.hxf{inset:-30% -30% -30% -10%;opacity:.55}
 .hrf .hero .cnt{right:var(--pad)}
}
@media (prefers-reduced-motion:reduce){.hxd figure,.hxf .col,.hxe .card{animation:none}}
'''
HXM = '<div class="hx hxd" aria-hidden="true"><div class="row"><figure style="--i:0;--o:-2;--z:1;--h:56%;--y:6%"><video muted loop playsinline preload="none" poster="assets/ch/breaks.jpg" data-src="assets/ch/breaks.mp4"></video><figcaption>Swish Breaks<em>Whatnot</em></figcaption></figure><figure style="--i:1;--o:-1;--z:2;--h:70%;--y:2%"><video muted loop playsinline preload="none" poster="assets/ch/poke.jpg" data-src="assets/ch/poke.mp4"></video><figcaption>Swish Poke<em>Whatnot</em></figcaption></figure><figure style="--i:2;--o:0;--z:3;--h:88%;--y:0%" class=big><video muted loop playsinline preload="none" poster="assets/ch/smash.jpg" data-src="assets/ch/smash.mp4"></video><figcaption>Swish Smash<em>Whatnot</em></figcaption></figure><figure style="--i:3;--o:1;--z:2;--h:70%;--y:2%"><video muted loop playsinline preload="none" poster="assets/ch/bats.jpg" data-src="assets/ch/bats.mp4"></video><figcaption>Swish Bats<em>Fanatics Live</em></figcaption></figure><figure style="--i:4;--o:2;--z:1;--h:56%;--y:6%"><video muted loop playsinline preload="none" poster="assets/ch/rips.jpg" data-src="assets/ch/rips.mp4"></video><figcaption>Swish Rips<em>TikTok</em></figcaption></figure></div></div><div class="hx hxe" aria-hidden="true"><div class="hxstk"><div class="hxbk l" style="background-image:url(assets/cards/giannis.jpg)"></div><div class="hxbk r" style="background-image:url(assets/cards/haliburton.jpg)"></div><div class="card"><img src="assets/cards/curry.jpg" alt="" data-l="Stephen Curry" class=on><img src="assets/cards/giannis.jpg" alt="" data-l="Giannis Antetokounmpo"><img src="assets/cards/bronny.jpg" alt="" data-l="Bronny James"><img src="assets/cards/kareem.jpg" alt="" data-l="Kareem Abdul-Jabbar"><img src="assets/cards/cade.jpg" alt="" data-l="Cade Cunningham"><img src="assets/cards/haliburton.jpg" alt="" data-l="Tyrese Haliburton"><img src="assets/cards/reaves.jpg" alt="" data-l="Austin Reaves"><i class="foil"></i></div><div class="lbl">Stephen Curry</div></div></div><div class="hx hxf" aria-hidden="true"><div class="col" style="--d:38s;--dir:reverse"><img src="assets/cards/curry.jpg" alt="" loading="lazy"><img src="assets/cards/giannis.jpg" alt="" loading="lazy"><img src="assets/cards/bronny.jpg" alt="" loading="lazy"><img src="assets/cards/kareem.jpg" alt="" loading="lazy"><img src="assets/cards/cade.jpg" alt="" loading="lazy"><img src="assets/cards/curry.jpg" alt="" loading="lazy"><img src="assets/cards/giannis.jpg" alt="" loading="lazy"><img src="assets/cards/bronny.jpg" alt="" loading="lazy"><img src="assets/cards/kareem.jpg" alt="" loading="lazy"><img src="assets/cards/cade.jpg" alt="" loading="lazy"></div><div class="col" style="--d:45s;--dir:normal"><img src="assets/cards/kareem.jpg" alt="" loading="lazy"><img src="assets/cards/cade.jpg" alt="" loading="lazy"><img src="assets/cards/haliburton.jpg" alt="" loading="lazy"><img src="assets/cards/reaves.jpg" alt="" loading="lazy"><img src="assets/hits/card-kobe.jpg" alt="" loading="lazy"><img src="assets/cards/kareem.jpg" alt="" loading="lazy"><img src="assets/cards/cade.jpg" alt="" loading="lazy"><img src="assets/cards/haliburton.jpg" alt="" loading="lazy"><img src="assets/cards/reaves.jpg" alt="" loading="lazy"><img src="assets/hits/card-kobe.jpg" alt="" loading="lazy"></div><div class="col" style="--d:52s;--dir:reverse"><img src="assets/cards/reaves.jpg" alt="" loading="lazy"><img src="assets/hits/card-kobe.jpg" alt="" loading="lazy"><img src="assets/hits/card-wemby.jpg" alt="" loading="lazy"><img src="assets/hits/card-flagg.jpg" alt="" loading="lazy"><img src="assets/hits/card-sga.jpg" alt="" loading="lazy"><img src="assets/cards/reaves.jpg" alt="" loading="lazy"><img src="assets/hits/card-kobe.jpg" alt="" loading="lazy"><img src="assets/hits/card-wemby.jpg" alt="" loading="lazy"><img src="assets/hits/card-flagg.jpg" alt="" loading="lazy"><img src="assets/hits/card-sga.jpg" alt="" loading="lazy"></div><div class="col" style="--d:59s;--dir:normal"><img src="assets/hits/card-flagg.jpg" alt="" loading="lazy"><img src="assets/hits/card-sga.jpg" alt="" loading="lazy"><img src="assets/hits/card-steph.jpg" alt="" loading="lazy"><img src="assets/hits/card-clark.jpg" alt="" loading="lazy"><img src="assets/hits/card-ae.jpg" alt="" loading="lazy"><img src="assets/hits/card-flagg.jpg" alt="" loading="lazy"><img src="assets/hits/card-sga.jpg" alt="" loading="lazy"><img src="assets/hits/card-steph.jpg" alt="" loading="lazy"><img src="assets/hits/card-clark.jpg" alt="" loading="lazy"><img src="assets/hits/card-ae.jpg" alt="" loading="lazy"></div><div class="col" style="--d:66s;--dir:reverse"><img src="assets/hits/card-clark.jpg" alt="" loading="lazy"><img src="assets/hits/card-ae.jpg" alt="" loading="lazy"><img src="assets/hits/card-leclerc.jpg" alt="" loading="lazy"><img src="assets/hits/card-elly.jpg" alt="" loading="lazy"><img src="assets/hits/card-brunson.jpg" alt="" loading="lazy"><img src="assets/hits/card-clark.jpg" alt="" loading="lazy"><img src="assets/hits/card-ae.jpg" alt="" loading="lazy"><img src="assets/hits/card-leclerc.jpg" alt="" loading="lazy"><img src="assets/hits/card-elly.jpg" alt="" loading="lazy"><img src="assets/hits/card-brunson.jpg" alt="" loading="lazy"></div><div class="col" style="--d:73s;--dir:normal"><img src="assets/hits/card-elly.jpg" alt="" loading="lazy"><img src="assets/hits/card-brunson.jpg" alt="" loading="lazy"><img src="assets/cards/curry.jpg" alt="" loading="lazy"><img src="assets/cards/giannis.jpg" alt="" loading="lazy"><img src="assets/cards/bronny.jpg" alt="" loading="lazy"><img src="assets/hits/card-elly.jpg" alt="" loading="lazy"><img src="assets/hits/card-brunson.jpg" alt="" loading="lazy"><img src="assets/cards/curry.jpg" alt="" loading="lazy"><img src="assets/cards/giannis.jpg" alt="" loading="lazy"><img src="assets/cards/bronny.jpg" alt="" loading="lazy"></div></div>'
HXJS = "<script>(()=>{const B=document.body,RM=matchMedia('(prefers-reduced-motion:reduce)').matches;\nif(B.classList.contains('hrd'))document.querySelectorAll('.hxd video').forEach(v=>{v.src=v.dataset.src;if(!RM)v.play().catch(()=>{})});\nif(B.classList.contains('hre')){const h=document.querySelector('.hero'),c=document.querySelector('.hxe .card'),im=[...c.querySelectorAll('img')],l=document.querySelector('.hxe .lbl');let i=0;\n if(!RM){h.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;c.style.setProperty('--ry',((x-.5)*22).toFixed(1)+'deg');c.style.setProperty('--rx',((.5-y)*16).toFixed(1)+'deg');c.style.setProperty('--mx',(x*100).toFixed(0)+'%');c.style.setProperty('--my',(y*100).toFixed(0)+'%')});h.addEventListener('pointerleave',()=>{c.style.setProperty('--rx','0deg');c.style.setProperty('--ry','0deg')});\n setInterval(()=>{im[i].classList.remove('on');i=(i+1)%im.length;im[i].classList.add('on');setTimeout(()=>{l.textContent=im[i].dataset.l},450)},3400)}}})()</script>"
HRCSS = r'''
/* HERO OPTIONS for review (12/16, Liz: inner heroes should not repeat the homepage hero). Default unchanged.
   ?hero=a split panel . ?hero=b short editorial banner . ?hero=c angled slice. Same copy, layout only. */
.hra .hero svg.border,.hrb .hero svg.border,.hrc .hero svg.border,.hra .hero .kick,.hrb .hero .kick,.hrc .hero .kick,.hra .hero .wash,.hrc .hero .wash{display:none}
.hra .hero h1 span:last-child,.hrb .hero h1 span:last-child,.hrc .hero h1 span:last-child{padding-left:0}
.hra .hero h1 span:last-child::before,.hrb .hero h1 span:last-child::before,.hrc .hero h1 span:last-child::before{display:none}
.hra .hero .par,.hrc .hero .par{transform:none!important}
/* A split panel */
.hra .hero{height:74vh;min-height:560px;background:var(--ink)}/* 12/17 Liz: header back to the lighter black (--char, same as the sections). ?hbg=ink = darker */body.hra:not(.hbgink) .hero{background:var(--char)}body.hra:not(.hbgink) nav.top:not(.solid){background:var(--char)}body.hra:not(.hbgink) .ahn{background:var(--char)}body.hra:not(.hbgink) .ahn::before,body.hra:not(.hbgink) .ahn::after{background:radial-gradient(circle at 0 100%,#0000 calc(var(--R) - .5px),var(--char) var(--R))}
.hra .hero .par{inset:100px var(--pad) 48px 54%;border-radius:22px;overflow:hidden;box-shadow:0 0 0 1px #ffffff14,0 30px 90px -30px #0182fd80;animation:hrIn 1.2s cubic-bezier(.16,.8,.2,1) both}
.hra .hero .sh{display:none}
.hra .hero h1{font-size:clamp(30px,3.6vw,80px)}.ip-join.hra .hero h1{font-size:clamp(28px,3vw,64px)}.hra .hero .cnt{right:50%;bottom:auto;top:50%;transform:translateY(-36%)!important;opacity:1!important}
.hra .hero::after{content:"";position:absolute;left:var(--pad);right:var(--pad);bottom:0;height:1px;background:linear-gradient(90deg,var(--blue),var(--cyan) 40%,#ffffff10)}
@keyframes hrIn{from{clip-path:inset(0 0 0 100% round 22px)}to{clip-path:inset(0 0 0 0 round 22px)}}
/* B short editorial banner */
.hrb .hero{height:58vh;min-height:460px}
.hrb .hero .ph{filter:saturate(.55) brightness(.8)}
.hrb .hero .sh{background:linear-gradient(180deg,#0A0A0C99 0%,#0A0A0C40 35%,#0A0A0Cd9 78%,var(--ink) 100%)}
.hrb .hero .wash{background:linear-gradient(90deg,#0182fd33,#0182fd00 60%);mix-blend-mode:normal}
.hrb .hero .cnt{bottom:12%;display:grid;grid-template-columns:auto 1fr;column-gap:6vw;align-items:end}
.hrb .hero .cnt .over{grid-column:1/-1}
.hrb .hero .cnt h1{grid-row:2;grid-column:1}
.hrb .hero .cnt p.sub{grid-row:2;grid-column:2;margin:0;max-width:440px;align-self:end;padding-left:24px;border-left:2px solid var(--blue)}
.hrb .hero .cnt .cta{grid-column:1/-1;margin-top:28px}
/* C angled slice */
.hrc .hero{height:76vh;min-height:580px;background:var(--ink)}
.hrc .hero .par{left:48%;clip-path:polygon(24% 0,100% 0,100% 100%,0 100%);animation:hrSl 1.3s cubic-bezier(.16,.8,.2,1) both}
.hrc .hero .sh{left:48%;background:linear-gradient(90deg,#0A0A0C 0%,#0A0A0C00 40%);clip-path:polygon(24% 0,100% 0,100% 100%,0 100%)}
.hrc .hero::after{content:"";position:absolute;top:0;bottom:0;left:48%;right:0;background:linear-gradient(180deg,var(--blue),var(--cyan));clip-path:polygon(24% 0,calc(24% + 7px) 0,7px 100%,0 100%);animation:hrSl 1.3s .1s cubic-bezier(.16,.8,.2,1) both}
.hrc .hero .cnt{right:54%;bottom:13%}.hrc .hero h1{font-size:clamp(30px,3.3vw,72px)}.ip-join.hrc .hero h1{font-size:clamp(28px,2.8vw,60px)}
@keyframes hrSl{from{transform:translateX(12%);opacity:0}to{transform:none;opacity:1}}
@media (max-width:760px){
 .hra .hero,.hrc .hero{height:auto;min-height:0;padding:84px var(--pad) 36px;display:flex;flex-direction:column}
 .hra .hero .par,.hrc .hero .par{position:relative;inset:auto;left:auto;height:34svh;order:-1;margin-bottom:26px}
 .hrc .hero .par{clip-path:polygon(0 0,100% 0,100% 82%,0 100%);margin:0 calc(var(--pad)*-1) 22px}
 .hrc .hero .sh,.hrc .hero::after{display:none}
 .hra .hero .cnt,.hrc .hero .cnt{position:relative;left:auto;right:auto;top:auto;bottom:auto;max-width:none;transform:none!important}
 .hrb .hero{height:62svh;min-height:420px}
 .hrb .hero .cnt{display:block}
 .hrb .hero .cnt p.sub{margin:14px 0 0;padding-left:14px}
}
/* 12/17 Liz: "the type is weird" (FOR orphaned). Split panel: 2nd line never breaks, headline shrinks to fit it; 1st line balances */
.hra .hero .cnt{container-type:inline-size}.hra .hero h1 span{text-wrap:balance}.hra .hero h1 span:last-child{white-space:nowrap}
.hra .hero h1.d{font-size:min(clamp(30px,3.6vw,80px),calc(100cqw / (var(--n) * .87)))}.hra.ip-join .hero h1.d{font-size:min(clamp(28px,3vw,64px),calc(100cqw / (var(--n) * .87)))}
@media (max-width:760px){.hra .hero h1.d{font-size:min(clamp(21px,7.4vw,30px),calc(100cqw / (var(--n) * .87)))}}
/* 12/17 Liz: about reel cards "look terrible" (inset blend frame breaks on light photos). New default: clean photo, caption inside, hover glow. ?reel=frame = old frame */
.ip-about:not(.rframe) .reel .fm::after{inset:0;border:1px solid #ffffff1f;border-radius:24px;mix-blend-mode:normal;transition:box-shadow .5s,border-color .5s}
.ip-about:not(.rframe) .reel figure:hover .fm::after{border-color:var(--blue);box-shadow:inset 0 0 0 2px var(--blue),inset 0 0 60px #0182fd55}
.ip-about:not(.rframe) .reel .fm img{filter:saturate(.9) brightness(.92)}
.ip-about:not(.rframe) .reel .fm::before{content:"";position:absolute;inset:45% 0 0;z-index:1;background:linear-gradient(#0000,#000d);pointer-events:none}
.reel .rcap{display:none}
.ip-about:not(.rframe) .reel .rcap{display:block;position:absolute;left:clamp(18px,1.6vw,30px);right:clamp(18px,1.6vw,30px);bottom:clamp(18px,1.6vw,30px);z-index:2;font:900 clamp(16px,1.35vw,26px)/1.05 var(--f-d);letter-spacing:.02em;text-transform:uppercase;text-wrap:balance}
.ip-about:not(.rframe) .reel .rcap i{display:block;font:700 clamp(10px,.7vw,13px)/1 var(--f-b);letter-spacing:.2em;color:var(--cyan);font-style:normal;margin-bottom:12px}
.ip-about:not(.rframe) .reel .fcap{display:none}
@media (max-width:760px){.ip-about:not(.rframe) .reel .rcap{font-size:14px;left:16px;right:16px;bottom:16px}}

/* 12/17 Liz: "can we not match the home page? New layout" for the About photo moments. Same 4 photos + captions.
   DEFAULT ?reel=index (list + big photo) . ?reel=mosaic (bento grid) . ?reel=cards (homepage reel, captions inside) . ?reel=frame (homepage reel as was) */
.ip-about .mom,.ip-about .mos{display:none}
.ip-about.rindex .mom{display:grid}.ip-about.rmosaic .mos{display:grid}
.ip-about.rindex .hs,.ip-about.rmosaic .hs{display:none}
.mom{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);column-gap:clamp(30px,5vw,100px);row-gap:clamp(30px,3vw,56px);align-items:center;position:relative}
.momhd{grid-column:1/-1;position:relative}.momhd h2{margin-top:14px}
.mom .mph{grid-column:1;grid-row:2}.mom .mix{grid-column:2;grid-row:2}
.mix{display:flex;flex-direction:column;border-top:1px solid #ffffff1f}
.mr{all:unset;cursor:pointer;display:grid;grid-template-columns:1fr auto;gap:clamp(14px,1.6vw,30px);align-items:center;padding:clamp(16px,1.4vw,26px) 0;border-bottom:1px solid #ffffff1f;position:relative;color:#ffffff73;transition:color .35s}
.mr::after{content:"";position:absolute;left:0;bottom:-1px;height:2px;width:0;background:linear-gradient(90deg,var(--blue),var(--cyan))}
.mr.on::after{width:100%;transition:width var(--mdur,5s) linear}
.mix.held .mr.on::after{transition-duration:.45s}.mr .mn{min-width:2.6em;font:700 clamp(11px,.8vw,15px)/1 var(--f-b);letter-spacing:.18em;color:var(--cyan);opacity:.6}
.mr .mt{font:900 clamp(18px,1.6vw,32px)/1.05 var(--f-d);text-transform:uppercase;letter-spacing:.01em;text-wrap:balance}
.mr .ma{width:clamp(18px,1.4vw,26px);height:clamp(18px,1.4vw,26px);opacity:0;transform:translate(-8px,8px);transition:.35s}
.mr.on,.mr:hover,.mr:focus-visible{color:#fff}.mr.on .mn{opacity:1}
.mr.on .ma,.mr:hover .ma{opacity:1;transform:none;color:var(--cyan)}
.mr:focus-visible{outline:2px solid var(--cyan);outline-offset:4px}/* 12/17 Liz: click a moment to expand details about the photo (lorem for now). ?mrd=off = no expand */.mrd{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s cubic-bezier(.16,1,.3,1)}.mrd>div{overflow:hidden;min-height:0}.mrd p{margin:0;padding:clamp(14px,1.2vw,22px) 0 0;max-width:620px;font-size:clamp(14px,1vw,18px);line-height:1.65;font-weight:300;color:#ffffffd9}.mrd small{display:inline-block;margin:12px 0 clamp(16px,1.4vw,26px);padding:4px 10px;border:1px dashed var(--lime);border-radius:99px;font:600 11px var(--f-b);letter-spacing:.08em;color:var(--lime)}.mr.open+.mrd{grid-template-rows:1fr}.mr.open .ma{transform:rotate(90deg)!important;opacity:1;color:var(--cyan)}.mrd{border-bottom:1px solid transparent}.mr.open+.mrd{border-bottom-color:#ffffff1f}html body.mrdoff .mrd{display:none}@media (prefers-reduced-motion:reduce){.mrd{transition:none}}
.mph{position:relative;aspect-ratio:16/10;max-height:min(60vh,560px);justify-self:start;width:100%;border-radius:24px;overflow:hidden;background:#000;box-shadow:0 0 0 1px #ffffff1a,0 40px 100px -30px #0182fd66}
.mph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.08);transition:opacity .7s,transform 1.4s cubic-bezier(.16,.8,.2,1)}
.mph img.on{opacity:1;transform:none}
/* mosaic */
.mos{grid-template-columns:1.25fr 1fr 1fr;grid-template-rows:repeat(2,clamp(220px,22vw,400px));gap:clamp(12px,1.2vw,22px);padding-top:0}
.mo{position:relative;margin:0;border-radius:22px;overflow:hidden;background:#000}
.mo0{grid-row:1/3}.mo3{grid-column:2/4}
.mo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s var(--ease)}
.mo::before{content:"";position:absolute;inset:40% 0 0;z-index:1;background:linear-gradient(#0000,#000d)}
.mo::after{content:"";position:absolute;inset:0;border-radius:22px;box-shadow:inset 0 0 0 1px #ffffff1f;transition:box-shadow .5s;z-index:2}
.mo:hover img{transform:scale(1.05)}.mo:hover::after{box-shadow:inset 0 0 0 2px var(--blue),inset 0 0 60px #0182fd55}
.mo figcaption{position:absolute;left:clamp(18px,1.6vw,30px);right:clamp(18px,1.6vw,30px);bottom:clamp(18px,1.6vw,28px);z-index:3;font:900 clamp(15px,1.3vw,26px)/1.05 var(--f-d);text-transform:uppercase;text-wrap:balance}
.mo figcaption i{display:block;font:700 clamp(10px,.7vw,13px)/1 var(--f-b);letter-spacing:.2em;color:var(--cyan);font-style:normal;margin-bottom:10px}
@media (max-width:760px){
 .mom{grid-template-columns:1fr;gap:22px}.mom .mph,.mom .mix{grid-column:1;grid-row:auto}.momhd{order:-2}.mom .mph{order:-1}.mph{aspect-ratio:4/3;max-height:none}
 .mr .mt{font-size:17px}.mr{padding:16px 0}
 .mos{grid-template-columns:1fr 1fr;grid-template-rows:56vw 42vw 42vw}.mo0{grid-row:auto;grid-column:1/3}.mo3{grid-column:1/3}
}
@media (prefers-reduced-motion:reduce){.mph img{transition:opacity .3s;transform:none}.mr.on::after{transition:none}}

/* 12/17 Our Story v2 (default). ?story=old = v1 */
.ip-about:not(.sold) #story{display:none}.ip-about.sold .st2{display:none}
.st2{position:relative}
.sthd{max-width:1100px}.sthd h2{font-size:clamp(34px,4.4vw,96px);line-height:.96;margin:16px 0 18px}
.chap{list-style:none;margin:clamp(50px,6vw,110px) 0 0;padding:0;position:relative}
.chap::before{content:"";position:absolute;left:calc(clamp(180px,22vw,400px) + clamp(20px,2.5vw,55px));top:10px;bottom:10px;width:1px;background:linear-gradient(var(--blue),var(--cyan) 70%,#02f0f800)}
.chap li{display:grid;grid-template-columns:clamp(180px,22vw,400px) minmax(0,1fr);column-gap:clamp(40px,5vw,110px);padding:0 0 clamp(50px,5vw,96px);position:relative}
.chap li::before{content:"";position:absolute;left:calc(clamp(180px,22vw,400px) + clamp(20px,2.5vw,55px) - 6px);top:clamp(14px,1.6vw,30px);width:13px;height:13px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 2px var(--cyan),0 0 16px var(--cyan)}
.chap .yr{font:900 clamp(44px,5vw,100px)/.85 var(--f-d);color:transparent;-webkit-text-stroke:1.5px var(--cyan);letter-spacing:-.01em;padding-right:24px}
.chap .ym svg{width:clamp(56px,5vw,96px);height:auto;display:block}body:not(.tllogo) .chap .ym svg{display:none}body:not(.yrold) .chap .yr{font:extra-condensed 800 clamp(72px,7.4vw,150px)/.8 var(--f-n);color:var(--cyan);-webkit-text-stroke:0;letter-spacing:.01em}
.chap .tx{max-width:760px}/* 12/17 Liz: Our Story laid out like her screenshot: vertical timeline (dots + labels) on the left, quote card on the right, sign-off name on its own line. ?st=h = horizontal panel */html body.stv #story2 .chap{display:block!important;background:none!important;padding:0 0 0 clamp(44px,3.4vw,62px)!important;box-shadow:none!important;border-radius:0!important;margin-top:clamp(36px,3.4vw,64px)!important;isolation:auto!important}html body.stv #story2 .chap::after{display:none!important}html body.stv #story2 .chap::before{left:9px!important;right:auto!important;top:12px!important;bottom:4px!important;width:3px!important;height:auto!important;margin:0!important;background:#0d0d0d!important;transform-origin:top!important}html body.stv #story2 .chap.anim:not(.go)::before{transform:scaleY(0)!important}
/* 12/17 Liz "still not loading the timeline right": the line grew out from its middle (origin left/center from the old horizontal rule). Now it draws top to bottom and each dot + chapter lands as the line reaches it */
html body.stv #story2 .chap.anim::before{transform-origin:50% 0!important;transition:transform 1.8s cubic-bezier(.45,0,.25,1)!important}
html body.stv #story2 .chap.anim li:nth-of-type(1)::before{transition-delay:.05s!important}html body.stv #story2 .chap.anim li:nth-of-type(1){transition-delay:.1s!important}
html body.stv #story2 .chap.anim li:nth-of-type(2)::before{transition-delay:.7s!important}html body.stv #story2 .chap.anim li:nth-of-type(2){transition-delay:.75s!important}
html body.stv #story2 .chap.anim li:nth-of-type(3)::before{transition-delay:1.15s!important}html body.stv #story2 .chap.anim li:nth-of-type(3){transition-delay:1.2s!important}html body.stv #story2 .chap.anim.go::before{transform:none!important}html body.stv #story2 .chap li{display:block!important;padding:0 0 clamp(40px,3.6vw,72px)!important;position:relative!important}html body.stv #story2 .chap li:last-child{padding-bottom:0!important}html body.stv #story2 .chap li::before{left:calc(-1 * clamp(44px,3.4vw,62px) + 2px)!important;top:1px!important;width:17px!important;height:17px!important;box-sizing:border-box;background:#0d0d0d!important;border:3px solid var(--tc,var(--cyan));box-shadow:0 0 14px var(--tc,var(--cyan))!important}html body.stv #story2 .chap .yr,html body.stv #story2 .chap li:last-child .tgh{position:static!important;display:block!important;height:auto!important;font:900 clamp(16px,1.25vw,24px)/1 var(--f-d)!important;letter-spacing:.02em!important;text-transform:uppercase;-webkit-text-stroke:0!important;color:var(--tc,var(--cyan))!important;margin:0 0 clamp(14px,1.2vw,22px)!important;padding:0!important;white-space:normal!important}html body.stv #story2 .chap .yr.ym{display:none!important}html body.stv #story2 .chap .tx{max-width:none!important}html body.stv #story2 .chap .tx p{font-size:clamp(15px,1.1vw,20px)!important;line-height:1.75!important;margin:0 0 1.3em!important}html body.stv #story2 .chap .tx p:last-child{margin-bottom:0!important}html body.stv #story2 .pq{display:block!important;margin:clamp(40px,4vw,64px) 0 0!important;padding:clamp(30px,3.4vw,62px)!important;background:var(--ink)!important;border:0!important;border-radius:clamp(20px,1.8vw,32px)!important;box-shadow:inset 0 0 0 1px #ffffff0d!important}html body.stv #story2 .pq::before{content:""!important;display:block!important;position:static!important;width:clamp(36px,3vw,54px)!important;height:3px!important;background:var(--cyan)!important;margin:0 0 clamp(26px,2.4vw,44px)!important}html body.stv #story2 .pq blockquote{max-width:none!important;font-size:clamp(20px,1.7vw,34px)!important;line-height:1.12!important;letter-spacing:.02em}html body.stv #story2 .pq figcaption{margin-top:clamp(22px,2vw,38px)!important}html body.stv #story2 .pq figcaption b{font:900 clamp(15px,1.15vw,22px)/1.1 var(--f-d)!important;letter-spacing:.03em!important;white-space:normal!important}html body.stv #story2 .pq figcaption .an{display:block;color:var(--cyan)}html body.stv #story2 .pq figcaption small{color:#fff!important;font-size:clamp(11px,.75vw,13px)!important;letter-spacing:.22em!important;margin-top:clamp(14px,1.3vw,24px)!important}@media (min-width:1100px){html body.stv #story2{display:grid!important;grid-template-columns:minmax(0,1.42fr) minmax(0,1fr);column-gap:clamp(40px,4.2vw,84px);align-items:end}html body.stv #story2>.sthd{grid-column:1 / -1}html body.stv #story2 .chap{grid-column:1}html body.stv #story2 .pq{grid-column:2;margin-top:0!important}}html body.stv:not(.hsold) #story2 .sthd h2{font-size:clamp(30px,3.6vw,72px)!important}@media (max-width:760px){html body.stv:not(.hsold) #story2 .sthd h2{font-size:clamp(28px,8.4vw,36px)!important}}html body:not(.stv) .pq figcaption .an{display:inline}/* 12/17 Liz: all timeline subheads + bullets the same colour (cyan). ?tlc=mix = one colour each */html body.stv:not(.tlcmix) #story2 .chap li{--tc:var(--cyan)!important}/* 12/17 Liz: a little more space between the header and Our Story */html body.stv #story2{margin-top:clamp(20px,2.8vw,56px)}/* 12/17 Liz: Our Story fits in one screen. Desktop sizes follow the screen height too, so short laptops still fit */@media (min-width:1100px){html body.stv:not(.tlv):not(.stbig) #story2{padding-top:min(4.4vw,3.4vh)!important;padding-bottom:min(4.4vw,3.4vh)!important;grid-template-columns:minmax(0,1.62fr) minmax(0,1fr)!important}html body.stv:not(.tlv):not(.stbig) #story2 .sthd h2{font-size:min(3.6vw,5.8vh,72px)!important;margin:min(.7vw,1vh) 0 0!important}html body.stv:not(.tlv):not(.stbig) #story2 .chap{margin-top:min(2.4vw,3.2vh)!important}html body.stv:not(.tlv):not(.stbig) #story2 .chap li{padding-bottom:min(2.6vw,2.6vh)!important}html body.stv:not(.tlv):not(.stbig) #story2 .chap .yr,html body.stv:not(.tlv):not(.stbig) #story2 .chap li:last-child .tgh{font-size:min(1.15vw,2vh,22px)!important;margin-bottom:min(.9vw,1.3vh)!important}html body.stv:not(.tlv):not(.stbig) #story2 .chap .tx p{font-size:max(13px,min(1.05vw,1.95vh,19px))!important;line-height:1.55!important;margin-bottom:min(.8vw,1.1vh)!important}html body.stv:not(.tlv):not(.stbig) #story2 .chap li::before{top:max(-1px,calc(min(1.15vw,2vh,22px) / 2 - 9px))!important}html body.stv:not(.tlv):not(.stbig) #story2 .pq{padding:min(2.8vw,4.4vh)!important}html body.stv:not(.tlv):not(.stbig) #story2 .pq::before{margin-bottom:min(1.8vw,2.6vh)!important}html body.stv:not(.tlv):not(.stbig) #story2 .pq blockquote{font-size:min(1.6vw,2.9vh,32px)!important}html body.stv:not(.tlv):not(.stbig) #story2 .pq figcaption{margin-top:min(1.6vw,2.4vh)!important}html body.stv:not(.tlv):not(.stbig) #story2 .pq figcaption b{font-size:min(1.1vw,2vh,21px)!important}html body.stv:not(.tlv):not(.stbig) #story2 .pq figcaption small{margin-top:min(1vw,1.5vh)!important}}/* 12/17 headline now 3 lines (feeling. drops): keep Our Story in one view. NEED pill sits at the right of the heading; short screens tighten */@media (min-width:1100px){html body:not(.tlv):not(.stbig) .sthd{position:relative}html body:not(.tlv):not(.stbig) .sthd>div:last-child{position:absolute;right:0;bottom:6px}}@media (min-width:1100px) and (max-height:900px){html body:not(.tlv):not(.stbig) .st2{padding-top:34px;padding-bottom:34px}}@media (min-width:1100px) and (max-height:880px){html body:not(.tlv):not(.stbig):not(.hsold) #page .sthd h2{font-size:clamp(26px,2.4vw,38px)!important}}/* 12/17 Liz: space around the quote felt weird. The dark panel now runs down behind the quote + sign-off. ?pq=stack = sign-off under the quote, outside the panel */@media (min-width:1100px){html body.pqstack:not(.tlv):not(.stbig) .st2 .pq{display:block}html body.pqstack:not(.tlv):not(.stbig) .st2 .pq blockquote{max-width:66%}html body.pqstack:not(.tlv):not(.stbig) .st2 .pq figcaption{margin-top:clamp(12px,1.2vw,22px)}html body:not(.pqstack):not(.tlv):not(.stbig):not(.tlnop) .st2 .chap{border-radius:24px 24px 0 0;padding-bottom:clamp(14px,1.4vw,26px)}html body:not(.pqstack):not(.tlv):not(.stbig):not(.tlnop) .st2 .pq{margin-top:0;background:var(--ink);border-radius:0 0 24px 24px;box-shadow:inset 0 -1px 0 #ffffff0d,inset 1px 0 0 #ffffff0d,inset -1px 0 0 #ffffff0d;padding-top:clamp(22px,2vw,38px);padding-bottom:clamp(26px,2.6vw,50px);position:relative}html body:not(.pqstack):not(.tlv):not(.stbig):not(.tlnop) .st2 .pq figcaption b{font-size:clamp(16px,1.2vw,24px)!important;white-space:normal!important}html body:not(.pqstack):not(.tlv):not(.stbig):not(.tlnop) .st2 .pq::before{display:none;content:"";position:absolute;top:0;left:clamp(26px,2.6vw,50px);right:clamp(26px,2.6vw,50px);height:1px;background:#ffffff14}}@media (min-width:1100px) and (max-height:820px){html body:not(.pqstack):not(.tlv):not(.stbig):not(.tlnop) .st2 .pq{padding-top:16px;padding-bottom:20px}html body:not(.pqstack):not(.tlv):not(.stbig):not(.tlnop) .st2 .pq::before{left:18px;right:18px}}/* 12/17 Liz: feeling. stays next to a */@media (min-width:761px){#st2h .cy{white-space:nowrap}html body .sthd{max-width:none}}/* 12/17 Liz: timeline runs green, dark blue, light blue. ?tlc=old = blue to cyan */html body:not(.tlcold) .chap::before{background:linear-gradient(180deg,var(--lime),var(--blue) 50%,var(--cyan))!important}@media (min-width:1100px){html body:not(.tlv):not(.stbig):not(.tlcold) .chap::before{height:2px!important;margin-top:-.5px;background:linear-gradient(90deg,var(--lime),var(--blue) 50%,var(--cyan))!important}}html body:not(.tlcold) .chap li:nth-child(1){--tc:var(--lime)}html body:not(.tlcold) .chap li:nth-child(2){--tc:var(--blue)}html body:not(.tlcold) .chap li:nth-child(3){--tc:var(--cyan)}html body:not(.tlcold) .chap li::before{box-shadow:0 0 0 2px var(--tc),0 0 16px var(--tc)!important}html body:not(.tlcold):not(.tlv):not(.stbig) .chap li .yr,html body:not(.tlcold):not(.tlv):not(.stbig) .chap li:last-child .tgh{color:var(--tc)!important}/* 12/17 Liz: darker rounded panel behind the timeline. ?tlpanel=off = none */@media (min-width:1100px){html body:not(.tlv):not(.stbig):not(.tlnop) .chap{--P:clamp(26px,2.6vw,50px);padding:var(--P);background:var(--ink);border-radius:24px;box-shadow:inset 0 0 0 1px #ffffff0d}html body:not(.tlv):not(.stbig):not(.tlnop) .chap::before{left:var(--P);right:var(--P);top:calc(var(--P) + clamp(18px,1.5vw,30px) + 22px)}html body:not(.tlv):not(.stbig):not(.tlnop) .pq{padding-left:clamp(26px,2.6vw,50px);padding-right:clamp(26px,2.6vw,50px)}}@media (min-width:1100px) and (max-height:820px){html body:not(.tlv):not(.stbig):not(.tlnop) .chap{--P:18px;padding-top:14px;padding-bottom:16px}html body:not(.tlv):not(.stbig):not(.tlnop) .chap::before{top:calc(14px + clamp(18px,1.5vw,30px) + 22px)}html body:not(.tlv):not(.stbig):not(.tlnop) .pq{padding-left:18px;padding-right:18px}html body:not(.tlv):not(.stbig):not(.hsold) #page .sthd h2{font-size:clamp(28px,3vw,44px)!important}}@media (max-width:1099px){html body:not(.stbig):not(.tlnop) .chap{isolation:isolate}html body:not(.stbig):not(.tlnop) .chap::after{content:"";position:absolute;inset:-18px -14px;background:var(--ink);border-radius:20px;box-shadow:inset 0 0 0 1px #ffffff0d;z-index:-1}}@media (min-width:1100px){html body:not(.tlv):not(.stbig) .chap{column-gap:clamp(40px,5vw,96px)}html body:not(.tlv):not(.stbig) .pq{grid-template-columns:repeat(3,minmax(0,1fr));column-gap:clamp(40px,5vw,96px);align-items:end}html body:not(.tlv):not(.stbig) .pq blockquote{grid-column:1 / 3}html body:not(.tlv):not(.stbig) .pq figcaption{grid-column:3;justify-self:start}html body:not(.tlv):not(.stbig) .chap li::before{left:2px}}html body:not(.pqline) .st2 .pq{border-bottom:0}@media (min-width:1100px){body:not(.tlv):not(.stbig) .chap{column-gap:clamp(40px,5vw,96px)}body:not(.tlv):not(.stbig) .chap .yr,body:not(.tlv):not(.stbig):not(.yrold) .chap .yr,body:not(.tlv):not(.stbig) .chap li:last-child .tgh{font:ultra-condensed 800 clamp(18px,1.5vw,30px)/1 var(--f-n);letter-spacing:.02em;text-transform:uppercase;color:var(--cyan);-webkit-text-stroke:0;height:clamp(18px,1.5vw,30px);margin:0 0 50px;padding:0;display:flex;align-items:flex-end}body:not(.tlv):not(.stbig) .chap::before{top:calc(clamp(18px,1.5vw,30px) + 22px)}body:not(.tlv):not(.stbig) .chap li::before{left:0;top:calc(clamp(18px,1.5vw,30px) + 22px - 6px)}body:not(.tlv):not(.stbig) .chap li:last-child .tgh{position:absolute;left:0;right:0;top:0;white-space:nowrap}body:not(.tlv):not(.stbig) .chap.anim::before{transform:scaleX(0);transform-origin:left;transition:transform 1.3s cubic-bezier(.45,0,.2,1)}body:not(.tlv):not(.stbig) .chap.anim.go::before{transform:none}body:not(.tlv):not(.stbig) .chap.anim li::before{transform:scale(0);transition:transform .55s cubic-bezier(.34,1.56,.64,1)}body:not(.tlv):not(.stbig) .chap.anim.go li::before{transform:none}body:not(.tlv):not(.stbig) .chap.anim li{opacity:0;transform:translateY(22px);transition:opacity .8s cubic-bezier(.16,1,.3,1),transform .8s cubic-bezier(.16,1,.3,1)}body:not(.tlv):not(.stbig) .chap.anim.go li{opacity:1;transform:none}body:not(.tlv):not(.stbig) .chap.anim li:nth-of-type(1)::before{transition-delay:.05s}body:not(.tlv):not(.stbig) .chap.anim li:nth-of-type(1){transition-delay:.15s}body:not(.tlv):not(.stbig) .chap.anim li:nth-of-type(2)::before{transition-delay:.5s}body:not(.tlv):not(.stbig) .chap.anim li:nth-of-type(2){transition-delay:.6s}body:not(.tlv):not(.stbig) .chap.anim li:nth-of-type(3)::before{transition-delay:.95s}body:not(.tlv):not(.stbig) .chap.anim li:nth-of-type(3){transition-delay:1.05s}}@media (min-width:1100px){body:not(.tlv):not(.stbig) .st2{padding-top:clamp(48px,4.4vw,84px);padding-bottom:clamp(48px,4.4vw,84px)}body:not(.tlv):not(.stbig) .sthd h2{font-size:clamp(28px,2.6vw,52px);margin:10px 0 10px}body:not(.tlv):not(.stbig) .chap{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:clamp(28px,3vw,60px);margin-top:clamp(22px,2.2vw,40px)}body:not(.tlv):not(.stbig) .chap::before{left:0;right:0;bottom:auto;width:auto;height:1px;background:linear-gradient(90deg,var(--blue),var(--cyan) 70%,#02f0f800)}body:not(.tlv):not(.stbig) .chap li{display:block;padding:0}body:not(.tlv):not(.stbig) .chap .tx{max-width:none}body:not(.tlv):not(.stbig) .chap .tx p{font-size:clamp(14px,.95vw,17px);line-height:1.6;margin-bottom:.8em}body:not(.tlv):not(.stbig) .chap .tgh{font-size:clamp(16px,1.15vw,22px);margin-bottom:10px}body:not(.tlv):not(.stbig) .pq{margin-top:clamp(18px,1.8vw,34px);padding-bottom:clamp(22px,2vw,40px)}body:not(.tlv):not(.stbig) .pq blockquote{font-size:clamp(20px,1.65vw,34px)}}@media (min-width:1100px){body:not(.tlv):not(.stbig) .chap li{position:relative}body:not(.tlv):not(.stbig) .chap li:last-child .tx{position:static}}@media (min-width:1100px) and (max-height:820px){body:not(.tlv):not(.stbig) .st2{padding-top:34px;padding-bottom:34px}body:not(.tlv):not(.stbig) .sthd h2{font-size:clamp(26px,2.3vw,44px)}body:not(.tlv):not(.stbig) .chap{margin-top:16px}body:not(.tlv):not(.stbig) .chap .tx p{line-height:1.5}body:not(.tlv):not(.stbig) .pq{margin-top:12px;padding-bottom:20px}}body:not(.stbig) .sthd h2{font-size:clamp(30px,3vw,60px);margin:12px 0 14px}body:not(.stbig) .chap{margin-top:clamp(32px,3.2vw,60px)}body:not(.stbig):not(.yrold) .chap .yr{font-size:clamp(36px,3vw,58px)}body:not(.stbig) .chap .tx p{font-size:clamp(15px,1vw,19px)}body:not(.stbig) .chap .tgh{font-size:clamp(18px,1.3vw,26px);margin-bottom:12px}body:not(.stbig) .pq{padding-bottom:clamp(28px,2.6vw,52px)}body:not(.stbig) .pq blockquote{font-size:clamp(22px,2vw,40px)}body:not(.stbig) .pq figcaption b{font-size:clamp(20px,1.4vw,28px)}
}@media (min-width:761px){body:not(.stbig) .chap::before{left:calc(clamp(110px,10vw,180px) + clamp(16px,1.8vw,36px))}body:not(.stbig) .chap li{grid-template-columns:clamp(110px,10vw,180px) minmax(0,1fr);column-gap:calc(clamp(16px,1.8vw,36px) * 2);padding-bottom:clamp(28px,2.6vw,52px)}body:not(.stbig) .chap li::before{left:calc(clamp(110px,10vw,180px) + clamp(16px,1.8vw,36px) - 6px);top:clamp(8px,.8vw,14px)}}.chap .tx p{margin:0 0 1.1em;font-size:clamp(16px,1.15vw,21px);line-height:1.7;font-weight:300;opacity:.92}
.chap .tgh{font:ultra-condensed 700 clamp(20px,1.65vw,34px)/1.1 var(--f-c);color:var(--cyan);letter-spacing:.03em;text-transform:uppercase;margin:0 0 18px}
.pq{margin:0;padding:0 0 clamp(40px,4vw,80px);border-bottom:1px solid #ffffff1f;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:clamp(30px,5vw,100px);align-items:end}
.pq blockquote{margin:0;font-size:clamp(26px,3vw,64px);line-height:1;text-wrap:balance}
.pq figcaption b{display:block;font:extra-condensed 800 clamp(26px,1.9vw,38px)/1.05 var(--f-n);text-transform:uppercase;letter-spacing:.02em;white-space:nowrap}
.pq figcaption small{display:block;font:600 12px var(--f-b);letter-spacing:.14em;text-transform:uppercase;color:var(--cyan);margin-top:10px}
@media (max-width:760px){
 .chap::before{left:6px}.chap li{grid-template-columns:1fr;padding-left:34px;row-gap:14px}.chap li::before{left:0;top:10px}
 .chap .yr{font-size:56px}body:not(.stbig) .chap .yr{font-size:40px!important}.pq{grid-template-columns:1fr}
}

/* 12/17 Team v2 + Careers/Partners v2 (Liz: "photo overlays", "these need work too"). ?team=old, ?pp=old = v1 */
.ip-about:not(.told) #team{display:none}.ip-about.told .tm2{display:none}/* 12/17 Liz: team cards match the homepage streamer cards (photo well + half S on hover, condensed name, title). ?tc=old = the row cards */.ip-about:not(.tcold) .tmgrid{display:none}.ip-about.tcold .tcgrid{display:none}/* 12/17 Liz: team = homepage Meet the Crew (pills All / Leadership / Management, card rail, scrubber). ?tc=grid = previous two grids, ?tc=old = row cards */.ip-about:not(.tcold):not(.tcgr) .tm2 .tmg{display:none}.ip-about:not(.tcgr) .tcgrid{display:none}.ip-about.tcold .tmcrew,.ip-about.tcgr .tmcrew{display:none}.tmcrew .tabs{display:flex!important;margin-bottom:clamp(14px,2.2vh,28px)}.tmcrew .tcard.off{display:none}.tmcrew .card h3{font-size:clamp(22px,1.7vw,36px);margin:18px 8px 6px}.tmcrew .card .h{white-space:normal;margin:0 8px 12px;font-size:clamp(11px,.85vw,14px);line-height:1.4}.tmcrew .well .ph b{display:block;font:extra-condensed 800 clamp(34px,3vw,60px)/1 var(--f-n);color:#fff;opacity:.9;margin-bottom:8px}.tmcrew .well .ph{z-index:1;align-items:center;padding:0}html body .tmcrew .well .s,html body .tcgrid .well .s{border:0;border-radius:0;padding:0;background:none;box-shadow:none}.tmcrew .card:hover .well .ph,.tmcrew .card:focus-within .well .ph{opacity:0;transition:opacity .3s}.tmcrew .well .ph{transition:opacity .3s}.tmcrew .card .h{margin-bottom:14px}.tmcrew .card .h .need{margin-top:2px}@media (max-width:760px){.tmcrew .tab{height:40px;padding:0 14px;font-size:11px}.tmcrew .rail{grid-auto-columns:62%}.tmcrew .card h3{font-size:24px;margin:14px 4px 4px}.tmcrew .card .h{margin:0 4px 8px}}.tcgrid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.5vw,34px)}.tcgrid .card h3{font-size:clamp(22px,1.7vw,36px);margin:18px 8px 6px}.tcgrid .card .h{white-space:normal;margin-bottom:12px;font-size:clamp(11px,.85vw,14px);line-height:1.4}.tcgrid .well .ph b{display:block;font:extra-condensed 800 clamp(34px,3vw,60px)/1 var(--f-n);color:#fff;opacity:.9;margin-bottom:8px}.tcgrid .well .ph{z-index:1;align-items:start;padding-top:22%}.tcgrid .well .st{display:none}@media (max-width:1099px){.tcgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}@media (min-width:1100px){.ip-about:not(.tcold) .tmg{grid-template-columns:clamp(120px,12vw,240px) minmax(0,1fr);column-gap:clamp(28px,3vw,60px)}}@media (max-width:760px){.tcgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.tcgrid .card{padding:10px}.tcgrid .card h3{font-size:22px;margin:14px 4px 4px}.tcgrid .card .h{margin:0 4px 8px}}
.ip-about:not(.pold) .ppold{display:none}.ip-about.pold .cp2{display:none}/* 12/17 Liz: Join the team + Partners follow the homepage Who We Are style (framed photo + eyebrow, two-tone headline, copy, outline button). ?cp=old = the two cards */.ip-about:not(.cpold) .cp2{display:none}.ip-about.cpold .cp3,.ip-about.pold .cp3{display:none}.cp3{display:flex;flex-direction:column;gap:clamp(48px,5vw,96px)}.wrow{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;column-gap:clamp(36px,4vw,80px)}.wrow.flip .wfr{order:2}/* 12/17 Liz: both in one screen was too tight. Kept as ?cp=fit */@media (min-width:1100px){html body.cpfit .cp3{gap:min(2.6vw,2.8vh)!important;padding-top:min(4.4vw,4.4vh)!important;padding-bottom:min(4.4vw,4.4vh)!important}html body.cpfit .cp3 .wrow{grid-template-columns:minmax(0,1fr) minmax(0,1fr)!important;align-items:center}html body.cpfit .cp3 .wfr{aspect-ratio:auto!important;height:min(24vw,35vh)}html body.cpfit .cp3 .wtx h2{font-size:min(3.6vw,5.4vh,72px)!important;margin:min(.6vw,.9vh) 0 min(1vw,1.4vh)!important}html body.cpfit .cp3 .wtx p{font-size:max(13px,min(1.05vw,1.9vh,20px))!important;line-height:1.5!important;margin:0 0 min(1.4vw,1.9vh)!important;max-width:none!important}html body.cpfit .cp3 .wtx .btn{padding-top:min(.9vw,1.3vh);padding-bottom:min(.9vw,1.3vh)}html body.cpfit .cp3 .plg{margin-top:min(1.2vw,1.6vh)!important;max-width:none}html body.cpfit .cp3 .plg span{aspect-ratio:auto;height:min(2.6vw,3.6vh)}html body.cpfit .cp3 .wtx small{margin-top:min(1vw,1.2vh)!important}}/* 12/17 Liz: one section per screen (Join the Team, then Partners & Press). Each row fills the screen below the nav; sizes follow screen height. ?cp=fit = both in one screen */@media (min-width:1100px){html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3{gap:0!important;padding-top:0!important;padding-bottom:0!important}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .wrow{min-height:calc(100vh - 76px);min-height:calc(100svh - 76px);padding:min(4vw,6vh) 0;box-sizing:border-box;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)!important;column-gap:clamp(48px,5vw,104px)!important}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .wrow.flip{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)!important}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .wfr{aspect-ratio:auto!important;height:min(38vw,64vh)}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .wtx h2{font-size:min(3.6vw,5.8vh,72px)!important;margin:min(1vw,1.6vh) 0 min(1.6vw,2.6vh)!important}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .wtx p{font-size:max(14px,min(1.2vw,2.3vh,22px))!important;line-height:1.6!important;margin:0 0 min(2.2vw,3.4vh)!important;max-width:34em!important}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .plg{margin-top:min(2.4vw,3.4vh)!important;max-width:none}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .plg span{aspect-ratio:auto;height:min(4vw,6vh)}html body:not(.cpside):not(.cpfit):not(.wgapold) .cp3 .wtx small{margin-top:min(1.4vw,2vh)!important}}/* 12/17 side-by-side try, Liz said no: kept as ?cp=side */@media (min-width:1100px){html body.cpside .cp3{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:clamp(32px,3.6vw,72px);row-gap:0;align-items:start;padding-top:min(4.4vw,4.6vh)!important;padding-bottom:min(4.4vw,4.6vh)!important}html body.cpside .cp3 .wrow{display:flex!important;flex-direction:column;align-items:stretch;gap:min(2vw,2.8vh)}html body.cpside .cp3 .wrow .wfr,html body.cpside .cp3 .wrow.flip .wfr{order:0!important;aspect-ratio:auto!important;height:min(22vw,31vh)}html body.cpside .cp3 .wtx h2{font-size:min(3.6vw,5.8vh,72px)!important;margin:min(.8vw,1.1vh) 0 min(1.2vw,1.6vh)!important}html body.cpside .cp3 .wtx p{font-size:max(13px,min(1.1vw,1.95vh,20px))!important;line-height:1.55!important;margin:0 0 min(1.8vw,2.4vh)!important;max-width:none!important}html body.cpside .cp3 .plg{margin-top:min(1.6vw,2vh)!important;max-width:none}html body.cpside .cp3 .plg span{aspect-ratio:auto;height:min(3vw,4.6vh)}html body.cpside .cp3 .wtx small{margin-top:min(1.2vw,1.4vh)!important}}/* 12/17 Liz: placeholder logo row so the client can see where partner logos go. Real logos needed. ?plg=off hides it */.plg{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;width:100%;max-width:560px;margin:30px 0 0}.plg span{display:grid;place-items:center;aspect-ratio:2/1;border:1px dashed #ffffff33;border-radius:12px;background:#ffffff08;font:ultra-condensed 800 13px/1 var(--f-c);letter-spacing:.18em;color:#ffffff66}html body.plgoff .plg{display:none}@media (max-width:1099px){.plg{grid-template-columns:repeat(3,minmax(0,1fr))}}/* 12/17 Liz: gap between copy and photo too wide. Copy column sized to the copy, photo takes the rest. ?wgap=old = equal halves */@media (min-width:761px){html body:not(.wgapold) .wrow{grid-template-columns:minmax(0,1.3fr) minmax(0,.9fr);column-gap:clamp(36px,4vw,72px)}html body:not(.wgapold) .wrow.flip{grid-template-columns:minmax(0,.9fr) minmax(0,1.3fr)}html body:not(.wgapold) .wtx p{max-width:none}}.wfr{margin:0;position:relative;aspect-ratio:3/2;width:100%;border-radius:24px;overflow:hidden;box-shadow:0 0 0 2px #0182fd,0 0 0 2px #02f0f8,0 30px 80px -30px #0182fd66;background:#101114}.wfr::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:2px;background:linear-gradient(160deg,#0182fd,#02f0f8);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}/* 12/17 Liz: photo frames fade like the Swish photo treatment: inset line, blue at the top, cyan down the sides, gone before the bottom. ?wfr=old = full ring */html body:not(.wfrold) .wfr{box-shadow:0 30px 80px -30px #0182fd55}html body:not(.wfrold) .wfr::after{inset:clamp(14px,1.8vw,30px) clamp(14px,1.8vw,30px) 0;border-radius:10px 10px 0 0;padding:3px 3px 0;background:linear-gradient(180deg,#1E3BFF 0%,#0182fd 25%,#02f0f8aa 60%,#02f0f800 88%)}.wfr img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform:scale(1.08);transition:transform 1.4s cubic-bezier(.16,.8,.2,1)}.wrow.in .wfr img{transform:scale(1)}.wfr:hover img{transform:scale(1.04)}.wtx{display:flex;flex-direction:column;align-items:flex-start}.wtx h2{font-size:clamp(32px,3.6vw,78px);line-height:.95;margin:16px 0 22px}.wtx p{max-width:560px;font-size:clamp(15px,1.15vw,21px);line-height:1.65;font-weight:300;opacity:.85;margin:0 0 34px}.wtx .row{display:flex;gap:14px;flex-wrap:wrap}.wtx small{margin-top:20px;font:ultra-condensed 700 12px var(--f-c);letter-spacing:.08em;text-transform:uppercase;opacity:.8}@media (max-width:760px){.wrow{grid-template-columns:1fr;row-gap:28px}.wrow.flip .wfr{order:0}.wfr{aspect-ratio:4/3.4}}
.tm2{position:relative}
.tmhd{display:flex;align-items:flex-end;justify-content:space-between;gap:30px;flex-wrap:wrap;margin-bottom:clamp(40px,4.5vw,90px)}
.tmhd h2{font-size:clamp(32px,4vw,88px);line-height:.96;margin:0}
.tmg{display:grid;grid-template-columns:clamp(150px,19vw,360px) minmax(0,1fr);column-gap:clamp(40px,5vw,110px);padding:clamp(26px,2.4vw,44px) 0;border-top:1px solid #ffffff1f}
.tml{font:ultra-condensed 700 clamp(18px,1.5vw,30px)/1 var(--f-c);color:var(--cyan);letter-spacing:.04em;text-transform:uppercase;margin:8px 0 0}
.tmgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(8px,.8vw,14px)}
.tp{display:flex;align-items:center;gap:clamp(14px,1.2vw,22px);padding:clamp(14px,1.2vw,22px);border-radius:18px;background:#ffffff06;box-shadow:inset 0 0 0 1px #ffffff12;transition:background .35s,box-shadow .35s}
.tp:hover{background:#0182fd14;box-shadow:inset 0 0 0 1px #0182fd88}
.tp .mono{flex:0 0 auto;width:clamp(48px,3.8vw,68px);aspect-ratio:1;border-radius:50%;display:grid;place-items:center;font:900 clamp(13px,1vw,18px)/1 var(--f-d);letter-spacing:.04em;color:var(--cyan);box-shadow:inset 0 0 0 1.5px #02f0f880;transition:.35s}
.tp:hover .mono{background:linear-gradient(135deg,var(--blue),var(--cyan));color:var(--ink);box-shadow:none}
.tp b{display:block;font:ultra-condensed 700 clamp(19px,1.45vw,28px)/1.05 var(--f-c);text-transform:uppercase;letter-spacing:.02em}
.tp div>span{display:block;margin-top:6px;font-size:clamp(12px,.82vw,15px);opacity:.7}
.cpg{display:grid;grid-template-columns:1fr 1fr;gap:clamp(14px,1.4vw,26px)}
.cpc{position:relative;overflow:hidden;border-radius:28px;padding:clamp(34px,3.6vw,72px);background:#101114;box-shadow:inset 0 0 0 1px #ffffff14;display:flex;flex-direction:column;align-items:flex-start;min-height:clamp(380px,32vw,560px);transition:box-shadow .45s}
.cpc::before{content:"";position:absolute;width:70%;aspect-ratio:1;right:-20%;top:-30%;border-radius:50%;filter:blur(40px);opacity:.35;transition:opacity .45s,transform .8s var(--ease);pointer-events:none}
.cpl::before{background:radial-gradient(closest-side,var(--lime),#c4f50000)}.cpb::before{background:radial-gradient(closest-side,var(--blue),#0182fd00)}
.cpc:hover::before{opacity:.55;transform:scale(1.1)}.cpl:hover{box-shadow:inset 0 0 0 1px #c4f50066}.cpb:hover{box-shadow:inset 0 0 0 1px #0182fd88}
.cpc>*{position:relative}
.cpc h2{font-size:clamp(32px,3.4vw,76px);line-height:.95;margin:16px 0 20px}
.cpc p{max-width:520px;font-size:clamp(15px,1.1vw,20px);line-height:1.6;font-weight:300;opacity:.9;margin:0 0 auto;padding-bottom:30px}
.cpc .row{display:flex;gap:14px;flex-wrap:wrap}
.cpc small{margin-top:18px;font:ultra-condensed 700 12px var(--f-c);letter-spacing:.08em;text-transform:uppercase;opacity:.8}
.cpa{position:absolute!important;right:clamp(26px,2.6vw,52px);top:clamp(26px,2.6vw,52px);width:clamp(34px,2.8vw,54px);height:auto;transition:transform .45s var(--ease)}
.cpl .cpa{color:var(--lime)}.cpb .cpa{color:var(--cyan)}.cpc:hover .cpa{transform:translate(4px,-4px)}
@media (max-width:1100px){.tmgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){.tmg{grid-template-columns:1fr;row-gap:16px}.tmgrid{grid-template-columns:1fr}.cpg{grid-template-columns:1fr}.cpc{min-height:0}}
@media (min-width:761px){.ip .hero h1+.cta{margin-top:clamp(30px,2.6vw,48px)}}
@media (prefers-reduced-motion:reduce){.hra .hero .par,.hrc .hero .par,.hrc .hero::after{animation:none}}
'''


# 12/17 Liz: easter-egg glows were missing on the inner pages. Same code as the homepage, pulled from the built index.html so the two never drift: markup, Biggest Hits list, card-reveal explosion (nuke4) and the egg script. Same rules as home: ?eggs=off, ?egg=now, hidden under Reduce Motion
def _egg():
    import re as _re
    s = open('index.html').read()
    m0 = s.index('<div id="eggs"'); m1 = s.index('<script>', m0); markup = s[m0:m1]
    h0 = s.index('const HITS=['); h1 = s.index('];', h0) + 2; hits = s[h0:h1]
    pa = s.index("STP=new Path2D("); pa = s.rfind('const ', 0, pa); pb = s.index(';', s.index("SBP=new Path2D(")) + 1; paths = s[pa:pb]
    j = s.index('function nuke4'); k = s.index('{', j); d = 0; q = k
    while True:
        c = s[q]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: break
        q += 1
    nuke = s[j:q+1]
    e0 = s.index('(function(){', s.index('// EASTER EGGS (concept, 12/9)')); d = 0; q = e0 + len('(function()')
    while True:
        c = s[q]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: break
        q += 1
    egg = s[e0:q+1] + ')();'
    assert egg.endswith('})();')
    return markup + '<script>{' + hits + 'window.SWISH_HITS=HITS;' + paths + 'let nuking=false;' + nuke + 'window.SWISH_NUKE4=nuke4;}\n' + egg + '</script>'
EGG = _egg()
# 12/17 Liz "is there anything we can do like the bottom two home sections - they love that" -> "Mock all four".
# ?mock=on shows the mockups (homepage Big Hits pinned ring x3, homepage Meet the Crew band on About). Off by default until picked.
def pin2(pid, left, right, ring, front, back=None, label='WATCH THE RIP', pos='50% 50%', note=''):
    bk = (f'<div class="p2f back"><video muted loop playsinline preload="none" data-src="{back}" aria-hidden="true"></video></div>' if back else '')
    wr = f'<span class="wr"><i></i><em>{label}</em></span>' if back else ''
    return (f'<section class="pin2 mock-only" id="{pid}" aria-label="{pid}">{tag(note, "left:var(--pad);top:96px") if note else ""}<div class="p2s"><div class="p2g">'
            f'<div class="p2l">{left}</div>'
            f'<div class="p2slot"><div class="p2ring" aria-hidden="true"><svg viewBox="0 0 600 600"><defs><path id="pr-{pid}" d="M300,300 m-262,0 a262,262 0 1,1 524,0 a262,262 0 1,1 -524,0"/></defs><text><textPath href="#pr-{pid}" textLength="1640" lengthAdjust="spacing">{ring}</textPath></text></svg></div>'
            f'<div class="p2c"><div class="p2i"><div class="p2f front"><img src="{front}" alt="" style="object-position:{pos}"></div>{bk}</div>{wr}</div></div>'
            f'<div class="p2r">{right}</div></div></div></section>')
PIN2CSS = r"""html:not(.mock) .mock-only{display:none!important}
.pin2{position:relative;height:230vh;background:var(--char,#1b1b1d)}
.pin2 .p2s{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}
.pin2 .p2g{position:absolute;inset:0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr) minmax(0,1fr);align-items:center;padding:76px var(--pad) 20px;gap:30px}
.pin2 .p2slot{position:relative;justify-self:center;width:clamp(180px,min(16.5vw,33vh),380px);aspect-ratio:430/611}
.pin2 .p2ring{position:absolute;left:50%;top:50%;width:198%;aspect-ratio:1;transform:translate(-50%,-50%);opacity:var(--ro,0);pointer-events:none;z-index:0}
.pin2 .p2ring svg{width:100%;height:100%;animation:p2spin 40s linear infinite}
@keyframes p2spin{to{transform:rotate(360deg)}}
.pin2 .p2ring text{font:700 26px var(--f-d);letter-spacing:15px;fill:var(--lime);text-transform:uppercase}
.pin2 .p2c{position:absolute;inset:0;z-index:1;transform:translateY(var(--cy,0px)) scale(var(--cs,1)) rotate(var(--cr,0deg));will-change:transform}
.pin2 .p2i{position:absolute;inset:0;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.6,0,.2,1)}
.pin2.flip .p2i{transform:rotateY(180deg)}
.pin2 .p2f{position:absolute;inset:0;border-radius:14px;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden;box-shadow:0 14px 30px #0006;background:#000}
.pin2 .p2f img,.pin2 .p2f video{width:100%;height:100%;object-fit:cover;display:block}
.pin2 .p2f.back{transform:rotateY(180deg)}
.pin2 .p2f.front::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,#ffffff55 45%,#02F0F844 50%,transparent 65%);transform:translateX(-120%);transition:transform 1s}
.pin2.on:not(.flip) .p2f.front::after{transform:translateX(120%)}
.pin2 .wr{position:absolute;left:10px;top:10px;z-index:2;display:flex;align-items:center;gap:6px;padding:6px 10px;border-radius:999px;background:#0A0A0Ccc;font:700 9px var(--f-b);letter-spacing:.14em;color:#fff;opacity:0;transition:opacity .3s}
.pin2 .wr i{width:7px;height:7px;border-radius:50%;background:var(--lime)}.pin2 .wr em{font-style:normal}
.pin2.flip .wr{opacity:1}
.pin2 .p2l>*,.pin2 .p2r>*{opacity:0;transform:translateY(30px);transition:opacity .6s,transform .6s cubic-bezier(.2,.7,.2,1)}
.pin2.on .p2l>*,.pin2.on .p2r>*{opacity:1;transform:none}
.pin2 .p2l>*:nth-child(2),.pin2 .p2r>*:nth-child(2){transition-delay:.08s}.pin2 .p2l>*:nth-child(3),.pin2 .p2r>*:nth-child(3){transition-delay:.16s}.pin2 .p2l>*:nth-child(4),.pin2 .p2r>*:nth-child(4){transition-delay:.24s}
html body.ip #page .pin2 .p2l h2{margin:0;font-size:clamp(30px,min(3.4vw,6vh),68px)!important;line-height:.95!important;white-space:nowrap}
.pin2 .tg{font:ultra-condensed 700 clamp(18px,1.5vw,30px) var(--f-c);color:var(--cyan);letter-spacing:.03em;margin:22px 0 0;text-transform:uppercase}
.pin2 .p2l p{font-weight:300;max-width:380px;color:#ffffffe6;margin:22px 0 0;font-size:max(14px,min(1.1vw,2vh,19px));line-height:1.55}
.pin2 .p2r{padding-left:clamp(56px,5vw,130px)}.pin2 .hgo{white-space:nowrap}
.pin2 .p2r .hk{display:block;font:ultra-condensed 700 clamp(15px,1.05vw,20px) var(--f-c);color:var(--cyan);letter-spacing:.06em;text-transform:uppercase}
.pin2 .p2r p{margin:12px 0 26px;max-width:340px;font-size:max(14px,min(1vw,1.9vh,18px));font-weight:300;opacity:.88;line-height:1.5}
.pin2 .p2fm{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:min(1.4vw,1.9vh)}
.pin2 .p2fm li{display:grid;grid-template-columns:auto 1fr;column-gap:12px;font-size:max(13px,min(.92vw,1.75vh,16px));font-weight:300;line-height:1.45;opacity:.92}
.pin2 .p2fm li i{font:ultra-condensed 700 1.15em var(--f-c);font-style:normal;color:var(--lime);grid-row:span 2}
.pin2 .p2fm li b{font-weight:600;display:block}
@media (max-width:760px),(prefers-reduced-motion:reduce){.pin2{height:auto}.pin2 .p2s{position:relative;height:auto;padding:64px 0 40px}.pin2 .p2g{position:relative;grid-template-columns:1fr;padding:0 var(--pad);gap:6px}.pin2 .p2slot{width:min(44vw,40svh);margin:22vw auto}.pin2 .p2l>*,.pin2 .p2r>*{opacity:1;transform:none}.pin2 .p2ring{opacity:1}.pin2 .p2c{transform:none}.pin2 .p2r{padding-left:0}}
@media (prefers-reduced-motion:reduce){.pin2 .p2ring svg{animation:none}.pin2 .p2i{transition:none}}
"""
PIN2JS = r"""/* 12/17 Liz "im not seeing them" (the artifact viewer drops ?mock=on): mockups now show by default; switch in the Motion preview panel, or ?mock=off */
(()=>{let m=!/[?&]mock=off/.test(location.search);/* 12/18 Liz kept these; panel switch removed, so a saved 'off' no longer applies */if(m)document.documentElement.classList.add('mock')})();
addEventListener('DOMContentLoaded',()=>{const RM=matchMedia('(prefers-reduced-motion:reduce)').matches,PH=()=>matchMedia('(max-width:760px)').matches;
document.querySelectorAll('.pin2').forEach(s=>{const v=s.querySelector('video');
 const fl=on=>{if(on===s.classList.contains('flip'))return;s.classList.toggle('flip',on);if(v){if(on){if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})}else v.pause()}};
 function f(){if(!document.documentElement.classList.contains('mock'))return;if(RM||PH()){s.classList.add('on');if(!RM&&v){const r=s.querySelector('.p2slot').getBoundingClientRect();fl(r.top<innerHeight*.7&&r.bottom>innerHeight*.3)}return}
  const r=s.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/Math.max(1,r.height-innerHeight))),a=Math.min(1,p/.4),e=1-Math.pow(1-a,3);
  s.style.setProperty('--cs',(.55+.45*e).toFixed(3));s.style.setProperty('--cy',((1-e)*34).toFixed(2)+'vh');s.style.setProperty('--cr',((1-e)*-9).toFixed(2)+'deg');
  s.style.setProperty('--ro',Math.min(1,Math.max(0,(p-.32)/.2)).toFixed(3));s.classList.toggle('on',p>.36);if(v)fl(p>.55)}
 addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f()});
/* About band: cards rise in one by one like the homepage crew */
const rl=document.querySelector('#tmrail');if(rl){const cs=[...rl.children];if(RM)cs.forEach(c=>c.classList.add('in'));else new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){cs.forEach((c,i)=>setTimeout(()=>c.classList.add('in'),90*Math.min(i,6)));o.disconnect()}},{threshold:.15}).observe(rl)}
});
"""

MOCKCSS = r"""
/* LEARN mock: the pinned ring carries the definition + formats, so the old block hides (After the Hit stays) */
/* 12/17 Liz "remove this": the ring is off Learn; Breaks 101 back to its own layout. ?learn=ring = ring */
html.mock:not(.learnring) #pin-learn{display:none!important}
html.mock.learnring body #breaks-101>.hd,html.mock.learnring body #breaks-101>.eye,html.mock.learnring body #breaks-101 .hxstk,html.mock.learnring body #breaks-101 .fmts{display:none!important}
html.mock.learnring body.ip-learn #breaks-101{min-height:0!important;padding-top:clamp(40px,5vw,90px)!important}
html.mock.learnring body.ip-learn #breaks-101 .after{margin-top:0!important}
/* COMMUNITY mock: Reserve intro pinned; the form follows, centred, without the repeated heading */
html.mock body #reserve .rtx{display:none!important}
html.mock body.ip-community #reserve .bwrap{grid-template-columns:minmax(0,760px)!important;justify-content:center!important;min-height:0!important}
/* WATCH mock: the closing Breaks 101 CTA becomes the pinned ring */
html.mock body .ctab-w,html.mock body .wcta{display:none!important}
/* ABOUT mock: homepage Meet the Crew band behind the team header (photo at 28%, dark from the left, Swish blue at the bottom), cards overlap it and rise in */
html.mock #team2{position:relative;isolation:isolate;overflow:hidden;padding-top:clamp(150px,13vw,210px)!important}
html.mock #team2 .tmband{position:absolute;left:0;right:0;top:0;height:clamp(420px,40vw,560px);z-index:-1;pointer-events:none}
html.mock #team2 .tmband::before{content:"";position:absolute;inset:0;background:url(assets/ff/ff-8167.jpg) center 26%/cover;opacity:.28}
/* 12/17 Liz "add group photo": team group shot (Fanatics Fest NYC, IMG_6217, not on the homepage; the posed one is the About hero) shown clearly behind the heading. ?band=old = faint crowd photo */
html.mock body:not(.bandold) #team2 .tmband::before{background:url(assets/ff/ff-6217.jpg) center 38%/cover;opacity:.62}
html.mock body:not(.bandold) #team2 .tmband::after{background:linear-gradient(90deg,rgba(10,10,12,.88),rgba(10,10,12,.35) 55%,rgba(10,10,12,.15)),linear-gradient(180deg,rgba(26,26,26,.9),rgba(26,26,26,0) 22%,rgba(1,130,253,0) 50%,#0182fd)}
html.mock #team2 .tmband::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,12,.92),rgba(10,10,12,0) 60%),linear-gradient(180deg,rgba(1,130,253,0) 45%,#0182fd)}
html.mock #tmrail>*{opacity:0;transform:translateY(28px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
html.mock #tmrail>.in{opacity:1;transform:none}
html.mock #tmrail .tcard{display:flex;flex-direction:column}html.mock #tmrail .tcard .rb{margin-top:auto}
@media (prefers-reduced-motion:reduce){html.mock #tmrail>*{opacity:1;transform:none;transition:none}}
"""


# 12/17 Liz "we use this a lot - can we come up with something else" (the spinning ring on Swish Reserve).
# A = invitation card (default), ?rsv=glass = B spotlight photo, ?rsv=ring = the ring pin.
RSVCSS = r"""
html.mock:not(.rsvring) #pin-reserve{display:none!important}
html.mock:not(.rsvglass) #rsv-glass,html.mock.rsvglass #rsv-card,html.mock.rsvring #rsv-card,html.mock:not(.rsvglass) .rsvx#rsv-glass{display:none!important}
html.mock.rsvglass #rsv-card{display:none!important}
.rsvx{position:relative;background:var(--char,#1b1b1d);overflow:hidden}
/* A · invitation card */
#rsv-card{min-height:calc(100svh - 76px);display:grid;place-items:center;padding:clamp(60px,7vw,120px) var(--pad)}
#rsv-card::before{content:"";position:absolute;left:50%;top:55%;width:min(90vw,1100px);aspect-ratio:2;transform:translate(-50%,-50%);background:radial-gradient(closest-side,#c6f80e22,#02f0f814 45%,transparent);pointer-events:none}
#rsv-card .rcw{position:relative;display:grid;grid-template-columns:auto minmax(0,440px);align-items:center;justify-content:center;column-gap:clamp(56px,7vw,140px)}
#rsv-card .ics{perspective:1200px}
#rsv-card .icard{position:relative;width:clamp(300px,min(36vw,62vh),600px);aspect-ratio:1.586;border-radius:clamp(16px,1.6vw,26px);background:linear-gradient(140deg,#202024,#0b0b0d 48%,#17171b);border:1px solid #ffffff24;box-shadow:0 40px 80px #000a,0 0 0 1px #000 inset,0 1px 0 #ffffff1f inset;overflow:hidden;transform:rotateX(var(--tx,0deg)) rotateY(var(--ty,0deg));transform-style:preserve-3d;transition:transform .25s ease-out}
#rsv-card .icard::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,#ffffff05 0 2px,transparent 2px 7px);pointer-events:none}
#rsv-card .icard .lg{position:absolute;right:-8%;top:50%;width:50%;transform:translateY(-50%);opacity:.09;filter:grayscale(1) brightness(2)}#rsv-card .icard .lg .logo-word{display:none}
#rsv-card .icard .lg svg,#rsv-card .icard .sm svg{width:100%;height:auto;display:block}
#rsv-card .icard .sm{position:absolute;left:7%;top:10%;width:9%}
#rsv-card .icard .k{position:absolute;left:7%;bottom:30%;font:900 clamp(26px,min(3.6vw,6vh),60px)/.9 var(--f-d);text-transform:uppercase;letter-spacing:.01em;background:linear-gradient(100deg,#c6f80e,#02f0f8 40%,#fff 55%,#02f0f8 70%,#c6f80e);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:rsvfoil 6s ease-in-out infinite}
#rsv-card .icard .k small{display:block;font:400 .4em/1 var(--f-e,"Bebas Neue"),sans-serif;letter-spacing:.3em;margin-bottom:.3em}
#rsv-card .icard .b{position:absolute;left:7%;bottom:12%;font:600 clamp(9px,.75vw,13px) var(--f-b);letter-spacing:.32em;text-transform:uppercase;color:#ffffffb3}
#rsv-card .icard .chip{position:absolute;right:7%;bottom:12%;width:13%;aspect-ratio:1.3;border-radius:6px;background:linear-gradient(135deg,#c6f80e,#02f0f8);opacity:.85}
#rsv-card .icard .sheen{position:absolute;inset:-20%;background:linear-gradient(115deg,transparent 40%,#ffffff2e 50%,transparent 60%);transform:translateX(-80%);animation:rsvsheen 5s ease-in-out 1s infinite;pointer-events:none}
@keyframes rsvfoil{50%{background-position:100% 0}}
@keyframes rsvsheen{0%,55%{transform:translateX(-80%)}85%,100%{transform:translateX(80%)}}
#rsv-card .icard{opacity:0;transform:translateY(80px) rotateX(55deg) scale(.9);transition:opacity .9s,transform 1.1s cubic-bezier(.2,.8,.2,1)}
#rsv-card.on .icard{opacity:1;transform:rotateX(var(--tx,0deg)) rotateY(var(--ty,0deg))}
#rsv-card.on.tilt .icard{transition:opacity .9s,transform .25s ease-out}
#rsv-card .rtx>*{opacity:0;transform:translateY(26px);transition:opacity .6s,transform .6s cubic-bezier(.2,.7,.2,1)}
#rsv-card.on .rtx>*{opacity:1;transform:none}
#rsv-card .rtx>*:nth-child(2){transition-delay:.35s}#rsv-card .rtx>*:nth-child(3){transition-delay:.45s}#rsv-card .rtx>*:nth-child(4){transition-delay:.55s}#rsv-card .rtx>*:first-child{transition-delay:.25s}
html body.ip #page .rsvx h2{margin:0;font-size:clamp(30px,min(3.4vw,6vh),68px)!important;line-height:.95!important}
.rsvx .tg{font:ultra-condensed 700 clamp(18px,1.5vw,30px) var(--f-c);color:var(--cyan);letter-spacing:.03em;margin:22px 0 0;text-transform:uppercase}
.rsvx .rtx p{margin:26px 0 22px}.rsvx .hgo{white-space:nowrap}
/* B · spotlight photo */
#rsv-glass{height:calc(100svh - 76px);min-height:560px;display:grid;place-items:center;text-align:center;--mx:50%;--my:50%}
#rsv-glass .bg,#rsv-glass .sh{position:absolute;inset:0;background:url(assets/ff/ff-7183.jpg) 50% 45%/cover}
#rsv-glass .bg{filter:blur(16px) brightness(.35) saturate(1.2);transform:scale(1.08)}
#rsv-glass .sh{filter:brightness(.8);-webkit-mask:radial-gradient(circle clamp(140px,16vw,280px) at var(--mx) var(--my),#000 55%,transparent);mask:radial-gradient(circle clamp(140px,16vw,280px) at var(--mx) var(--my),#000 55%,transparent)}
#rsv-glass::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 40%,#0a0a0caa);pointer-events:none}
#rsv-glass .rtx{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;pointer-events:none}
#rsv-glass .rtx a{pointer-events:auto}

@media (max-width:760px){#rsv-card .rcw{grid-template-columns:1fr;row-gap:40px;justify-items:center;text-align:left}#rsv-card .icard{width:min(86vw,420px)}#rsv-glass .sh{display:none}#rsv-glass .bg{filter:blur(6px) brightness(.4)}}
@media (prefers-reduced-motion:reduce){#rsv-card .icard,#rsv-card .rtx>*{opacity:1!important;transform:none!important;transition:none!important}#rsv-card .icard .k,#rsv-card .icard .sheen{animation:none}#rsv-glass .sh{display:none}#rsv-glass .bg{filter:blur(6px) brightness(.4)}}
"""
MOCKCSS += RSVCSS
PIN2JS += r"""
/* 12/17 Liz: "Use spotlight" = default; ?rsv=card = invitation card */if(!/[?&]rsv=(card|ring)/.test(location.search))document.documentElement.classList.add('rsvglass');if(/[?&]rsv=ring/.test(location.search))document.documentElement.classList.add('rsvring');
addEventListener('DOMContentLoaded',()=>{const RM=matchMedia('(prefers-reduced-motion:reduce)').matches,FP=matchMedia('(hover:hover) and (pointer:fine)').matches;
const c=document.getElementById('rsv-card');if(c){const k=c.querySelector('.icard');new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){c.classList.add('on');setTimeout(()=>c.classList.add('tilt'),1200);o.disconnect()}},{threshold:.3}).observe(c);
 if(!RM&&FP){c.addEventListener('pointermove',ev=>{const r=k.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5;k.style.setProperty('--ty',(x*16).toFixed(2)+'deg');k.style.setProperty('--tx',(-y*12).toFixed(2)+'deg')});c.addEventListener('pointerleave',()=>{k.style.setProperty('--ty','0deg');k.style.setProperty('--tx','0deg')})}}
const g=document.getElementById('rsv-glass');if(g&&!RM){let t=0,live=false,raf;const drift=()=>{if(live)return;t+=.006;g.style.setProperty('--mx',(50+28*Math.sin(t))+'%');g.style.setProperty('--my',(48+14*Math.sin(t*1.7))+'%');raf=requestAnimationFrame(drift)};
 new IntersectionObserver(es=>{cancelAnimationFrame(raf);if(es[0].isIntersecting)drift()}).observe(g);
 if(FP){g.addEventListener('pointermove',ev=>{live=true;const r=g.getBoundingClientRect();g.style.setProperty('--mx',(ev.clientX-r.left)+'px');g.style.setProperty('--my',(ev.clientY-r.top)+'px')});g.addEventListener('pointerleave',()=>{live=false;drift()})}}
});
"""

# 12/17 Liz "can the form open when you click the button - so we dont have this random section":
# the Reserve form becomes a pop-up opened by Request an Introduction. ?form=section = the form section below.
MOCKCSS += r"""
html.mock:not(.formsec) body #reserve{position:fixed!important;inset:0;z-index:400;display:none;place-items:center;padding:20px;margin:0!important;overflow:auto;background:#0a0a0cd9!important;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);opacity:0;transition:opacity .3s}
html.mock:not(.formsec) body #reserve.open{display:grid}
html.mock:not(.formsec) body #reserve.show{opacity:1}
html.mock:not(.formsec) body #reserve .bwrap{min-height:0!important;padding:0!important;width:min(760px,100%);max-width:none!important;margin:auto}
html.mock:not(.formsec) body #reserve .rform{position:relative;transform:translateY(24px) scale(.97);transition:transform .45s cubic-bezier(.2,.8,.2,1)!important;opacity:1!important;box-shadow:0 40px 100px #000c,inset 0 0 0 1px #ffffff14!important;max-width:none!important;justify-self:stretch!important}
html.mock:not(.formsec) body #reserve.show .rform{transform:none}
#reserve .rmh{display:none}
html.mock:not(.formsec) body #reserve .rmh{grid-column:1/-1;display:flex;justify-content:space-between;align-items:flex-start;gap:20px;margin-bottom:6px}
html body.ip #page #reserve .rmh h3{margin:0;font:900 clamp(26px,min(2.6vw,4.4vh),44px)/.95 var(--f-d);text-transform:uppercase;letter-spacing:.01em}
#reserve .rmh .tg{font:ultra-condensed 700 clamp(15px,1.1vw,20px) var(--f-c);color:var(--cyan);letter-spacing:.03em;margin-top:10px;text-transform:uppercase}
#reserve .rmx{flex:none;width:44px;height:44px;border-radius:50%;border:1px solid #ffffff33;background:none;color:#fff;font:300 26px/1 var(--f-b);cursor:pointer;display:grid;place-items:center;transition:border-color .2s,transform .2s}
#reserve .rmx:hover,#reserve .rmx:focus-visible{border-color:var(--cyan);transform:rotate(90deg);outline:none}
html.rlock,html.rlock body{overflow:hidden}
@media (prefers-reduced-motion:reduce){html.mock body #reserve,html.mock body #reserve .rform{transition:none!important}}
"""
PIN2JS += r"""
if(/[?&]form=section/.test(location.search))document.documentElement.classList.add('formsec');
addEventListener('DOMContentLoaded',()=>{const H=document.documentElement,R=document.getElementById('reserve');if(!R||!document.getElementById('rsv-glass'))return;
const F=R.querySelector('#rform');let last=null;
const hd=document.createElement('div');hd.className='rmh';hd.innerHTML='<div><h3 id="rmt">Swish <span class="cy">Reserve.</span></h3><div class="tg">By invitation only.</div></div><button type="button" class="rmx" aria-label="Close">×</button>';F.prepend(hd);
const modal=()=>H.classList.contains('mock')&&!H.classList.contains('formsec');
const open=()=>{last=document.activeElement;R.setAttribute('role','dialog');R.setAttribute('aria-modal','true');R.setAttribute('aria-labelledby','rmt');R.querySelectorAll('.rv').forEach(x=>x.classList.add('in'));R.classList.add('open');H.classList.add('rlock');requestAnimationFrame(()=>requestAnimationFrame(()=>R.classList.add('show')));setTimeout(()=>{const i=F.querySelector('input');if(i)i.focus({preventScroll:true})},60)};
const close=()=>{R.classList.remove('show');H.classList.remove('rlock');setTimeout(()=>{R.classList.remove('open');R.removeAttribute('role');R.removeAttribute('aria-modal')},matchMedia('(prefers-reduced-motion:reduce)').matches?0:300);if(last&&last.focus)last.focus({preventScroll:true})};
document.addEventListener('click',e=>{const a=e.target.closest('a[href="#reserve"]');if(!a||!modal())return;e.preventDefault();
 /* the hero button scrolls to the Reserve intro; the intro buttons open the form */
 if(!a.closest('.rsvx,#pin-reserve')){const t=document.querySelector('.rsvx:not([style*="none"])');const v=[...document.querySelectorAll('.rsvx,#pin-reserve')].find(x=>getComputedStyle(x).display!=='none');if(v)scrollTo({top:v.getBoundingClientRect().top+scrollY-76,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});return}
 open()});
hd.querySelector('.rmx').addEventListener('click',close);
R.addEventListener('click',e=>{if(e.target===R||e.target.classList.contains('bwrap'))close()});
document.addEventListener('keydown',e=>{if(!R.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='Tab'){const f=[...R.querySelectorAll('button,input,select,a[href]')].filter(x=>x.offsetParent);if(!f.length)return;const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
F.addEventListener('submit',()=>{if(modal())setTimeout(close,400)});
if(location.hash==='#reserve'&&modal())open();
});
"""

# 12/17 Liz "we need to do something here as well" (the ring on the Watch Breaks 101 CTA):
# the rip clip plays inside giant BREAKS 101 letters. ?cta101=ring = the ring pin.
MOCKCSS += r"""
html.mock:not(.ctaring101) #pin-cta{display:none!important}
html.ctaring101 #cta-vid{display:none!important}
#cta-vid{position:relative;background:var(--char,#1b1b1d);padding:clamp(70px,8vw,140px) var(--pad);text-align:center;overflow:hidden}
#cta-vid .kxc{position:relative;width:min(100%,1300px);margin:0 auto;transform:scale(var(--ks,1));opacity:var(--ko,1);will-change:transform}
#cta-vid canvas{display:block;width:100%;height:auto}
#cta-vid video{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
#cta-vid .wr{display:inline-flex;align-items:center;gap:7px;margin:clamp(14px,1.6vw,26px) 0 0;padding:7px 12px;border-radius:999px;background:#0A0A0C;border:1px solid #ffffff1f;font:700 10px var(--f-b);letter-spacing:.16em;color:#fff;text-transform:uppercase}
#cta-vid .wr i{width:7px;height:7px;border-radius:50%;background:var(--lime);animation:kxp 1.6s ease-in-out infinite}
@keyframes kxp{50%{opacity:.25}}
#cta-vid .kxt{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:clamp(16px,2vw,36px);margin-top:clamp(26px,3vw,48px)}
#cta-vid .tg{font:ultra-condensed 700 clamp(18px,1.5vw,30px) var(--f-c);color:var(--cyan);letter-spacing:.03em;text-transform:uppercase;margin:0}
#cta-vid .kxt p{margin:0;font-weight:300;color:#ffffffe6;font-size:max(14px,min(1.1vw,2vh,19px))}
#cta-vid .hgo{white-space:nowrap}
@media (max-width:760px){#cta-vid .kxt{flex-direction:column;gap:14px}}
"""
PIN2JS += r"""
if(/[?&]learn=ring/.test(location.search))document.documentElement.classList.add('learnring');if(/[?&]cta101=ring/.test(location.search))document.documentElement.classList.add('ctaring101');
addEventListener('DOMContentLoaded',()=>{const S=document.getElementById('cta-vid');if(!S)return;const C=S.querySelector('canvas'),VS=[...S.querySelectorAll('video')],V=VS[0],W=S.querySelector('.kxc'),x=C.getContext('2d');
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let fam='sans-serif',vis=false,raf=0,still=null,ready=false;
const probe=document.querySelector('h2.d');if(probe)fam=getComputedStyle(probe).fontFamily;
function size(){const w=W.clientWidth,dpr=Math.min(2,devicePixelRatio||1);const lines=['BREAKS','101'];
 x.font='900 100px '+fam;const m=Math.max(...lines.map(l=>x.measureText(l).width));const fs=Math.floor(100*w*.98/m);const lh=fs*.86;
 C.width=Math.round(w*dpr);C.height=Math.round((lh*2+fs*.06)*dpr);C.style.height=(C.height/dpr)+'px';C._fs=fs;C._lh=lh;C._dpr=dpr;draw()}
function text(){const d=C._dpr,fs=C._fs,lh=C._lh;x.font='900 '+fs*d+'px '+fam;x.textAlign='center';x.textBaseline='alphabetic';x.fillText('BREAKS',C.width/2,lh*d*.98);x.fillText('101',C.width/2,lh*2*d*.99)}
/* 12/17 Liz "more video clips - and remove the stroke": one clip per strip */function strips(){const n=C.width>C.height*3?6:3,w=C.width/n,T=strips.t||(strips.t=document.createElement('canvas'));T.width=C.width;T.height=C.height;const t=T.getContext('2d');for(let i=0;i<n;i++){const v=VS[i%VS.length],ok=v.readyState>=2,img=ok?v:still;if(!img||(!ok&&!(still&&still.complete)))continue;const iw=ok?v.videoWidth:still.naturalWidth,ih=ok?v.videoHeight:still.naturalHeight,r=Math.max(w/iw,C.height/ih),dw=iw*r,dh=ih*r;t.save();t.beginPath();t.rect(i*w,0,w+1,C.height);t.clip();t.drawImage(img,i*w+(w-dw)/2,(C.height-dh)/2,dw,dh);t.restore()}x.drawImage(T,0,0)}
function draw(){if(!C._fs)return;x.globalCompositeOperation='source-over';x.clearRect(0,0,C.width,C.height);x.fillStyle='#fff';text();x.globalCompositeOperation='source-in';
 strips();
 x.globalCompositeOperation='source-atop';const g=x.createLinearGradient(0,0,0,C.height);g.addColorStop(0,'rgba(2,240,248,.18)');g.addColorStop(1,'rgba(1,130,253,.28)');x.fillStyle=g;x.fillRect(0,0,C.width,C.height);
 x.globalCompositeOperation='source-over'}
function loop(){draw();if(vis&&!RM)raf=requestAnimationFrame(loop)}
still=new Image();still.src=S.dataset.still;still.onload=draw;
document.fonts.ready.then(()=>{size();ready=true});addEventListener('resize',()=>{if(ready)size()});
new IntersectionObserver(es=>{vis=es[0].isIntersecting;cancelAnimationFrame(raf);if(vis){if(!RM){VS.forEach(v=>{if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})});loop()}else draw()}else VS.forEach(v=>v.pause())},{threshold:.05}).observe(S);
if(!RM){const f=()=>{const r=S.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight-r.top)/(innerHeight*.9)));const e=1-Math.pow(1-p,3);W.style.setProperty('--ks',(1.25-.25*e).toFixed(3));W.style.setProperty('--ko',Math.min(1,p*1.6).toFixed(3))};addEventListener('scroll',f,{passive:true});f()}
});
"""
MI = '<style>' + open('mi.css').read() + open('cl.css').read() + PIN2CSS + MOCKCSS + '</style><script>' + PIN2JS + 'if(/[?&]cl=old/.test(location.search))document.body.classList.add("clold");if(/[?&]cl=v1/.test(location.search))document.body.classList.add("clv1");if(/[?&]rs=wide/.test(location.search))document.body.classList.add("rswide");if(/[?&]by=old/.test(location.search))document.body.classList.add("byold");if(!/[?&]fmt=old/.test(location.search))document.body.classList.add("fmth");if(/[?&]band=old/.test(location.search))document.body.classList.add("bandold");if(!/[?&]sub=old/.test(location.search))document.body.classList.add("subbebas");' + open('cl.js').read() + '</script><script>' + open('mi.js').read() + '</script>'
_t=open('template.html').read();LAZYFIX=_t[_t.index('<head>')+6:_t.index('</script>',_t.index('<head>'))+9]  # 12/18: viewer lazy-image fix, same as homepage
assert 'no longer loads lazy' in LAZYFIX
def page(slug, title, body, extra_js='', cls=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{LAZYFIX}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Swish Breaks Site C3</title>{icons}
<meta name="robots" content="noindex,nofollow">
{fonts}
<style>{css}{PCSS}{HDCSS}{HRCSS}{HXCSS}</style>
<script>if(/[?&]navtype=old/.test(location.search))document.documentElement.classList.add('navold')</script><script>if(/[?&]nav=chev/.test(location.search))document.documentElement.classList.add('navchev')</script>
<script>/* 12/17 Liz: type = Poppins + Science Gothic, Tungsten for eyebrows. Bebas Neue / Barlow Condensed (from Option B) removed; ?type=old brings them back */if(/[?&]type=old/.test(location.search)){{document.documentElement.classList.add('typeold');const l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow+Condensed:wght@600;700&display=swap';document.head.appendChild(l)}}</script>
</head>
<body class="ip ip-{slug} {cls}">
<script>if(/[?&]hs=old/.test(location.search))document.body.classList.add('hsold')</script>
<script>if(/[?&]hbg=ink/.test(location.search))document.body.classList.add('hbgink')</script>
<script>/* 12/17 Liz: Andrew does not like repeating text. Marquees + rotating text rings hidden on these pages; ?rep=on brings them back */if(!/[?&]rep=on/.test(location.search))document.body.classList.add('norep')</script><style>.norep .mq,.norep .ring{{display:none!important}}</style>
<script>{{const m=location.search.match(/[?&]hd=([abc]|old)/),v=m?m[1]:'old';if(v!=='old')document.body.classList.add('hd'+v);const h=location.search.match(/[?&]hero=([a-f]|old)/),hv=h?h[1]:('{slug}'==='watch'?'d':'a');if(hv&&hv!=='old')document.body.classList.add('hr'+hv);if(/[?&]story=old/.test(location.search))document.body.classList.add('sold');if(/[?&]team=(old|cards)/.test(location.search))document.body.classList.add('told');if(/[?&]pp=old/.test(location.search))document.body.classList.add('pold');const rl=location.search.match(/[?&]reel=(index|mosaic|cards|frame)/);document.body.classList.add('r'+(rl?rl[1]:'index'))}}</script>
{nav(slug)}
<div id="page">
{body}
{footer}
</div>
<div id="soon" role="status" aria-live="polite"></div>
{JS}{extra_js}{EGG}{MI}
</body>
</html>'''

def mq(words):
    one = ''.join(f'<span><em>{e(w)}</em><i></i></span>' for w in words)
    return f'<div class="mq" aria-hidden="true"><div class="mqt">{one}{one}</div></div>'

def tag(txt, pos='right:var(--pad);top:110px'):
    return f'<div class="tag" style="{pos}">{txt}</div>'

def hero(img, over, l1, l2, sub='', cta='', kick=('', ''), pos='center 35%', extra=''):
    k = f'<div class="kick" aria-hidden="true">{kick[0]} <i></i> {kick[1]}</div>' if kick[0] else ''
    return f'''<header class="hero" id="top">
  <div class="par"><div class="slides"><div class="slide on"><div class="ph" style="background-image:url({img});background-position:{pos}"></div></div></div></div>
  <div class="sh"></div><div class="wash"></div>
  <svg class="border" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="bgrad" x1="0" x2="1"><stop stop-color="#0182FD"/><stop offset="1" stop-color="#02F0F8"/></linearGradient></defs><rect x="0" y="0" width="100%" height="100%" rx="18" pathLength="1"/></svg>
  {k}
  <div class="cnt"><p class="over">{over}</p><h1 class="d" style="--n:{len(l2)};--nd:{round(sum(.55 if ch in " il.,'’!I" else 1 for ch in l2),2)}"><span>{l1}</span><span>{l2}</span></h1>{f'<p class="sub">{sub}</p>' if sub else ''}{f'<div class="cta">{cta}</div>' if cta else ''}</div>
  {HXM}
  {extra}
</header>{HXJS}'''

def band(img, inner, pos='center 30%', sid=''):
    return f'<section class="pband"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><div class="band" style="background-image:url({img});background-position:{pos}"></div><div class="bwrap">{inner}</div></section>'

def ring(txt, pid='circ2'):
    return f'<div class="ring"><svg viewBox="0 0 600 600" aria-hidden="true"><defs><path id="{pid}" d="M300,300 m-262,0 a262,262 0 1,1 524,0 a262,262 0 1,1 -524,0"/></defs><text><textPath href="#{pid}">{txt}</textPath></text></svg></div>'
RING = '<div class="ring"><svg viewBox="0 0 600 600" aria-hidden="true"><defs><path id="circ" d="M300,300 m-262,0 a262,262 0 1,1 524,0 a262,262 0 1,1 -524,0"/></defs><text><textPath href="#circ">SWISH BREAKS · BIG HITS · SWISH BREAKS · BIG HITS · SWISH BREAKS · BIG HITS ·</textPath></text></svg></div>'

# ---------------- WATCH ----------------
FACE = {'Zuck': 'zuck', 'Lese': 'lese', 'Splatt': 'splat', 'Chef': 'chef', 'Smalls': 'smalls', 'Rosey': 'rosey', 'Coop': 'coop',
        'Country': 'big-country', 'Witz': 'witz', 'Vandy': 'vandy', 'Will': None, 'Amaan': 'amaan', 'Vin': 'vin', 'Mr.C': 'mr-c', 'RC': 'rc',
        'Zeus': 'zeus', 'Slice': 'slice', 'BT': 'bt', 'JB': 'jb', 'Kenny': 'kenny', 'Squintz': None, 'Fife': 'fife', 'Donzy': 'donzy',
        'Deuce': 'deuce', 'Mads': 'mads', 'Moose': 'moose', 'Jayo': None, 'Cowboy': 'cowboy', 'Lasky': 'lasky', 'Trix': 'trix',
        'Jordan': None, 'Jay': None, 'Clover': 'clover', 'Nate': 'nate-dawg', 'Joey': 'joey', 'Breezy': 'breezy', 'Zone': 'zone',
        'Mintz': 'mintz', 'BtOmZz': 'btomz', 'T-rose': 't-rose', 'Saint': None, 'Mikey': 'mikey', 'ChiChi': 'chichi'}
CC = {'breaks': '#04a5fe', 'hits': '#df7d00', 'poke': '#fbed00', 'smash': '#f84602', 'bats': '#57fc05', 'rips': '#5d34f3', 'grails': '#e4eac8'}
WN, FL, TT = 'Whatnot', 'Fanatics Live', 'TikTok'
CARDS = [
 ['Swish Breaks', 'breaks', WN, 'breaks-wn', 'breaks.mp4', 'Zuck, Lese, Splatt, Chef, Smalls, Rosey, Coop', 'The largest wax breaks in the industry across every category, with the biggest hits and nonstop energy all day and all night.', '11am ET - 2am ET'],
 ['Swish Hits', 'hits', WN, 'hits-wn', 'hits.mp4', 'Country, Witz, Vandy', 'Condensed player breaks and team breaks of every new release to hit the market, Basketball, Football, College Football, Baseball, Tennis, and so much more!', '10 AM ET - 1:00 AM ET.'],
 ['Swish Poke', 'poke', WN, 'poke-wn', 'poke.mp4', 'Will, Amaan, Vin', 'Pokemon Team Type breaks 33-Spots', '10 AM ET - 1:00 AM ET.'],
 ['Swish Smash', 'smash', WN, 'smash-wn', 'smash.mp4', 'Mr.C, RC', 'Condensed character breaks and movie breaks of all entertainment products in the hobby; Disney, Marvel, Spongebob and so much more.', '6PM ET - 2 AM ET'],
 ['Swish Bats', 'bats', FL, 'bats-fl', 'bats.mp4', 'Zeus, Slice, BT, JB, Kenny, Squintz', 'The home of baseball breaking on Fanatics Live, from Topps Flagship and Chrome to Bowman prospect chases, with the hottest rookies and autos all day long.', '8am ET - 2 AM ET'],
 ['Swish Breaks', 'breaks', FL, 'breaks-fl', 'breaks.mp4', 'Fife, Donzy, Deuce, Mads, Moose, Jayo', 'Round-the-clock breaks loaded with some of the most premium slabs in the hobby, across every sport, on the most elevated repack stream on Fanatics Live!', '11 AM ET - 3:30 AM ET.'],
 ['Swish Breaks', 'breaks', TT, 'breaks-tt', 'breaks.mp4', 'Cowboy, Lasky, Trix, Jordan, Jay', 'Team breaks of the biggest/newest product releases specializing in Basketball, Football, and Baseball', '10 AM ET - 3:30 AM ET.'],
 ['Swish Rips', 'rips', TT, 'rips-tt', 'rips.mp4', 'Clover, Nate, Joey', 'Condensed player breaks of the biggest/newest product releases specializing in Basketball, Football, and Baseball', '10 AM ET - 3:30 AM ET.'],
 ['Swish Grails', 'grails', TT, 'grails-tt', None, 'Breezy, Zone, Mintz, BtOmZz', 'Premium slab repacks running 20 hours a day, 7 days a week, covering every sport and category on the most elevated repack stream on TikTok!', '10 AM ET - 3:30 AM ET.'],
 ['Swish Poke', 'poke', TT, 'poke-tt', 'poke.mp4', 'T-rose, Saint, Mikey, ChiChi', '250-spot character breaks featuring sets like 151, Prismatic Evolutions, Ascended Heroes, 30th Anniversary + more', '10 AM ET - 3:30 AM ET.'],
]
# 12/18 Page Copy doc update: Grails TikTok card added (doc order, between Rips and Poke TT), so Watch now has 10 channels. Grails has a cover but no clip. Breaks WN, Bats FL and Breaks FL “What we break” = new doc copy. Homepage still shows 9.
# 12/16 Liz: 9 channels. Matches the homepage's 9 tiles (Breaks x3, Bats, Hits, Rips, Smash, Poke x2). The Page Copy doc also has a Swish Grails TikTok card; kept here, unused, until Swish confirms.
GRAILS = ['Swish Grails', 'grails', TT, 'grails-tt', None, 'Breezy, Zone, Mintz, BtOmZz', None, '10 AM ET - 3:30 AM ET.']
NCH = len(CARDS)
PFK = {WN: 'wn', FL: 'fl', TT: 'tt'}
def ini(n): return re.sub('[^A-Za-z]', '', n)[:2].upper()
# 12/17 Liz: crew faces work like the homepage: hover (tap on phones) grows the face and shows name + handle.
# Handles come from the homepage streamer data in template.html (from Swish's streamer spreadsheet); no handle there = "Handle needed".
HANDLE = {m[0]: m[1] for m in re.findall(r"\['([^']{1,20})','(@[^']*)'", open('template.html', encoding='utf-8').read())}
HALIAS = {'Country': 'Big Country', 'Mr.C': 'Mr. C', 'Splatt': 'Splat', 'Nate': 'Natedawg', 'T-rose': 'T-Rose'}
def face(n):
    f = FACE.get(n)
    h = HANDLE.get(HALIAS.get(n, n)) or HANDLE.get(n)
    inner = f'<img src="assets/faces3/{f}.jpg" alt="" loading="lazy">' if f else f'<b>{ini(n)}</b>'
    tip = f'<i class="tip"><b>{e(n)}</b>{e(h) if h else "<u>Handle needed</u>"}{"" if f else "<u>Headshot needed</u>"}</i>'
    return f'<span class="hf" tabindex="0" role="img" aria-label="{e(n)}{", " + e(h) if h else ""}">{inner}{tip}</span>'  # span, not button: these sit inside the spread's card buttons
HFCSS = r"""/* 12/17 crew faces like the homepage (.cf): hover = grow + cyan ring + name/handle tip */
.crewrow .hf{position:relative;flex:0 0 auto;width:clamp(30px,2.05vw,46px);height:clamp(30px,2.05vw,46px);border-radius:50%;border:2px solid var(--char,#1b1b1d);margin:0 0 0 -8px;padding:0;background:#2f2f34;color:#fff;cursor:default;z-index:1;transition:transform .3s cubic-bezier(.34,1.56,.64,1),border-color .25s;font:600 10px var(--f-b)}
.crewrow>.hf:first-child{margin-left:0;transform-origin:0 50%}
.crewrow .hf img{width:100%!important;height:100%!important;margin:0!important;border:0!important;border-radius:50%;object-fit:cover;display:block;background:none}
.crewrow .hf>b{display:grid;place-items:center;width:100%;height:100%;font-weight:600}
.crewrow .hf:hover,.crewrow .hf:focus-visible,.crewrow .hf.on{transform:scale(1.4);z-index:6;border-color:var(--cyan);outline:none}
.hf .tip{position:absolute;bottom:calc(100% + 6px);left:-2px;display:block;font-style:normal;text-align:left;white-space:nowrap;background:var(--cyan);color:var(--ink,#0b0b0c);border-radius:8px;padding:5px 8px;font:500 8px/1.3 var(--f-b);letter-spacing:.02em;opacity:0;transform:translateY(4px);transition:opacity .2s,transform .2s;pointer-events:none;text-transform:none}
.hf .tip b{display:block;font-weight:700;font-size:9px}.hf .tip u{display:block;text-decoration:none;font-style:italic}
.hf:hover .tip,.hf:focus-visible .tip,.hf.on .tip{opacity:1;transform:none}
.kb .crewrow .hf{width:11cqw;height:11cqw;margin-left:-3cqw}.kb .crewrow>.hf:first-child{margin-left:0}
@media (prefers-reduced-motion:reduce){.crewrow .hf,.hf .tip{transition:none}}
"""
def tile(c):
    n, k, pf, cov, vid, br, what, live = c
    names = [x.strip() for x in br.split(',')]
    nm = ' · '.join(e(x) if FACE.get(x) else f'{e(x)}<i>*</i>' for x in names)
    return f'''<article class="c cov" style="--cc:{CC[k]}" data-pf="{PFK[pf]}"{f' data-v="assets/ch/{vid}"' if vid else ''}>
<div class="im"><img src="assets/ch/cover/{cov}.webp" alt="{e(n)} crew, live on {pf}" loading="lazy">{'<video muted loop playsinline preload="none"></video>' if vid else ''}</div>
<div class="plat">{pf}</div><h3>{e(n)}</h3>
<div class="crewrow">{''.join(face(x) for x in names)}</div><p class="names">{nm}</p>
<dl><dt class="dt">What we break</dt><dd>{e(what) if what else NEED()}</dd><dt class="dt">Usually live</dt><dd>{e(live)}</dd></dl>
<div class="pf"><a class="one" href="#" data-soon="Opens {e(n)} on {pf}">Watch on {pf}<i>↗</i></a></div></article>'''

def hm(t):
    m = re.match(r'\s*(\d{1,2})(?::(\d\d))?\s*([AaPp][Mm])', t)
    h, mi, ap = int(m.group(1)), int(m.group(2) or 0), m.group(3).lower()
    return (h % 12 + (12 if ap == 'pm' else 0)) * 60 + mi
def span(live):
    a, b = [x.strip() for x in live.split('-')]
    s0, e0 = hm(a), hm(b)
    return s0, e0 + 1440 if e0 <= s0 else e0
AX0, AXL = 8 * 60, 20 * 60   # axis runs 8 AM to 4 AM New York time
def pct(m): return max(0, min(100, (m - AX0) / AXL * 100))
def sp(i, c):
    n, k, pf, cov, vid, br, what, live = c
    names = [x.strip() for x in br.split(',')]
    nm = ' · '.join(e(x) if FACE.get(x) else f'{e(x)}<i>*</i>' for x in names)
    return f'''<div class="sp" data-i="{i}" style="--cc:{CC[k]}" hidden>
<div class="c cov in" style="--cc:{CC[k]}"><div class="im"><b class="zp" aria-hidden="true"></b><img src="assets/ch/cover/{cov}.webp" alt="{e(n)} crew, live on {pf}">{f'<video muted loop playsinline preload="none" data-src="assets/ch/{vid}"></video>' if vid else ''}</div></div>
<div class="spi"><div class="plat">{pf}</div><h3>{e(n)}</h3><div class="st"><span class="ldot"></span><b class="stt"></b><span class="stu"></span></div>
<div class="crewrow">{''.join(face(x) for x in names)}</div><p class="names">{nm}</p>
<dl><dt class="dt">What we break</dt><dd>{e(what) if what else NEED()}</dd><dt class="dt">Usually live</dt><dd>{e(live)}</dd></dl>
<a class="hgo" href="#" data-soon="Opens {e(n)} on {pf}"><span>Watch on {pf}</span><i aria-hidden="true">↗</i></a></div></div>'''
def lr(i, c):
    n, k, pf, cov, vid, br, what, live = c
    s0, e0 = span(live)
    return (f'<button class="lr" type="button" aria-pressed="false" data-i="{i}" data-pf="{PFK[pf]}" data-e="{e0}" style="--cc:{CC[k]}">'
            f'<img src="assets/ch/cover/{cov}.webp" alt="" loading="lazy"><span class="ln"><b>{e(n)}</b><em>{pf}</em></span>'
            f'<span class="tk" title="Usually live {e(live)}"><i style="left:{pct(s0):.2f}%;width:{pct(e0) - pct(s0):.2f}%"></i></span><span class="ls"></span>'
            f'<span class="lf crewrow">{"".join(face(x) for x in [y.strip() for y in br.split(",")])}</span><span class="la" aria-hidden="true">→</span></button>')
AXT = ['8A', '10A', '12P', '2P', '4P', '6P', '8P', '10P', '12A', '2A', '4A']
BOARD = (f'<div class="lbv-only"><div class="amb" aria-hidden="true"><i></i><i></i></div><div class="lbw"><aside class="stage" aria-live="polite">{"".join(sp(i, c) for i, c in enumerate(CARDS))}</aside>'
         f'<div class="sched"><div class="axis" aria-hidden="true"><span></span><span></span><span class="ax">{"".join(f"<span style=left:{j * 10}%>{t}</span>" for j, t in enumerate(AXT))}</span><span></span></div>'
         f'<div class="rows">{"".join(lr(i, c) for i, c in enumerate(CARDS))}</div><div class="nowl" hidden><span>NOW</span></div></div></div>'
         f'<p class="lbnote">Based on each channel’s usual hours, New York time.</p></div>')
PFB = ''.join(f'<button class="pft" type="button" aria-pressed="{str(i == 0).lower()}" data-f="{k}">{n} <em>{c}</em></button>'
              for i, (k, n, c) in enumerate([('all', 'ALL', NCH)] + [(PFK[p], p.upper(), sum(c[2] == p for c in CARDS)) for p in (WN, FL, TT)]))
def ccdata(c):
    n, k, pf, cov, vid, br, what, live = c
    names = [x.strip() for x in br.split(',')]
    nm = ' · '.join(e(x) if FACE.get(x) else f'{e(x)}<i>*</i>' for x in names)
    return n, k, pf, cov, vid, names, nm, what, live
def media(cov, vid, n, pf, auto=False):
    v = f'<video muted loop playsinline preload="none" data-src="assets/ch/{vid}"></video>' if vid else ''
    return f'<img src="assets/ch/cover/{cov}.webp" alt="{e(n)} crew, live on {pf}" loading="lazy">{v}'
def info(n, pf, names, nm, what, live, k):
    return (f'<div class="plat" style="color:{CC[k]}">{pf}</div><h3>{e(n)}</h3><div class="crewrow">{"".join(face(x) for x in names)}</div>'
            f'<p class="names">{nm}</p><dl><dt class="dt">What we break</dt><dd>{e(what) if what else NEED()}</dd><dt class="dt">Usually live</dt><dd>{e(live)}</dd></dl>'
            f'<a class="hgo" href="#" data-soon="Opens {e(n)} on {pf}"><span>Watch on {pf}</span><i aria-hidden="true">↗</i></a>')
FEED = ''.join((lambda n, k, pf, cov, vid, names, nm, what, live: f'''<article class="fs" style="--cc:{CC[k]}"><div class="fbg" style="background-image:url(assets/ch/cover/{cov}.webp)"></div>
<div class="fl"><div class="fn">{i + 1:02d} <i>/ {NCH:02d}</i></div><div class="plat" style="color:{CC[k]}">{pf}</div><h3>{e(n)}</h3><a class="hgo" href="#" data-soon="Opens {e(n)} on {pf}"><span>Watch on {pf}</span><i aria-hidden="true">↗</i></a></div>
<div class="fph c cov in" style="--cc:{CC[k]}"><div class="im">{media(cov, vid, n, pf)}</div></div>
<div class="fr"><div class="crewrow">{"".join(face(x) for x in names)}</div><p class="names">{nm}</p><dl><dt class="dt">What we break</dt><dd>{e(what) if what else NEED()}</dd><dt class="dt">Usually live</dt><dd>{e(live)}</dd></dl></div></article>''')(*ccdata(c)) for i, c in enumerate(CARDS))
DFEED = ''.join((lambda n, k, pf, cov, vid, names, nm, what, live: f'''<article class="fs ds" data-pf="{PFK[pf]}" style="--cc:{CC[k]}"><div class="fbg" style="background-image:url(assets/ch/cover/{cov}.webp)"></div>
<div class="fl"><div class="fn">{i + 1:02d} <i>/ {NCH:02d}</i></div>{info(n, pf, names, nm, what, live, k)}</div>
<div class="fph c cov in" style="--cc:{CC[k]}"><div class="im">{media(cov, vid, n, pf)}</div></div></article>''')(*ccdata(c)) for i, c in enumerate(CARDS))
DRAIL = ''.join((lambda n, k, pf, cov, vid, names, nm, what, live: f'<button class="dr" type="button" style="--cc:{CC[k]}" data-i="{i}" data-pf="{PFK[pf]}"><span class="im">{media(cov, vid, n, pf)}</span><span class="dn"><b><s>{e(n.split()[0])}</s> {e(" ".join(n.split()[1:]))}</b><em>{pf}</em></span></button>')(*ccdata(c)) for i, c in enumerate(CARDS))
# 12/17 Liz: channels as alternating rows (her reference: eyebrow, big headline, bold line, copy, button beside a tall rounded photo), every other one flipped. Default; ?watch=feed = the feed + guide
def zrow(i, c):
    n, k, pf, cov, vid, names, nm, what, live = ccdata(c)
    w = n.split()
    return (f'<article class="zr" data-pf="{PFK[pf]}" style="--cc:{CC[k]}"><div class="ztx">'
            f'<div class="zey"><span class="zn">{i + 1:02d}</span>{pf}</div>'
            f'<h2 class="d">{e(w[0])}<br><span>{e(" ".join(w[1:]))}</span></h2>'
            f'<p class="zw">{e(what) if what else NEED()}</p>'
            f'<div class="zcr"><div class="crewrow">{"".join(face(x) for x in names)}</div><p class="names">{nm}</p></div>'
            f'<p class="zl"><b>Usually live</b> {e(live)}</p>'
            f'<a class="hgo" href="#" data-soon="Opens {e(n)} on {pf}"><span>Watch on {pf}</span><i aria-hidden="true">↗</i></a></div>'
            f'<figure class="zph"><div class="im">{media(cov, vid, n, pf)}</div><span class="zpl">{pf}</span></figure></article>')
ZROWS = ''.join(zrow(i, c) for i, c in enumerate(CARDS))
ZCSS = r"""body:not(.zzw) .zz-only{display:none!important}
.zzw .lbv-only,html body.zzw .chs.gridv{display:none!important}
.zz{display:flex;flex-direction:column}
.zr{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;column-gap:clamp(40px,6vw,120px);min-height:calc(100vh - 76px);min-height:calc(100svh - 76px);padding:min(3vw,5vh) 0;box-sizing:border-box;border-top:1px solid rgba(255,255,255,.08)}
.zr:first-child{border-top:0}
.zr.flip{grid-template-columns:auto minmax(0,1fr)}.zr.flip .zph{order:-1}
.zr[hidden]{display:none}
.ztx{max-width:36em}
.zey{display:flex;align-items:center;gap:12px;font:400 clamp(14px,1.1vw,20px)/1 'Bebas Neue',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--cc)}
.zey .zn{color:#fff;opacity:.45}
.zr h2.d{margin:min(1.2vw,1.8vh) 0 min(1.4vw,2.2vh)}
.zr h2.d span{color:var(--cc)}
.zw{font-weight:600;font-size:max(15px,min(1.35vw,2.4vh,24px));line-height:1.4;margin:0 0 min(1.8vw,2.8vh);max-width:28em}
.zcr{display:flex;align-items:center;gap:14px;margin:0 0 min(1.2vw,1.8vh)}
.zcr .crewrow{margin:0}
.zcr .names{margin:0;font:ultra-condensed 700 clamp(12px,.85vw,15px)/1.35 var(--f-c);letter-spacing:.05em;text-transform:uppercase;opacity:.75}.zcr .names i{font-style:normal;color:var(--lime)}
.zl{margin:0 0 min(2.2vw,3.4vh);font-weight:300;font-size:max(14px,min(1.05vw,1.9vh,18px));opacity:.85}.zl b{font-weight:600;margin-right:6px}
.zph{position:relative;margin:0;height:min(44vw,72vh);aspect-ratio:2/3;border-radius:clamp(18px,1.6vw,30px);overflow:hidden;background:#111;box-shadow:0 30px 80px -30px color-mix(in srgb,var(--cc) 55%,transparent)}
.zph .im,.zph img,.zph video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.zph img,.zph video{transform:scale(1.07);transition:transform .8s cubic-bezier(.2,.7,.2,1)}.zr:hover .zph img,.zr:hover .zph video{transform:scale(1.11)}
.zph video{opacity:0;transition:opacity .4s}.zph video.pl{opacity:1}
.zph .zpl{position:absolute;left:14px;bottom:14px;padding:7px 12px;border-radius:99px;background:rgba(10,10,12,.72);backdrop-filter:blur(6px);font:ultra-condensed 700 11px var(--f-c);letter-spacing:.12em;text-transform:uppercase}
@media (max-width:760px){.zr,.zr.flip{grid-template-columns:1fr;row-gap:22px;min-height:0;padding:44px 0}.zr .zph,.zr.flip .zph{order:-1;height:auto;width:100%;aspect-ratio:4/5}.zcr{flex-direction:column;align-items:flex-start;gap:10px}}
@media (prefers-reduced-motion:reduce){.zph img{transition:none}.zr:hover .zph img{transform:none}}
/* 12/17 Liz "names wont be there then": hovering a face shows the name + handle, so the written name list next to the faces is gone. ?crewnames=on = back */
html:not(.crewnames) .zcr .names{display:none}
/* 12/17 Liz "spacing on these": channel rows had the copy hard left and the photo hard right. Pair now sits centred with a set gap */
@media (min-width:761px){.zr{grid-template-columns:fit-content(560px) auto;justify-content:center;column-gap:clamp(64px,7vw,140px)}.zr.flip{grid-template-columns:auto fit-content(560px)}}
/* 12/17 Liz "spacing": the What's a break? CTA had the copy hard left and the card hard right with a wide gap. Pair now sits centred with a set gap. ?cta=wide = before */
@media (min-width:1201px){html:not(.ctawide):not(.ctaring) .wcta{grid-template-columns:auto auto;justify-content:center;column-gap:clamp(64px,7vw,140px)}html:not(.ctawide):not(.ctaring) .wcta>div:first-child{container-type:normal}html:not(.ctawide):not(.ctaring) .wcta h2{font-size:min(4.6vw,104px)}}
"""
SPREAD = ''.join((lambda n, k, pf, cov, vid, names, nm, what, live: f'''<button class="kc" type="button" style="--cc:{CC[k]};--i:{i}" data-i="{i}"><span class="kin"><span class="kf"><span class="im">{media(cov, vid, n, pf)}</span></span><span class="kb">{info(n, pf, names, nm, what, live, k).replace('<a class="hgo"', '<span class="hgo"').replace('</a>', '</span>')}</span></span></button>''')(*ccdata(c)) for i, c in enumerate(CARDS))
SCSS = r'''.spread .plat{font:ultra-condensed 700 clamp(11px,.8vw,14px) var(--f-c);letter-spacing:.12em;text-transform:uppercase}
.spread .names{font:ultra-condensed 700 clamp(12px,.8vw,15px)/1.35 var(--f-c);letter-spacing:.05em;text-transform:uppercase;opacity:.8;margin:0 0 18px}.spread .names i{font-style:normal;color:var(--lime)}
.spread dl{margin:0}.spread dd{margin:0 0 14px;font-weight:300;line-height:1.5;opacity:.9}
.spread .im{position:relative;display:block;aspect-ratio:9/16;border-radius:12px;overflow:hidden;background:#000}
.spread .im img,.spread .im video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
/* C · card spread */
.spread{position:relative;height:min(86vh,860px);overflow:clip;background:radial-gradient(50% 60% at 50% 100%,#0182FD33,#0000 70%),var(--ink)}
.kc{container-type:inline-size;position:absolute;left:50%;bottom:9%;width:clamp(150px,12vw,230px);aspect-ratio:9/16;margin-left:calc(clamp(150px,12vw,230px)/-2);padding:0;border:0;background:none;color:#fff;cursor:pointer;transform-origin:50% 160%;transform:rotate(calc((var(--i) - 4)*7deg));transition:transform .7s var(--ease),z-index 0s;perspective:1400px;z-index:1}
.kc:hover{z-index:4;transform:rotate(calc((var(--i) - 4)*7deg)) translateY(-40px)}
.kin{position:absolute;inset:0;transform-style:preserve-3d;transition:transform .9s var(--ease)}
.kf,.kb{position:absolute;inset:0;backface-visibility:hidden;border-radius:12px}
.kf .im{height:100%;box-shadow:0 0 0 1px #ffffff26,0 20px 40px #000a}
.kb{transform:rotateY(180deg);background:linear-gradient(160deg,#1a1a20,#0c0c0f);box-shadow:0 0 0 2px var(--cc),0 0 60px -10px var(--cc);padding:9cqw 8cqw;text-align:left;overflow:hidden;display:flex;flex-direction:column}
.kb .plat{font-size:4.6cqw}.kb h3{font:900 10cqw/1 var(--f-d);text-transform:uppercase;margin:3cqw 0 5cqw}.kb .crewrow{margin-bottom:3cqw}.kb .crewrow img,.kb .crewrow span{width:11cqw;height:11cqw;margin-left:-3cqw;font-size:4cqw}.kb .names{font-size:4.6cqw;margin-bottom:5cqw}.kb dl{margin:0 0 4cqw}.kb .dt{font-size:4.2cqw}.kb dd{font-size:4.8cqw;margin-bottom:4cqw}.kb dd:last-of-type{display:none}.kb dt:last-of-type{display:none}.kb .need{font-size:3.8cqw;padding:1.2cqw 3cqw;letter-spacing:.08em}.kb .hgo{height:15cqw;padding:0 6cqw;gap:3cqw;font-size:4.4cqw;margin-top:auto;align-self:flex-start}
.spread.has .kc:not(.on){opacity:.25}
.kc.on{z-index:5;transform-origin:50% 50%;transform:translateY(-15vh) scale(1.6)}
.kc.on .kin{transform:rotateY(180deg)}
.khint{position:absolute;left:50%;top:40px;transform:translateX(-50%);font:ultra-condensed 700 11px var(--f-c);letter-spacing:.16em;text-transform:uppercase;opacity:.7;white-space:nowrap}
.wsp{height:min(62vh,620px)}.wsp .kc.on{transform:translateY(-6vh) scale(1.45)}.wsp .khint{top:10px}.ip .wcta{padding-bottom:clamp(20px,2vw,40px)}html:not(.spreadon) .wsp{display:none}
/* 12/16 Liz: closing CTA art = the "Break now. Brag later." card pull from the original Swish build (repo root index.html / styles.css), same assets and 6 s loop; card behind = the Jalen Brunson card from the Big Hits set, as in Liz’s 12/16 recording (the repo copy has Jared McCain). ?cta=ring = the ring */
@media (min-width:761px) and (max-width:1200px){html:not(.ctaring) .wcta{grid-template-columns:1fr}.wcta .bnw{justify-self:start}}
html:not(.ctaring) .wcta .wring{display:none}html.ctaring .wcta .bnw{display:none}
.breaknow{--u:clamp(.5px,calc(100vw / 2600),.75px);position:relative;width:calc(1000*var(--u));height:calc(661.123*var(--u));margin-right:calc(-60*var(--u))}
.breaknow>*,.breaknow__slide>*,.breaknow__pull>*{position:absolute}
.breaknow__pull{left:calc(238*var(--u));top:0;width:calc(500*var(--u));height:100%;animation:pullLeft 6s cubic-bezier(.65,0,.35,1) infinite}
.breaknow__slide{left:calc(238*var(--u));top:0;width:calc(524*var(--u));height:100%;animation:pullRight 6s cubic-bezier(.65,0,.35,1) infinite}
@keyframes pullLeft{0%,20%{transform:none}30%,70%{transform:translateX(calc(-238*var(--u)))}80%,100%{transform:none}}
@keyframes pullRight{0%,20%{transform:none}30%,70%{transform:translateX(calc(228*var(--u)))}80%,100%{transform:none}}
.breaknow:not(.is-inview)>*{animation-play-state:paused}
.breaknow__panel{left:0;top:0;width:calc(499.651*var(--u));height:calc(661.123*var(--u))}
.breaknow__photo{left:calc(22.74*var(--u));top:calc(19.3*var(--u));width:calc(452*var(--u));height:calc(613.1*var(--u));overflow:hidden;-webkit-mask:url(assets/bn/imgRectangle12.svg) calc(2.469*var(--u)) calc(5.475*var(--u))/calc(449.162*var(--u)) calc(611.562*var(--u)) no-repeat;mask:url(assets/bn/imgRectangle12.svg) calc(2.469*var(--u)) calc(5.475*var(--u))/calc(449.162*var(--u)) calc(611.562*var(--u)) no-repeat}
.breaknow__photo img{width:100%;height:100%;object-fit:cover}
.breaknow__card{left:calc(24.05*var(--u));top:0;width:calc(499.966*var(--u));height:calc(661.123*var(--u));filter:drop-shadow(calc(-14*var(--u)) 0 calc(36*var(--u)) rgba(0,0,0,.55))}
.breaknow__logo{left:calc(88.66*var(--u));top:calc(130.3*var(--u));width:calc(370.724*var(--u));height:calc(400.501*var(--u))}
.breaknow__corner{left:calc(221*var(--u));top:calc(254*var(--u));width:calc(58*var(--u));height:calc(58*var(--u))}
.breaknow__text,.ip .wcta p.breaknow__text{left:calc(259*var(--u));max-width:none;opacity:1;top:calc(297*var(--u));margin:0;font-family:"Science Gothic","Arial Black",sans-serif;font-stretch:75%;font-weight:700;font-size:calc(33.97*var(--u));line-height:1.15;letter-spacing:0;color:#fff;-webkit-text-size-adjust:none;text-size-adjust:none}
.breaknow__text span{display:block;white-space:nowrap}.breaknow__text .c{color:#03eaff}
@media (prefers-reduced-motion:reduce){.breaknow__pull,.breaknow__slide{animation:none}.breaknow__pull{transform:translateX(calc(-238*var(--u)))}.breaknow__slide{transform:translateX(calc(228*var(--u)))}}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){.wcta .bnw{justify-self:start;order:2}.breaknow{--u:calc((100vw - 2*var(--pad))/1000);margin:0}}

@media (max-width:760px),(pointer:coarse) and (max-height:500px){
 .kc{width:28vw;margin-left:-14vw;transform-origin:50% 180%;transform:rotate(calc((var(--i) - 4)*6deg))}.kc.on{transform:translateY(-18vh) scale(2)} .wsp .kc.on{transform:translateY(-8vh) scale(1.9)}
}
'''
DCSS = r'''.dwrap .plat{font:ultra-condensed 700 clamp(11px,.8vw,14px) var(--f-c);letter-spacing:.12em;text-transform:uppercase}
.dwrap .names{font:ultra-condensed 700 clamp(12px,.8vw,15px)/1.35 var(--f-c);letter-spacing:.05em;text-transform:uppercase;opacity:.8;margin:0 0 18px}.dwrap .names i{font-style:normal;color:var(--lime)}
.dwrap dl{margin:0}.dwrap dd{margin:0 0 14px;font-size:var(--bt);font-weight:300;line-height:1.5;opacity:.9}
.dwrap .im{position:relative;display:block;aspect-ratio:9/16;border-radius:12px;overflow:hidden;background:#000}
.dwrap .im img,.dwrap .im video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.dwrap .im video{inset:auto;left:3.4%;top:2.1%;width:93.2%;height:95.8%;border-radius:4px;opacity:0;transition:opacity .4s}.dwrap .im video.pl{opacity:1}
.dwrap .fs{position:relative;height:100vh;scroll-snap-align:start;display:grid;align-items:center;gap:clamp(30px,4vw,90px);padding:80px var(--pad) 40px;overflow:hidden;isolation:isolate}
.dwrap .fbg{position:absolute;inset:-10%;z-index:-2;background:center/cover;filter:blur(70px) saturate(1.5);opacity:.5}
.dwrap .fs::after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(60% 70% at 50% 50%,#0000,#0A0A0Ccc)}
.dwrap .fph{height:min(74vh,760px);aspect-ratio:9/16;margin:0}.dwrap .fph .im{height:100%;box-shadow:0 0 0 2px var(--cc),0 0 100px -10px var(--cc),0 40px 90px #000c;transition:transform .8s var(--ease)}
.dwrap .fs:not(.vis) .fph .im{transform:scale(.92)}
.dwrap .fn{font:700 clamp(40px,4.4vw,96px)/1 var(--f-b);letter-spacing:-.03em;color:transparent;-webkit-text-stroke:1.5px var(--cc)}.dwrap .fn i{font-style:normal;font-size:.35em;-webkit-text-stroke:0;color:#ffffff80;letter-spacing:.06em}
.dwrap .fl h3{font:900 clamp(34px,3.8vw,84px)/.92 var(--f-d);text-transform:uppercase}
.dwrap .fl{transition:opacity .6s,transform .8s var(--ease)}.dwrap .fs:not(.vis) .fl{opacity:0;transform:translateX(-30px)}
.dwrap .fs[hidden],.dwrap .dr[hidden]{display:none}
/* Watch page: the feed runs edge to edge inside the channels section */
#channels .dwrap{margin:0 calc(var(--pad)*-1)}.fdw #channels .dwrap{margin:0}
body:not(.fdw) .fdw-only{display:none}
/* 12/16 Liz: no grey band between hero and feed: heading + filter live at the top of the guide */
.fdw #channels{padding:0;background:var(--ink)}.fdw #channels>.hd,.fdw #channels>.lbbar{display:none}
#channels .drail{justify-content:safe center;overflow-y:auto}
#channels .drh{font:inherit;letter-spacing:normal;text-transform:none;opacity:1;margin:0 0 14px 4px}
#channels .drh h2{font:900 clamp(20px,1.65vw,34px)/.95 var(--f-d);text-transform:uppercase;margin:10px 0 16px}
#channels .dpf{flex-wrap:wrap;gap:6px;margin:0;overflow:visible}#channels .dpf .pft{height:32px;padding:0 12px;font-size:10px;gap:6px}
#channels .dr .im{height:min(5.4vh,60px)}#channels .drail{gap:clamp(3px,.5vh,8px)}.fdw .lbv-only{display:none}html body.fdw .chs.gridv{display:none!important}
/* D · feed + channel guide (A + B) */
.dwrap{position:relative;background:var(--ink);--rw:clamp(220px,17vw,320px)}
.dfeed{position:relative;height:100vh;overflow-y:auto;scroll-snap-type:y mandatory;scrollbar-width:none}.dfeed::-webkit-scrollbar{display:none}.dfeed{transition:opacity .18s}.dfeed.jmp{opacity:0}
.dwrap .ds{grid-template-columns:minmax(0,1fr) auto;padding-right:calc(var(--rw) + var(--pad)*2)}
.dwrap .ds .fl h3{margin:12px 0 22px}.dwrap .ds .fl .crewrow{margin-bottom:12px}.dwrap .ds .fl dl{margin:0 0 22px;max-width:480px}.dwrap .ds .fn{margin-bottom:14px}
.drail{position:absolute;top:0;bottom:0;right:var(--pad);width:var(--rw);display:flex;flex-direction:column;justify-content:center;gap:clamp(4px,.7vh,10px);padding:84px 0 30px;z-index:6;scrollbar-width:none}.drail::-webkit-scrollbar{display:none}
.drh{font:ultra-condensed 700 11px var(--f-c);letter-spacing:.16em;text-transform:uppercase;opacity:.6;margin:0 0 6px 4px}
.dr{display:flex;align-items:center;gap:14px;padding:4px;border:0;border-radius:10px;background:none;color:#fff;cursor:pointer;text-align:left;opacity:.55;transition:opacity .3s,background .3s}
.dr:hover{opacity:.9}.dr.on{opacity:1;background:#ffffff12;box-shadow:inset 3px 0 0 var(--cc)}
.dr .im{flex:0 0 auto;height:min(6.6vh,72px);aspect-ratio:3/4;border-radius:6px;box-shadow:0 0 0 1px #ffffff26}
.dr.on .im{box-shadow:0 0 0 2px var(--cc),0 0 24px -4px var(--cc)}
.dr .im video{inset:0;left:0;top:0;width:100%;height:100%;border-radius:0}.dr .im img{object-position:50% 30%}
.dn{display:grid;gap:5px;min-width:0}.dn b{font:900 clamp(12px,.95vw,18px)/1 var(--f-d);text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.dn s{text-decoration:none}.dn em{font:ultra-condensed 700 10px var(--f-c);font-style:normal;letter-spacing:.12em;text-transform:uppercase;color:var(--cc)}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){
 .fdw #channels>.lbbar{display:block;margin:0;padding:14px var(--pad) 2px}#channels .drh{display:none}
 .dwrap .ds{grid-template-columns:1fr;padding:190px var(--pad) 24px;gap:12px}.dwrap .ds .fph{height:38vh;order:-1;justify-self:center}.dwrap .fn{font-size:34px}.dwrap .ds .fl .crewrow,.dwrap .ds .fl .names,.dwrap .ds .fl dl{display:none}.dwrap .ds .fl h3{font-size:28px;margin:4px 0 12px}
 .drail{top:70px;bottom:auto;left:0;right:0;width:auto;flex-direction:row;justify-content:flex-start;overflow-x:auto;padding:10px var(--pad) 14px;gap:10px;background:linear-gradient(#0A0A0C,#0A0A0Cdd 80%,#0A0A0C00)}
 .drh{display:none}.dr{flex:0 0 66px;flex-direction:column;align-items:flex-start;gap:6px;padding:0;background:none!important;box-shadow:none!important}
 .dr .im{height:auto;width:66px;aspect-ratio:1}.dn{width:66px;gap:3px}.dn b{font-size:11px;white-space:normal;overflow:visible}.dn s{display:block;font-size:7.5px;letter-spacing:.08em;opacity:.75;margin-bottom:2px}.dn em{font-size:8px;letter-spacing:.06em;line-height:1.2;white-space:normal}
}
'''
watch = f'''{hero('assets/ff/ff-6102.jpg', 'Watch', 'Watch Swish', 'Live.',
 '55+ breakers across Whatnot, Fanatics Live and TikTok.<br>There’s a stream for every type of collector.',
 '<a class="btn" href="#channels">See the channels</a><a class="btn" href="learn.html#breaks-101">Breaks 101</a>', ('WHATNOT · FANATICS', 'TIKTOK'), 'center 40%')}
<style>{DCSS}{ZCSS}{HFCSS}</style>
<section class="ch sec" id="channels">
 {tag('CHANNEL ROWS 12/17 (Liz, from her reference): DEFAULT = one channel per screen, eyebrow (number + platform), name as the headline, the doc’s “What we break” as the bold line, crew, usual hours and the Watch button beside a tall rounded cover; every other row flips sides; hover plays the clip; platform filter keeps the flip-flop. ?watch=feed = the feed + guide below. 12/16 v2 · Watch. Built from the homepage channel tiles (same cover, hover clip and frame colour). Copy from the client doc “Page Copy”. Doc titles the Breaks Fanatics card “Swish Poke” (typo, shown as Swish Breaks). Blank in the doc: Breaks Fanatics “What we break”. * = headshot needed (Will, Squintz, Jayo, Jordan, Jay, Saint). Hero photo = homepage slide 3 (our pick, from the Swish photos already on the site). Section title “9 channels. 3 platforms.” and hero button labels are ours. 9 CHANNELS 12/16 (per Liz): matches the homepage’s 9 tiles; the doc also has a Swish Grails TikTok card (crew Breezy, Zone, Mintz, BtOmZz), left out until Swish confirms which 9. ?pages=v1 = first pass. FX pass 12/16, rejected, kept as ?fx=on: hero photo settles + headline rises, headlines wipe up; ?ticker=on adds an outlined marquee, off by default 12/16 (words = the channel names). CHANNEL BOARD 12/16 (?watch=grid = the tile grid): hover or tap a channel to put it on the stage; nothing on it needs updating beyond the doc copy. ?board=sched = schedule version (set aside 12/16: hours would need keeping up). In that version “On now” / “Back …” is worked out from each channel’s “Usually live” hours in the doc against New York time. It is not a live feed from Whatnot, Fanatics or TikTok; a true live status needs the platforms’ data or Swish’s stream schedule. The line “Based on each channel’s usual hours, New York time.” and the “On now / Back / until” labels are ours. ?t=20:30 sets the clock for review. Stage clips are the homepage clips (270px wide), so they look soft at this size: higher-res clips needed. WATCH v4 12/16 (Liz picked D, A + B, from the concepts page): DEFAULT = full-screen channel feed with a guide of playing screens, every channel name and platform always showing; scroll or click a channel; platform filter works on both. ?watch=board = the previous board (with ?board=sched / ?stage=plain); ?watch=grid = tile grid. No grey band 12/16: the “9 channels. 3 platforms.” heading and platform filter sit at the top of the guide (phone: filter row above the feed). CTA ART 12/16 (Liz): the “Break now. Brag later.” card pull from the original Swish build in this repo (same assets, 6 s loop; Brunson card as in Liz’s recording), next to “What’s a break?” as it sat next to “Go to Breaks 101” there; ?cta=ring = the ring around the reel. ?spread=on = the card spread (concept C) under the CTA, “Pick a card” is ours. Earlier review: channel directions to compare, <a href="channels-concepts.html" style="color:var(--lime);text-decoration:underline">open the mockups</a>. 12/16 v3 (?stage=plain = without): the board takes the selected channel’s colour and a blurred copy of its cover, with a channel-switch flash. Closing CTA = homepage ring around the Swish Live reel (?cta=band = photo band); ring words repeat the doc’s “Breaks 101” and “What’s a break?”.', 'right:var(--pad);top:30px')}
 <div class="hd"><div><div class="eye rv"><b>CHANNELS</b></div><h2 class="d rv">{NCH} channels.<br><span class="cy">3 platforms.</span></h2></div>
 <div class="side rv d1"><b>55+ breakers</b><span>Across Whatnot, Fanatics Live and TikTok.</span></div></div>
 <div class="lbbar"><div class="pfbar" role="group" aria-label="Filter channels by platform">{PFB}</div><div class="nyc lbv-only">New York <b id="nyt">&nbsp;</b></div></div>
 {BOARD}
 <div class="fdw-only"><div class="dwrap"><div class="dfeed" id="dfeed">{DFEED}</div><nav class="drail" id="drail" aria-label="Channels"><div class="drh"><div class="eye"><b>CHANNELS</b></div><h2 class="d">{NCH} channels.<br><span class="cy">3 platforms.</span></h2><div class="pfbar dpf" role="group" aria-label="Filter channels by platform">{PFB}</div></div>{DRAIL}</nav></div></div>
 <div class="zz zz-only" id="zz">{ZROWS}</div>
 <div class="chs gridv" id="chs">{''.join(tile(c) for c in CARDS)}</div>
</section>
{mq(['Swish Breaks', 'Swish Hits', 'Swish Poke', 'Swish Smash', 'Swish Bats', 'Swish Rips'])}
<div class="ctab-w">{band('assets/ff/ff-5874.jpg', '''<div class="eye rv"><b>BREAKS 101</b></div><h2 class="d big rv">What’s a<br><span class="cy">break?</span></h2><p class="lead rv d1">Learn how a break works before you jump in.</p><div class="row rv d2"><a class="hgo" href="learn.html#breaks-101"><span>Breaks 101</span><i aria-hidden="true">→</i></a></div>''', 'center 30%')}</div>
<section class="wcta"><div><div class="eye rv"><b>BREAKS 101</b></div><h2 class="d rv">What’s a<br><span class="cy">break?</span></h2><p class="rv d1">Learn how a break works before you jump in.</p><a class="hgo rv d2" href="learn.html#breaks-101"><span>Breaks 101</span><i aria-hidden="true">→</i></a></div>
<div class="bnw rv d1" aria-hidden="true"><div class="breaknow" data-breaknow><div class="breaknow__pull"><img class="breaknow__panel" src="assets/bn/imgVector15.svg" alt=""><div class="breaknow__photo"><img src="assets/hits/card-brunson.jpg" alt="" loading="lazy"></div></div><div class="breaknow__slide"><img class="breaknow__card" src="assets/bn/imgVector16.svg" alt=""><img class="breaknow__logo" src="assets/bn/imgGroup8.svg" alt=""><img class="breaknow__corner" src="assets/bn/imgVector17.svg" alt=""><p class="breaknow__text"><span class="c">BREAK NOW.</span><span>BRAG LATER.</span></p></div></div></div><div class="wring rv d1">{ring('BREAKS 101 · WHAT’S A BREAK? · BREAKS 101 · WHAT’S A BREAK? · ')}<video src="assets/who-reel.mp4" poster="assets/who-reel.jpg" muted loop playsinline autoplay preload="none"></video></div></section>
<style>{SCSS}</style><section class="spread wsp" id="spread"><div class="khint">Pick a card</div>{SPREAD}</section>'''
watch_js = r'''<script>
const GRID=/[?&]watch=grid/.test(location.search),SCHED=/[?&]board=sched/.test(location.search),BOARDM=!GRID&&(SCHED||/[?&]watch=board/.test(location.search)),FEED=!GRID&&!BOARDM&&/[?&]watch=feed/.test(location.search),ZZ=!GRID&&!BOARDM&&!FEED;if(SCHED)document.body.classList.add('bsched');document.body.classList.add(GRID?'gridw':BOARDM?'lbv':FEED?'fdw':'zzw');if(/[?&]stage=plain/.test(location.search))document.body.classList.add('splain');document.body.classList.add(/[?&]cta=band/.test(location.search)?'ctab':'ctab-w');
/* live board: New York time decides which channels are usually on (?t=HH:MM fakes the clock for review) */
const NYNOW=()=>{const q=location.search.match(/[?&]t=(\d{1,2}):(\d\d)/);if(q)return +q[1]*60+ +q[2];const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date());return +p.find(x=>x.type==='hour').value*60+ +p.find(x=>x.type==='minute').value};
const fmt=m=>{m=((m%1440)+1440)%1440;const h=Math.floor(m/60),mi=m%60;return (h%12||12)+(mi?':'+String(mi).padStart(2,'0'):'')+(h<12?' AM':' PM')};
const rows=$$('.lr'),sps=$$('.sp');let sel=-1,picked=false;
const st=r=>{const n=NYNOW(),s=+r.dataset.s,e=+r.dataset.e,m=n<s&&n+1440<e?n+1440:n;return m>=s&&m<e?{on:1,t:'On now',u:'until '+fmt(e)}:{on:0,t:'Back',u:fmt(s),wait:(s-n+1440)%1440}};
let ab=0;const amb=$$('.amb i'),COV=sps.map(p=>p.querySelector('img').getAttribute('src'));
function pick(i,user){if(i===sel)return;const first=sel<0;sel=i;if(amb.length){ab^=1;amb[ab].style.backgroundImage=`url(${COV[i]})`;amb[ab].classList.add('on');amb[ab^1].classList.remove('on')}$('#channels').style.setProperty('--cc',sps[i].style.getPropertyValue('--cc'));rows.forEach(r=>r.setAttribute('aria-pressed',+r.dataset.i===i));sps.forEach(p=>{const on=+p.dataset.i===i,v=p.querySelector('video');p.hidden=!on;p.classList.toggle('go',on);p.classList.remove('zap');if(on&&!first){void p.offsetWidth;p.classList.add('zap')}if(v){if(on){if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})}else v.pause()}});if(user&&matchMedia('(max-width:1100px)').matches)$('.stage').scrollIntoView({behavior:'smooth',block:'center'})}
function tick(){const n=NYNOW();$('#nyt').textContent=fmt(n);
 rows.forEach(r=>{const x=st(r);r.classList.toggle('on',!!x.on);r.querySelector('.ls').innerHTML=x.on?'<span class="ldot"></span>On now':'Back '+x.u;const p=sps[+r.dataset.i];p.querySelector('.st').classList.toggle('on',!!x.on);p.querySelector('.stt').textContent=x.t;p.querySelector('.stu').textContent=x.u});
 const l=$('.nowl'),tk=$('.lr:not([hidden]) .tk');if(tk){const k=((n<480?n+1440:n)-480)/1200;l.hidden=k<0||k>1;const sr=$('.sched').getBoundingClientRect(),tr=tk.getBoundingClientRect();l.style.left=(tr.left-sr.left+k*tr.width)+'px'}
 if(!picked){const vis=rows.filter(r=>!r.hidden),on=vis.find(r=>r.classList.contains('on'));const nx=on||vis.slice().sort((a,b)=>st(a).wait-st(b).wait)[0];if(nx)pick(+nx.dataset.i)}}
rows.forEach(r=>{r.onclick=()=>{picked=true;pick(+r.dataset.i,true)};if(!SCHED&&matchMedia('(hover:hover)').matches)r.addEventListener('mouseenter',()=>{picked=true;pick(+r.dataset.i)})});
$$('.pft').forEach(b=>b.onclick=()=>{$$('.pft').forEach(x=>x.setAttribute('aria-pressed',x===b));const f=b.dataset.f;$$('#chs .c').forEach(c=>{c.hidden=f!=='all'&&c.dataset.pf!==f;if(!c.hidden)c.classList.add('in')});rows.forEach(r=>r.hidden=f!=='all'&&r.dataset.pf!==f);if(ZZ){$$('.zr').forEach(r=>r.hidden=f!=='all'&&r.dataset.pf!==f);zflip()}if(FEED){const hd=x=>x.hidden=f!=='all'&&x.dataset.pf!==f;$$('#dfeed .fs').forEach(hd);$$('.dr').forEach(hd);const fv=$('#dfeed .fs:not([hidden])');if(fv)$('#dfeed').scrollTop=fv.offsetTop}if(rows[sel]&&rows[sel].hidden){picked=false;sel=-1}if(SCHED)tick();else if(sel<0){const v=rows.find(r=>!r.hidden);if(v)pick(+v.dataset.i)}});
/* channel feed + guide (default 12/16) */
const lazyPlay=(v,on)=>{if(!v)return;if(on){if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('pl')).catch(()=>{})}else{v.pause()}};
if(FEED)(()=>{const f=$('#dfeed'),sl=$$('#dfeed .fs'),rs=$$('.dr'),rail=$('#drail');let cur=0;
 const io=new IntersectionObserver(es=>es.forEach(x=>{const i=sl.indexOf(x.target),on=x.intersectionRatio>.6;x.target.classList.toggle('vis',on);lazyPlay(x.target.querySelector('.fph video'),on);if(on){cur=i;rs.forEach((r,j)=>r.classList.toggle('on',j===i));const r=rs[i];if(rail.scrollWidth>rail.clientWidth+2)rail.scrollTo({left:r.offsetLeft-rail.clientWidth/2+r.offsetWidth/2,behavior:'smooth'})}}),{root:f,threshold:[0,.6]});sl.forEach(s=>io.observe(s));
 rs.forEach((r,i)=>r.onclick=()=>{if(Math.abs(i-cur)<2){f.scrollTo({top:sl[i].offsetTop,behavior:'smooth'});return}f.classList.add('jmp');setTimeout(()=>{f.scrollTop=sl[i].offsetTop;f.classList.remove('jmp')},190)});
 new IntersectionObserver(es=>rs.forEach(r=>lazyPlay(r.querySelector('video'),es[0].isIntersecting))).observe(f)})();
/* alternating channel rows (default 12/17): flip every other visible row; hover (or on screen, touch) plays the clip */
document.addEventListener('click',e=>{const f=e.target.closest('.hf');document.querySelectorAll('.hf.on').forEach(x=>{if(x!==f)x.classList.remove('on')});if(f)f.classList.toggle('on')});
function zflip(){$$('.zr:not([hidden])').forEach((r,j)=>r.classList.toggle('flip',j%2===1))}
if(ZZ){zflip();const RMZ=matchMedia('(prefers-reduced-motion:reduce)').matches;$$('.zr').forEach(r=>{const v=r.querySelector('.zph video');if(!v||RMZ)return;if(matchMedia('(hover:hover)').matches){r.addEventListener('mouseenter',()=>lazyPlay(v,true));r.addEventListener('mouseleave',()=>lazyPlay(v,false))}else new IntersectionObserver(([x])=>lazyPlay(v,x.intersectionRatio>.6),{threshold:[0,.6]}).observe(r)})}
/* card spread under the CTA (12/16; off by default after Liz pointed to the Break now / Brag later pull; ?spread=on) */
if(/[?&]crewnames=on/.test(location.search))document.documentElement.classList.add('crewnames');if(/[?&]cta=wide/.test(location.search))document.documentElement.classList.add('ctawide');if(/[?&]spread=on/.test(location.search))document.documentElement.classList.add('spreadon');if(/[?&]cta=ring/.test(location.search))document.documentElement.classList.add('ctaring');
{const bn=$('[data-breaknow]');if(bn)new IntersectionObserver(([e])=>bn.classList.toggle('is-inview',e.isIntersecting),{threshold:.2}).observe(bn)}
(()=>{const sp=$('#spread');if(!sp)return;const ks=$$('.kc');ks.forEach(k=>k.onclick=e=>{if(e.target.closest('.hgo'))return;const on=!k.classList.contains('on');ks.forEach(x=>x.classList.remove('on'));k.classList.toggle('on',on);sp.classList.toggle('has',on)})})();
if(BOARDM){if(SCHED){tick();setInterval(tick,30000);addEventListener('resize',tick)}else pick(0)}
</script>'''

# ---------------- ABOUT ----------------
# 12/18 Page Copy doc update: Leadership and Management = FRONT OFFICE + TEAM CAPTAINS, names and titles exactly as the doc writes them (mostly first names). Previous lists (full names, older titles) kept as LEAD_OLD / MGMT_OLD
LEAD = [('Andrew', 'CEO & Co-Founder'), ('Jesse', 'Co-Founder'), ('Steve', 'Chief Operating Officer'), ('Rob', 'Head of Livestreaming: Sports/Co-Founder'),
        ('Jacob', 'Chief Product Officer/Co-Founder'), ('Jared', 'Co-Founder')]
MGMT = [('Brett', 'VIP Experience'), ('Scarpa', 'Pokemon & TCG'), ('Cael', 'Social & Community'), ('Will Sanchez', 'Engineering'), ('Simran', 'Data & Analytics'),
        ('James', 'Production & Technology'), ('Nick Famularao', 'Fulfillment Operations'), ('Madi Dean', 'Customer Success')]
LEAD_OLD = [('Andrew Rimland', 'CEO'), ('Jesse Rimland', 'Co-Founder'), ('Steve Flisler', 'COO'), ('Jacob Edri', 'Chief Product Officer'),
        ('Jared Kranz', None), ('Rob Aberman', None), ('Brett', 'Director of VIP Experience'), ('Zach Scarpa', 'Head of Pokémon Operations'),
        ('Cael Hamel', 'Head of Content and Community')]
MGMT_OLD = [('Will Sanchez', 'Lead Software Engineer'), ('Simran Juneja', 'Lead Data & Analytics Engineer'), ('Nick Famularo', 'Sr Manager Fulfillment Operations'),
        ('Madi Dean', 'Lead Customer Success Manager'), ('James Holland', 'Broadcast Production Manager')]
def tp(n, t):
    i = ''.join(w[0] for w in n.split()[:2]).upper()
    return f'<article class="tp rv"><span class="mono" aria-hidden="true">{i}</span><div><b>{e(n)}</b><span>{e(t) if t else NEED("Title needed")}</span></div></article>'
TC_ST = '<svg class="s st" viewBox="0 0 247 95" aria-hidden="true"><path d="M 0 0 L 0 31.81 L 79.24 94.5 L 79.24 61.99 C 79.24 57.4 82.97 53.68 87.57 53.68 L 164.55 53.68 C 169.28 53.68 173.11 57.5 173.11 62.22 L 173.11 95 L 246.99 95 L 246.99 74.91 L 175.26 0 Z"/></svg>'
TC_SB = '<svg class="s sb" viewBox="0 0 247 95" aria-hidden="true"><path d="M 246.99 94.99 L 246.99 63.18 L 167.75 0.5 L 167.75 33 C 167.75 37.6 164.02 41.32 159.42 41.32 L 82.44 41.32 C 77.72 41.32 73.88 37.49 73.88 32.77 L 73.88 0 L 0 0 L 0 20.09 L 71.74 95 Z"/></svg>'
def tcard(n, t):
    i = ''.join(w[0] for w in n.split()[:2]).upper()
    return f'<article class="card tcard"><div class="well">{TC_ST}<div class="ph"><div><b>{i}</b>Headshot needed</div></div>{TC_SB}</div><h3>{e(n).upper()}</h3><p class="h">{e(t) if t else NEED("Title needed")}</p></article>'
LOREM = 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.'
def tcard2(n, t, g):
    bp = f'<div class="bp"><p class="pn">{e(n).upper()}</p><p class="ln">{e(t) if t else "Title needed"}</p><p class="tx">{LOREM}</p><p class="nd">Placeholder text (lorem ipsum). Bio needed.</p></div><button class="rb" type="button" aria-expanded="false">Read Bio <i>→</i></button>'
    c = tcard(n, t).replace('<article class="card tcard">', f'<article class="card tcard" data-g="{g}">', 1)
    return c[:-len('</article>')] + bp + '</article>'
def rrow(i, n, t):
    return f'<div class="rr rv"><span class="ri">{i:02d}</span><b class="rn">{e(n)}</b><span class="rt">{e(t) if t else NEED("Title needed")}</span></div>'
def pcard(n, t):
    i = ''.join(w[0] for w in n.split()[:2]).upper()
    return f'<article class="card"><div class="well"><div class="ph"><div><b>{i}</b>Headshot needed</div></div></div><h3>{e(n).upper()}</h3><p class="h">{e(t) if t else NEED("Title needed")}</p></article>'
REEL = [('assets/brand/nba-store.jpg', 'NBA Store × Stephen A. Smith × Topps'), ('assets/brand/fanatics-hq.jpg', 'Fanatics HQ private event'),
        ('assets/brand/big-bodega.jpg', 'Swish vs Big Bodega'), ('assets/brand/release-day.jpg', 'Release Day')]
AH = """<!-- 12/17 About hero options (Liz: layout good, feels boring vs the rest). Same split layout; only the photo panel changes. ?ah=reel | frame | live. No param = current hero. -->
<style>
.ahx{position:absolute;inset:0;pointer-events:none;z-index:2}
/* REEL: crew photo + the 4 IRL photos already on this page, crossfade + slow zoom */
.ahreel .hero .par .ph{animation:ahKb 9s ease-out both}
.ahr .s{position:absolute;inset:0;background-size:cover;background-position:center;opacity:0;transform:scale(1.12);transition:opacity 1s ease,transform 6s linear}
.ahr .s.on{opacity:1;transform:scale(1)}
.ahr .bars{position:absolute;top:18px;left:18px;right:18px;display:flex;gap:6px}
.ahr .bars i{flex:1;height:3px;border-radius:3px;background:#ffffff33;overflow:hidden}
.ahr .bars i::after{content:"";display:block;height:100%;width:0;background:linear-gradient(90deg,var(--blue),var(--cyan))}
.ahr .bars i.done::after{width:100%}
.ahr .bars i.on::after{animation:ahBar 4.2s linear forwards}
.ahr .cap{position:absolute;left:18px;bottom:18px;padding:9px 14px;border-radius:10px;background:#0A0A0Ccc;backdrop-filter:blur(8px);font:600 13px/1.2 var(--f-b,Poppins),sans-serif;color:#fff;transition:opacity .4s}
.ahr .cap b{display:block;font:400 13px/1 var(--f-e);letter-spacing:.14em;color:var(--cyan);margin-bottom:4px}
.ahr .cap:empty{opacity:0}
/* FRAME: gradient border draws on, notched corner with the Swish S, date stamp, slow zoom */
.ahframe .hero .par{overflow:visible;animation:none;clip-path:none}
.ahframe .hero .par .slides{position:absolute;inset:0;border-radius:22px;overflow:hidden;clip-path:polygon(92px 0,100% 0,100% 100%,0 100%,0 92px)}
.ahframe .hero .par .ph{animation:ahKb 12s ease-out both}
.ahf svg{position:absolute;inset:-8px;width:calc(100% + 16px);height:calc(100% + 16px);overflow:visible}
.ahf svg path{fill:none;stroke:url(#ahg);stroke-width:3;stroke-dasharray:1;stroke-dashoffset:1;animation:ahDraw 1.6s .5s cubic-bezier(.6,0,.2,1) forwards}
.ahf .s{position:absolute;left:-8px;top:-8px;width:84px;height:84px;display:grid;place-items:center;border-radius:18px;background:linear-gradient(135deg,var(--blue),var(--cyan));box-shadow:0 12px 40px -10px #02f0f880;animation:ahPop .6s 1.6s cubic-bezier(.3,1.6,.5,1) both}
.ahf .s img{width:52px;height:52px;border-radius:10px}
.ahf .st{position:absolute;right:22px;bottom:20px;font:400 clamp(16px,1.3vw,22px)/1 var(--f-e);letter-spacing:.16em;color:#fff;display:flex;gap:12px;align-items:center;padding:10px 14px;border-radius:10px;background:#0A0A0Cb3;backdrop-filter:blur(8px);animation:ahUp .7s 1.9s ease both}
.ahf .st i{width:7px;height:7px;border-radius:50%;background:var(--cyan)}
.ahf .stripe{position:absolute;right:-8px;top:24%;width:10px;height:34%;border-radius:6px;background:linear-gradient(180deg,var(--blue),var(--cyan));animation:ahUp .7s 2s ease both}
/* LIVE: photo + a live stream card (homepage Swish Breaks clip) */
.ahlive .hero .par .ph{animation:ahKb 12s ease-out both}
.ahl .card{position:absolute;left:20px;bottom:20px;width:clamp(120px,10.5vw,190px);aspect-ratio:9/14;border-radius:14px;overflow:hidden;background:#000;box-shadow:0 0 0 2px #04a5fe,0 24px 60px -12px #000;animation:ahUp .8s 1s cubic-bezier(.16,.8,.2,1) both;transform:rotate(-3deg)}
.ahl video,.ahl .card img{width:100%;height:100%;object-fit:cover;display:block}
.ahl .live{position:absolute;top:10px;left:10px;display:flex;gap:6px;align-items:center;padding:5px 9px;border-radius:6px;background:#e5172f;font:700 11px/1 var(--f-b,Poppins),sans-serif;letter-spacing:.08em;color:#fff}
.ahl .live i{width:6px;height:6px;border-radius:50%;background:#fff;animation:ahBlink 1.2s infinite}
.ahl .lb{position:absolute;left:0;right:0;bottom:0;padding:28px 12px 10px;background:linear-gradient(180deg,#0000,#000d);font:600 12px/1.25 var(--f-b,Poppins),sans-serif;color:#fff}
.ahl .lb em{display:block;font-style:normal;font-weight:400;opacity:.7}
.ahl .on{position:absolute;right:20px;bottom:20px;padding:9px 13px;border-radius:10px;background:#0A0A0Cb3;backdrop-filter:blur(8px);font:400 15px/1 var(--f-e);letter-spacing:.14em;color:#fff;animation:ahUp .7s 1.3s ease both}
.ahl .on b{color:var(--cyan);font-weight:400}
@keyframes ahKb{from{transform:scale(1.14)}to{transform:scale(1)}}
@keyframes ahBar{to{width:100%}}
@keyframes ahDraw{to{stroke-dashoffset:0}}
@keyframes ahPop{from{transform:scale(0) rotate(-20deg)}to{transform:none}}
@keyframes ahUp{from{opacity:0;translate:0 24px}to{opacity:1;translate:0 0}}
@keyframes ahBlink{50%{opacity:.25}}
@media (max-width:760px){.ahl .card{width:96px;left:12px;bottom:12px}.ahl .on{top:12px;right:12px;bottom:auto;font-size:12px;padding:7px 10px}.ahf .s{width:60px;height:60px}.ahf .s img{width:38px;height:38px}.ahframe .hero .par .slides{clip-path:polygon(64px 0,100% 0,100% 100%,0 100%,0 64px)}}
@media (prefers-reduced-motion:reduce){.ahx *,.ahreel .hero .par .ph,.ahframe .hero .par .ph,.ahlive .hero .par .ph{animation:none!important;transition:none!important}.ahf svg path{stroke-dashoffset:0}}
</style>
<script>(()=>{const m=location.search.match(/[?&]ah=(reel|frame|live)/);if(!m)return;const v=m[1],B=document.body,RM=matchMedia('(prefers-reduced-motion:reduce)').matches,par=document.querySelector('.hero .par');if(!par)return;B.classList.add('ah'+v);const x=document.createElement('div');x.setAttribute('aria-hidden','true');
if(v==='reel'){const S=[['assets/imgCrewPhoto.webp','',''],['assets/brand/nba-store.jpg','Swish IRL','NBA Store × Stephen A. Smith × Topps'],['assets/brand/fanatics-hq.jpg','Swish IRL','Fanatics HQ private event'],['assets/brand/big-bodega.jpg','Swish IRL','Swish vs Big Bodega'],['assets/brand/release-day.jpg','Swish IRL','Release Day']];
 x.className='ahx ahr';x.innerHTML=S.map((s,i)=>'<div class="s'+(i?'':' on')+'" style="background-image:url('+s[0]+')"></div>').join('')+'<div class="bars">'+S.map((s,i)=>'<i'+(i?'':' class="on"')+'></i>').join('')+'</div><div class="cap"></div>';par.appendChild(x);
 if(RM)return;const sl=[...x.querySelectorAll('.s')],br=[...x.querySelectorAll('.bars i')],cap=x.querySelector('.cap');let i=0;
 setInterval(()=>{sl[i].classList.remove('on');br[i].classList.remove('on');br[i].classList.add('done');i=(i+1)%S.length;if(!i)br.forEach(b=>b.classList.remove('done'));sl[i].classList.add('on');void br[i].offsetWidth;br[i].classList.add('on');cap.innerHTML=S[i][1]?'<b>'+S[i][1]+'</b>'+S[i][2]:''},4200)}
if(v==='frame'){x.className='ahx ahf';x.innerHTML='<svg preserveAspectRatio="none"><defs><linearGradient id="ahg" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#0182FD"/><stop offset="1" stop-color="#02F0F8"/></linearGradient></defs><path pathLength="1" vector-effect="non-scaling-stroke"/></svg><div class="s"><img src="assets/favicon.svg" alt=""></div><div class="stripe"></div><div class="st">SINCE 2020 <i></i> NEW YORK</div>';par.appendChild(x);
 const sv=x.querySelector('svg'),pa=sv.querySelector('path');const draw=()=>{const w=sv.clientWidth,h=sv.clientHeight,n=innerWidth<761?72:100,r=26;sv.setAttribute('viewBox','0 0 '+w+' '+h);pa.setAttribute('d','M'+n+' 0 H'+(w-r)+' Q'+w+' 0 '+w+' '+r+' V'+(h-r)+' Q'+w+' '+h+' '+(w-r)+' '+h+' H'+r+' Q0 '+h+' 0 '+(h-r)+' V'+n+' Z')};draw();addEventListener('resize',draw)}
if(v==='live'){x.className='ahx ahl';x.innerHTML='<div class="card">'+(RM?'<img src="assets/ch/breaks.jpg" alt="">':'<video muted loop playsinline autoplay poster="assets/ch/breaks.jpg" src="assets/ch/breaks.mp4"></video>')+'<span class="live"><i></i>LIVE</span><div class="lb">Swish Breaks<em>Whatnot</em></div></div><div class="on"><b>9</b> CHANNELS · 3 PLATFORMS</div>';par.appendChild(x)}
})()</script>"""
AHC = """<!-- 12/17 About hero ?ah=cine (Liz: options felt boring / not elevated). Same split layout on load; headline masks in line by line, cyan line gets one light sweep; photo follows the cursor slightly. On scroll (desktop 1100+) the photo panel expands to full bleed and the headline sits over the crew. Reduced motion / phone / tablet: no pin, no motion. -->
<style>
.ahcine .hero h1 span{display:block;overflow:hidden;padding-bottom:.06em;margin-bottom:-.06em}
.ahcine .hero h1 span>b{display:inline-block;font:inherit;transform:translateY(110%);animation:ahMask 1s cubic-bezier(.16,.8,.2,1) forwards}
.ahcine .hero h1 span:nth-child(2)>b{animation-delay:.14s}
.ahcine .hero h1 span:last-child>b{background:linear-gradient(100deg,var(--cyan) 0 40%,#fff 50%,var(--cyan) 60% 100%);background-size:300% 100%;background-position:100% 0;-webkit-background-clip:text;background-clip:text;color:transparent;animation:ahMask 1s .28s cubic-bezier(.16,.8,.2,1) forwards,ahSweep 1.6s 1.3s ease-in-out forwards}
.ahcine .hero .over,.ahcine .hero .cta{animation:ahFade .9s .55s ease both}
.ahcine .hero .par .ph{transform:translate(calc(var(--mx,0px) + 26% * var(--p,0)),var(--my,0px)) scale(calc(1.1 - .1 * var(--p,0)));transition:transform .3s cubic-bezier(.2,.7,.2,1)}
@keyframes ahMask{to{transform:none}}
@keyframes ahSweep{to{background-position:0 0}}
@keyframes ahFade{from{opacity:0;translate:0 16px}to{opacity:1;translate:0 0}}
@media (min-width:1100px){
 .ahpin-on .hero{height:calc(100vh + 80vh)!important;min-height:0!important;overflow:visible!important}
 .ahpin{position:sticky;top:0;height:100vh;overflow:hidden}
 .ahpin-on .hero .par{inset:calc(100px * (1 - var(--p))) calc(var(--pad) * (1 - var(--p))) calc(48px * (1 - var(--p))) calc(54% * (1 - var(--p)))!important;border-radius:calc(22px * (1 - var(--p)))}
 .ahpin-on .hero .par.rdy{animation:none;clip-path:none}
 .ahpin-on .ahsh{position:absolute;inset:0;pointer-events:none;opacity:var(--p);background:linear-gradient(90deg,var(--ink) 0%,var(--ink) 24%,#0A0A0Cd9 33%,#0A0A0C66 45%,#0A0A0C00 58%),linear-gradient(0deg,#0A0A0Cb3,#0A0A0C00 30%)}
 .ahpin-on .hero .cnt{z-index:3}
}
@media (prefers-reduced-motion:reduce){.ahcine .hero h1 span>b,.ahcine .hero .over,.ahcine .hero .cta{animation:none!important;transform:none;opacity:1}.ahcine .hero h1 span:last-child>b{background:none;color:var(--cyan)}}
</style>
<script>(()=>{if(!/[?&]ah=cine/.test(location.search))return;const B=document.body,RM=matchMedia('(prefers-reduced-motion:reduce)').matches,h=document.querySelector('.hero'),par=h&&h.querySelector('.par');if(!par)return;B.classList.add('ahcine');
h.querySelectorAll('h1 span').forEach(s=>{s.innerHTML='<b>'+s.innerHTML+'</b>'});
if(RM)return;const ph=par.querySelector('.ph');
h.addEventListener('pointermove',e=>{const r=h.getBoundingClientRect();par.style.setProperty('--mx',((e.clientX/r.width-.5)*-18).toFixed(1)+'px');par.style.setProperty('--my',(((e.clientY-r.top)/r.height-.5)*-12).toFixed(1)+'px')});
const mq=matchMedia('(min-width:1100px)');if(!mq.matches)return;
const pin=document.createElement('div');pin.className='ahpin';[...h.children].forEach(c=>pin.appendChild(c));h.appendChild(pin);B.classList.add('ahpin-on');
const sh=document.createElement('div');sh.className='ahsh';par.after(sh);
par.addEventListener('animationend',()=>par.classList.add('rdy'),{once:true});setTimeout(()=>par.classList.add('rdy'),1500);
let t=0;const up=()=>{t=0;const d=h.offsetHeight-innerHeight,y=Math.min(Math.max(-h.getBoundingClientRect().top,0),d),p=d>0?y/d:0,e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;h.style.setProperty('--p',e.toFixed(4))};
addEventListener('scroll',()=>{if(!t)t=requestAnimationFrame(up)},{passive:true});addEventListener('resize',up);up()})()</script>"""
AHM = """<!-- 12/17 About hero moodboard mocks (Liz's moodboard): ?ah=s (crew breaking through the Swish S), ?ah=type (COLLECTORS. as the image, crew in front), ?ah=stack (stacked outline word), ?ah=slab (crew in a graded slab). Inspired by the board, not copied. Crew cutout = assets/crew-cutout.webp, made from imgCrewPhoto.webp locally (no upload). Default hero unchanged. -->
<style>
.ahm .hero .par,.ahm .hero .sh,.ahm .hero .wash,.ahm .hero::after{display:none!important}
.ahm .hero{height:100vh!important;min-height:660px!important;max-height:1040px;background:var(--ink);overflow:hidden}
.ahm .hero .cnt{z-index:5}.ahm .hero .cta{display:flex;flex-wrap:wrap;gap:14px}.ahm .hero .over{white-space:nowrap}
.ahw{position:absolute;inset:0;pointer-events:none}
.ahw .crew{position:absolute;display:block;filter:drop-shadow(0 30px 50px #000c);background:none!important;border-radius:0!important;object-fit:contain!important;inset:auto;margin:0}
@keyframes mIn{from{opacity:0;translate:0 60px}to{opacity:1;translate:0 0}}
@keyframes mL{from{translate:-40% 0;opacity:0}to{translate:0 0;opacity:1}}
@keyframes mR{from{translate:40% 0;opacity:0}to{translate:0 0;opacity:1}}
@keyframes mF{from{opacity:0}to{opacity:1}}

/* 1. S BREAK */
.ahs-on .hero .cnt{right:auto!important;left:var(--pad)!important;top:50%!important;bottom:auto!important;transform:translateY(-50%)!important;width:min(40vw,620px);max-width:none}
.ahs-on .hero h1{font-size:clamp(30px,3.4vw,72px)!important}
.ahs .art{position:absolute;right:-3vw;bottom:-2%;height:min(88vh,940px);aspect-ratio:60/66}
.ahs svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.ahs .back path{fill:url(#sg1);animation:mL 1.1s .1s cubic-bezier(.16,.8,.2,1) both}
.ahs .front path{fill:url(#sg2);animation:mR 1.1s .25s cubic-bezier(.16,.8,.2,1) both}
.ahs .crew{left:-14%;width:128%;bottom:31%;animation:mInC 1.1s .55s cubic-bezier(.16,.8,.2,1) both}
.ahs .line{position:absolute;height:3px;background:linear-gradient(90deg,var(--blue),var(--cyan));transform:rotate(-38deg);transform-origin:left;animation:mF .8s 1.2s both}
.ahs .glow{position:absolute;right:10%;top:20%;width:40vw;height:40vw;border-radius:50%;background:radial-gradient(#0182fd40,#0182fd00 65%)}

/* 2. TYPE AS IMAGE */
.ahtype-on .hero .cnt{left:var(--pad)!important;right:var(--pad)!important;top:110px!important;bottom:auto!important;transform:none!important;display:grid;grid-template-columns:1fr auto;align-items:end;column-gap:40px}
.ahtype-on .hero .cnt .over{grid-column:1/-1}
.ahtype-on .hero h1{font-size:clamp(26px,2.6vw,54px)!important;grid-column:1}
.ahtype-on .hero .cta{grid-column:2;grid-row:2;margin:0!important}
.aht .big{position:absolute;left:-1vw;bottom:5%;font:900 100px/.8 var(--f-d);font-stretch:50%;color:var(--cyan);letter-spacing:-.01em;white-space:nowrap;text-transform:uppercase;animation:mIn 1.1s .1s cubic-bezier(.16,.8,.2,1) both}
.aht .big.o{color:transparent;-webkit-text-stroke:2px #02f0f8;z-index:3;opacity:.0}
.aht .crew{left:50%;bottom:0;height:62vh;width:auto!important;max-width:none!important;translate:-50% 0;animation:mIn 1.1s .45s cubic-bezier(.16,.8,.2,1) both;z-index:2}
.aht .crew{animation-name:mInC}
@keyframes mInC{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
.aht .fade{position:absolute;left:0;right:0;bottom:0;height:14%;background:linear-gradient(0deg,var(--ink),#0A0A0C00);z-index:3}

/* 3. STACK */
.ahstack-on .hero .cnt{left:var(--pad)!important;right:auto!important;bottom:7%!important;top:auto!important;transform:none!important;width:min(44vw,620px);max-width:none;padding:28px 32px;background:#0A0A0Ccc;backdrop-filter:blur(10px);border-radius:18px;box-shadow:0 0 0 1px #ffffff14}
.ahstack-on .hero h1{font-size:clamp(26px,2.8vw,58px)!important}
.ahst{display:flex;flex-direction:column;justify-content:center;gap:0;padding-top:70px}
.ahst .r{font:900 clamp(60px,10.4vw,210px)/.86 var(--f-d);text-transform:uppercase;white-space:nowrap;color:transparent;-webkit-text-stroke:1.5px #ffffff2e;transform:skewX(-10deg) translateX(var(--x,0));will-change:transform}
.ahst .r.s{color:var(--cyan);-webkit-text-stroke:0;text-shadow:0 0 60px #02f0f855}
.ahst .r:nth-child(odd){--d:1}.ahst .r:nth-child(even){--d:-1}
.ahst .r{animation:mF .8s both}.ahst .r:nth-child(2){animation-delay:.06s}.ahst .r:nth-child(3){animation-delay:.12s}.ahst .r:nth-child(4){animation-delay:.18s}.ahst .r:nth-child(5){animation-delay:.24s}.ahst .r:nth-child(6){animation-delay:.3s}

/* 4. SLAB */
.ahslab-on .hero .cnt{right:auto!important;left:var(--pad)!important;top:50%!important;bottom:auto!important;transform:translateY(-50%)!important;width:min(42vw,640px);max-width:none}
.ahslab-on .hero h1{font-size:clamp(30px,3.4vw,72px)!important}
.ahsl{perspective:1400px}
.ahsl .slab{position:absolute;right:calc(var(--pad) + 2vw);top:50%;height:min(76vh,800px);aspect-ratio:3/4.6;margin-top:calc(min(76vh,800px) * -.46);border-radius:22px;padding:14px;background:linear-gradient(160deg,#ffffff2e,#ffffff08 40%,#ffffff14);box-shadow:inset 0 0 0 1px #ffffff40,inset 0 0 0 6px #ffffff0d,0 40px 90px -20px #000,0 0 80px -30px #02f0f8;transform:rotateY(var(--ry,-10deg)) rotateX(var(--rx,4deg));transition:transform .4s cubic-bezier(.2,.7,.2,1);transform-style:preserve-3d;animation:mIn 1.1s .15s cubic-bezier(.16,.8,.2,1) both;pointer-events:auto}
.ahsl .lab{height:17%;border-radius:10px;background:linear-gradient(135deg,#0d0f14,#151a24);box-shadow:inset 0 0 0 1px #02f0f855;display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:14px;padding:0 16px;color:#fff}
.ahsl .lab img{height:58%;border-radius:8px}
.ahsl .lab .t{font:400 clamp(14px,1.2vw,20px)/1.15 var(--f-e);letter-spacing:.12em}
.ahsl .lab .t em{display:block;font-style:normal;color:var(--cyan)}
.ahsl .lab .g{font:800 clamp(28px,2.6vw,46px)/1 var(--f-n);font-stretch:extra-condensed;background:linear-gradient(180deg,#fff,#02f0f8);-webkit-background-clip:text;background-clip:text;color:transparent}
.ahsl .win{position:relative;height:calc(83% - 12px);margin-top:12px;border-radius:10px;overflow:hidden;box-shadow:inset 0 0 0 2px #02f0f8,0 0 0 4px #0182fd55;background:url(assets/imgCrewPhoto.webp) 50% 30%/cover}
.ahsl .holo{position:absolute;inset:0;border-radius:22px;background:linear-gradient(115deg,#0000 30%,#ff7ad966 40%,#7afcff66 46%,#fffb7a55 52%,#0000 62%);background-size:250% 100%;background-position:var(--hx,120%) 0;mix-blend-mode:color-dodge;transition:background-position .4s}
.ahsl .need{position:absolute;right:var(--pad);top:96px;pointer-events:auto}

@media (max-width:760px){
 .ahm .hero{height:auto!important;min-height:0!important;max-height:none;padding:96px var(--pad) 0;display:flex;flex-direction:column}
 .ahm .hero .cnt{position:relative!important;left:auto!important;right:auto!important;top:auto!important;bottom:auto!important;transform:none!important;max-width:none!important;order:1}
 .ahw{position:relative;inset:auto;height:62vw;order:2;margin:24px calc(var(--pad) * -1) 0}
 .ahs .art{height:100%;left:0;right:0;margin:0 auto;bottom:0}.ahs .crew{left:-20%;width:140%}
 .ahtype-on .hero .cnt{display:block}.ahtype-on .hero .cta{margin-top:20px!important}
 .aht{height:62vw}.aht .crew{height:auto!important;width:100%!important;max-width:none!important}.ahm .hero h1.d{font-size:min(clamp(21px,7.4vw,30px),calc(100cqw / (var(--n) * .87)))!important}.ahm .hero .cnt{container-type:inline-size;width:auto!important}
 .ahstack-on .hero .cnt{padding:0;background:none;backdrop-filter:none;box-shadow:none}
 .ahst{order:0;height:auto;padding:0 0 20px;margin-top:0}.ahst .r{font-size:17vw}
 .ahsl{height:118vw}.ahsl .slab{left:0;right:0;margin:0 auto;top:4%;height:108vw}.ahsl .need{display:none}
}
@media (prefers-reduced-motion:reduce){.ahw *{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const m=location.search.match(/[?&]ah=(s|type|stack|slab)(?:&|$)/);if(!m)return;const v=m[1],B=document.body,RM=matchMedia('(prefers-reduced-motion:reduce)').matches,h=document.querySelector('.hero');if(!h)return;B.classList.add('ahm','ah'+v+'-on');const w=document.createElement('div');w.setAttribute('aria-hidden','true');
const CREW='<img class="crew" src="assets/crew-cutout.webp" alt="">';
if(v==='s'){w.className='ahw ahs';w.innerHTML='<div class="glow"></div><div class="art"><svg class="back" viewBox="0 0 60 66" preserveAspectRatio="xMidYMid meet"><defs><linearGradient id="sg1" x1="60" x2="0" y1="0" y2="22" gradientUnits="userSpaceOnUse"><stop stop-color="#02F0F8"/><stop offset="1" stop-color="#0182FD"/></linearGradient><linearGradient id="sg2" x1="0" x2="60" y1="43" y2="66" gradientUnits="userSpaceOnUse"><stop stop-color="#0182FD"/><stop offset="1" stop-color="#02F0F8"/></linearGradient></defs><path d="M41.3567 0L58.286 17.667V22.4059H40.8516V14.6747C40.8516 13.5619 39.9467 12.6594 38.8311 12.6594H20.6664C19.5803 12.6594 18.6999 13.5374 18.6999 14.6208V22.2883L0.00170455 7.50232V0H41.3567Z"/></svg>'+CREW+'<svg class="front" viewBox="0 0 60 66" preserveAspectRatio="xMidYMid meet"><path d="M18.3876 43.0632V50.7943C18.3877 51.9071 19.2925 52.8098 20.4081 52.8098H38.5728C39.6591 52.8098 40.5394 51.9316 40.5394 50.8481V43.1805L59.2376 57.9666V65.4703H17.8825L0.953377 47.8018V43.0632H18.3876Z"/></svg></div>'}
if(v==='type'){w.className='ahw aht';w.innerHTML='<div class="big">Collectors.</div>'+CREW+'<div class="fade"></div>'}
if(v==='stack'){w.className='ahw ahst';const W='Collectors';w.innerHTML=[0,1,2,3,4,5].map(i=>'<div class="r'+(i===2?' s':'')+'">'+W+' '+W+' '+W+'</div>').join('')}
if(v==='slab'){w.className='ahw ahsl';w.innerHTML='<div class="slab"><div class="lab"><img src="assets/favicon.svg" alt=""><div class="t">Swish Breaks<em>Since 2020 · New York</em></div><div class="g">10</div></div><div class="win"></div><div class="holo"></div></div>'}
h.appendChild(w);
if(v==='slab'){const n=document.createElement('div');n.className='need';n.innerHTML='<span class="needp" style="display:inline-block;padding:6px 10px;border:1px dashed #d7ff3a;border-radius:99px;color:#d7ff3a;font:600 11px/1 Poppins,sans-serif;letter-spacing:.08em;text-transform:uppercase">Our wording: slab label + grade 10</span>';w.appendChild(n)}
if(v==='type'){const b=w.querySelector('.big');const fit=()=>{b.style.fontSize='100px';const avail=h.clientWidth-2*parseFloat(getComputedStyle(h).paddingLeft||0)-2*parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--pad'))||h.clientWidth*.8;const target=innerWidth*1.02;b.style.fontSize=(100*target/b.scrollWidth).toFixed(1)+'px'};fit();document.fonts&&document.fonts.ready.then(fit);addEventListener('resize',fit)}
if(RM)return;
if(v==='stack'){const rs=[...w.querySelectorAll('.r')];let t=0;const up=()=>{t=0;const y=scrollY;rs.forEach((r,i)=>r.style.setProperty('--x',((i%2?-1:1)*(y*.35+i*0)-(i%2?0:160))+'px'))};up();addEventListener('scroll',()=>{if(!t)t=requestAnimationFrame(up)},{passive:true})}
if(v==='slab'){const sl=w.querySelector('.slab');h.addEventListener('pointermove',e=>{const r=h.getBoundingClientRect(),x=e.clientX/r.width,y=(e.clientY-r.top)/r.height;sl.style.setProperty('--ry',((x-.5)*24-6).toFixed(1)+'deg');sl.style.setProperty('--rx',((.5-y)*14).toFixed(1)+'deg');sl.style.setProperty('--hx',(140-x*160).toFixed(0)+'%')})}
if(v==='s'||v==='type'){const c=w.querySelector('.crew');h.addEventListener('pointermove',e=>{const x=e.clientX/innerWidth-.5;c.style.translate=(v==='type'?'calc(-50% + ':'calc(0px + ')+(x*-14).toFixed(1)+'px) 0'})}
})()</script>"""
AHN = """<!-- 12/17 About hero ?ah=notch (Liz: from our sketches, try the notch). Current split layout + header/buttons; the photo panel gets a notched top-right corner with an arrow in it. Arrow jumps to Our story (our choice, same target as the first button). -->
<style>
.ahnotch .hero .par{--N:clamp(82px,6.6vw,118px);--R:22px}
/* 12/17 Liz: wider photo + bottom gradient (Liz ref: clean blue wash, hard-light like the homepage hero; no dark band). ?ahw=old = previous */
@media (min-width:761px){html body.ip-about.hra:not(.ahwold) .hero .par{left:52%}html body.ip-about.hra:not(.ahwold) .hero .cnt{right:50%}}
/* 12/17 Liz: header photo zooms on hover (still under Reduce Motion) */html body.ip-about.hra .hero .par{pointer-events:auto}html body.ip-about.hra .hero .par .slides{transition:transform 1.2s cubic-bezier(.16,.8,.2,1)}@media (hover:hover) and (prefers-reduced-motion:no-preference){html body.ip-about.hra .hero .par:hover .slides{transform:scale(1.06)}}/* 12/17 Liz: remove the pin line under the About header. ?hline=on = back */html body.ip-about.hra:not(.hlineon) .hero::after{display:none}html body.ip-about.hra:not(.ahwold) .hero .par::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(180deg,#0BA8FF00 0%,#0BA8FF00 46%,#0BA8FF8c 72%,#0182FD 88%,#1E3BFF 100%);mix-blend-mode:hard-light}
.ahn{position:absolute;top:0;right:0;width:var(--N);height:var(--N);background:var(--ink);border-bottom-left-radius:var(--R);z-index:3;pointer-events:auto}
.ahn::before,.ahn::after{content:"";position:absolute;width:var(--R);height:var(--R);background:radial-gradient(circle at 0 100%,#0000 calc(var(--R) - .5px),var(--ink) var(--R))}
.ahn::before{top:0;right:100%}
.ahn::after{top:100%;right:0}
.ahn a{position:absolute;right:0;top:0;width:calc(var(--N) - 12px);height:calc(var(--N) - 12px);display:grid;place-items:center;border-radius:calc(var(--R) - 4px);color:#fff;transition:transform .35s cubic-bezier(.3,1.5,.5,1);animation:ahNo .7s 1.1s cubic-bezier(.3,1.5,.5,1) both}
.ahn a svg{width:56%;height:56%;transition:transform .35s cubic-bezier(.3,1.5,.5,1)}
.ahn a:hover{color:var(--cyan)}.ahn a:hover svg{transform:translate(4px,-4px)}
.ahn a:focus-visible{outline:2px solid #fff;outline-offset:3px}
@keyframes ahNo{from{transform:scale(0) rotate(-45deg)}to{transform:none}}
@media (max-width:760px){.ahnotch .hero .par{--N:66px;--R:16px}}
@media (prefers-reduced-motion:reduce){.ahn a,.ahn a svg{animation:none;transition:none}}
</style>
<script>(()=>{/* 12/17 Liz: notch is the default; any other ?ah= value (or ?ah=old) skips it */const am=location.search.match(/[?&]ah=([a-z]+)/);if(am&&am[1]!=='notch')return;const par=document.querySelector('.hero .par');if(!par)return;document.body.classList.add('ahnotch');const n=document.createElement('div');n.className='ahn';n.innerHTML='<a href="#story2" aria-label="Our story"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true"><path d="M6 18 16.2 7.8M8 6h10v10"/></svg></a>';par.appendChild(n)})()</script>"""
TMJ = """<script>/* 12/17 team rail: pills filter, scrubber + arrows, same behaviour as the homepage crew rail */
addEventListener('DOMContentLoaded',()=>{const rail=document.getElementById('tmrail');if(!rail)return;const tabs=[...document.querySelectorAll('#tmtabs .tab')],bar=document.getElementById('tmbar'),ct=document.getElementById('tmct'),pv=document.getElementById('tmprev'),nx=document.getElementById('tmnext');
const rd=matchMedia('(prefers-reduced-motion: reduce)').matches;const vis=()=>[...rail.querySelectorAll('.card:not(.off)')];
const gap=()=>parseFloat(getComputedStyle(rail).columnGap)||0;
const per=()=>{const c=vis()[0];return c?Math.max(1,Math.round((rail.clientWidth+gap())/(c.offsetWidth+gap()))):1};
const pad=x=>String(x).padStart(2,'0');
function upd(){const v=vis(),n=v.length,c=v[0];if(!c)return;const first=Math.round(rail.scrollLeft/(c.offsetWidth+gap())),last=Math.min(n,first+per());
 ct.textContent=last-first>1?pad(first+1)+'\u2013'+pad(last)+' / '+pad(n):pad(first+1)+' / '+pad(n);bar.style.left=(first/n*100)+'%';bar.style.width=((last-first)/n*100)+'%';pv.disabled=first<=0;nx.disabled=last>=n}
const step=d=>{const c=vis()[0];if(c)rail.scrollBy({left:d*(c.offsetWidth+gap())*per(),behavior:rd?'auto':'smooth'})};
pv.onclick=()=>step(-1);nx.onclick=()=>step(1);rail.addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});addEventListener('resize',upd);
document.getElementById('tmtabs').addEventListener('click',e=>{const b=e.target.closest('.tab');if(!b)return;const g=b.dataset.g;tabs.forEach(t=>t.setAttribute('aria-selected',t===b));
 [...rail.children].forEach((c,i)=>{const on=g==='all'||c.dataset.g===g;c.classList.toggle('off',!on);if(on){c.classList.remove('in');setTimeout(()=>c.classList.add('in'),rd?0:60)}});rail.scrollLeft=0;upd()});
const io=new IntersectionObserver(es=>{if(es[0].isIntersecting){vis().forEach((c,i)=>setTimeout(()=>c.classList.add('in'),rd?0:80*Math.min(i,6)));io.disconnect()}},{threshold:.3});rail.addEventListener('click',e=>{const b=e.target.closest('.rb');if(!b)return;const c=b.closest('.card'),on=!c.classList.contains('open');rail.querySelectorAll('.card.open').forEach(x=>{x.classList.remove('open');const r=x.querySelector('.rb');r.setAttribute('aria-expanded','false');r.firstChild.textContent='Read Bio ';r.querySelector('i').textContent='\u2192'});if(on){c.classList.add('open');b.setAttribute('aria-expanded','true');b.firstChild.textContent='Close ';b.querySelector('i').textContent='\u00d7';c.querySelector('.bp').scrollTop=0}});document.addEventListener('keydown',e=>{if(e.key==='Escape')rail.querySelectorAll('.card.open .rb').forEach(b=>b.click())});io.observe(rail);upd()});
</script>"""
PHJS = '/* 12/17 Liz: no repeating homepage photos. Inner pages use the Fanatics Fest NYC shoot (Dropbox /Swish Breaks/Photography/2026_07_17 + 07_18 SWISHX_FANATICS_ELVIN). ?photos=home = previous photos */if(/[?&]photos=home/.test(location.search))addEventListener(\'DOMContentLoaded\',()=>{const B={"assets/ff/ff-6102.jpg": "assets/hero/slide3.jpg", "assets/ff/ff-5874.jpg": "assets/imgCrewPhoto.webp", "assets/ff/ff-6234.jpg": "assets/imgCrewPhoto.webp", "assets/ff/ff-5912.jpg": "assets/hero/slide1.jpg", "assets/ff/ff-6898.jpg": "assets/hero/slide3.jpg", "assets/ff/ff-6139.jpg": "assets/hero/slide2.jpg", "assets/ff/ff-5786.jpg": "assets/hero/slide1.jpg", "assets/ff/ff-7686.jpg": "assets/brand/release-day.jpg", "assets/ff/ff-7183.jpg": "assets/hero/slide2.jpg", "assets/ff/ff-6430.jpg": "assets/brand/fanatics-hq.jpg", "assets/ff/ff-6062.jpg": "assets/hero/slide3.jpg", "assets/ff/ff-6789.jpg": "assets/who-reel.jpg"};document.querySelectorAll(\'[src*="assets/ff/"],[poster*="assets/ff/"],[style*="assets/ff/"]\').forEach(el=>{for(const a of [\'src\',\'poster\',\'style\']){const v=el.getAttribute(a);if(v&&v.includes(\'assets/ff/\'))el.setAttribute(a,v.replace(/assets\\/ff\\/ff-\\d+\\.jpg/g,m=>B[m]||m))}})});'
about = f'''{hero('assets/ff/ff-6234.jpg', 'About Swish', 'Built by Collectors.', 'For Collectors.', '',
 '<a class="btn" href="#story2">Our story</a><a class="btn" href="#careers3">Join the Team</a>', ('SINCE 2020', 'NEW YORK'), 'center 30%')}
<script>/* 12/17 Liz: remove trust bar on About. ?tb=on brings it back */if(/[?&]tb=on/.test(location.search))document.body.classList.add('tbon');/* 12/17 Liz: years in Tungsten (stand-in Bebas Neue, Tungsten not licensed here) ?yr=old = outlined; logo after timeline removed, ?tl=logo = back */if(/[?&]yr=old/.test(location.search))document.body.classList.add('yrold');if(/[?&]tl=logo/.test(location.search))document.body.classList.add('tllogo');if(/[?&]story=big/.test(location.search))document.body.classList.add('stbig');if(/[?&]tl=v/.test(location.search))document.body.classList.add('tlv');{PHJS}if(/[?&]mrd=off/.test(location.search))document.body.classList.add('mrdoff');if(/[?&]cp=side/.test(location.search))document.body.classList.add('cpside');if(/[?&]cp=fit/.test(location.search))document.body.classList.add('cpfit');if(/[?&]plg=off/.test(location.search))document.body.classList.add('plgoff');if(/[?&]wgap=old/.test(location.search))document.body.classList.add('wgapold');if(!/[?&](st=h|tl=v|story=big|story=old)/.test(location.search))document.body.classList.add('stv');if(/[?&]pqline=on/.test(location.search))document.body.classList.add('pqline');if(/[?&]cp=old/.test(location.search))document.body.classList.add('cpold');if(/[?&]tlpanel=off/.test(location.search))document.body.classList.add('tlnop');if(/[?&]tc=old/.test(location.search))document.body.classList.add('tcold');if(/[?&]wfr=old/.test(location.search))document.body.classList.add('wfrold');if(/[?&]pq=stack/.test(location.search))document.body.classList.add('pqstack');if(/[?&]hline=on/.test(location.search))document.body.classList.add('hlineon');if(/[?&]ahw=old/.test(location.search))document.body.classList.add('ahwold');if(/[?&]tc=grid/.test(location.search))document.body.classList.add('tcgr');if(/[?&]tlc=old/.test(location.search))document.body.classList.add('tlcold');if(/[?&]tlc=mix/.test(location.search))document.body.classList.add('tlcmix')</script>{AH}{AHC}{AHM}{AHN}{TMJ}<style>.ip-about:not(.tbon) #stats{{display:none}}</style>
<section class="stats" id="stats" aria-label="Swish by the numbers">
  <div class="stat"><div class="n" data-v="2.9" data-s="M+">2.9M+</div><div class="l">Orders shipped</div></div>
  <div class="stat" style="--d:.1s"><div class="n" data-v="825" data-s="K+">825K+</div><div class="l">Followers</div></div>
  <div class="stat" style="--d:.2s"><div class="n" data-v="55" data-s="+">55+</div><div class="l">On-air personalities</div></div>
</section>
{mq(['Built by Collectors', 'For Collectors'])}
<section class="sec st2" id="story2" aria-labelledby="st2h">
 {tag('12/17 Our Story v2 (Liz: v1 “feels thrown together”). Same letter, word for word, laid out as chapters: 2006 and 2020 are the years in the letter; “A place for every collector” is the doc’s own subhead; the pull quote is the letter’s last line; sign-off as written. Headline = the letter’s first line, the doc headline is still blank. ?story=old = v1.', 'right:var(--pad);top:30px')}
 <div class="sthd"><div class="eye rv"><b>OUR STORY</b></div><h2 class="d rv" id="st2h">Every collection<br> <span class="cy">starts with a feeling.</span></h2></div>
 <ol class="chap">
  <li class="rv"><div class="yr" aria-hidden="true">2006</div><div class="tx"><p>For our co-founders, brothers Drew and Jesse Rimland, that feeling began in 2006. They were two kids with binders full of trading cards, spending afternoons sorting through pages, trading with friends, and debating who had the better collection. Jesse was all Kobe. Drew was all LeBron. Those binders held more than cards. They held memories, friendships, and a love for the game that never faded.</p></div></li>
  <li class="rv"><div class="yr" aria-hidden="true">2020</div><div class="tx"><p>In 2020, Drew and Jesse turned that childhood passion into Swish. What began in a small town in New Jersey has grown into the largest collecting community in New York City. Through it all, our purpose has stayed the same: to share the joy of collecting with as many people as possible.</p></div></li>
  <li class="rv"><div class="yr ym" aria-hidden="true">{LOGO}</div><div class="tx"><h3 class="tgh">A place for every collector</h3><p>Collecting has always been about more than what’s on the card. It’s the player who made you fall in love with the game. It’s the memory of opening packs with a parent, a sibling, or a best friend. It’s the conversations, the stories, and the people you meet along the way.</p><p>That’s what Swish is built around. Our streams are a place to gather, learn about the players and products you love, and connect with people who share your passion.</p></div></li>
 </ol>
 <figure class="pq rv"><blockquote class="d">Whether you’ve been collecting your whole life or you’re just getting started, <span class="cy">you belong here.</span></blockquote><figcaption><b>See you on stream, <span class="an">Andrew</span></b><small>CEO and Co-founder</small></figcaption></figure>
</section>
<section class="sec" id="story">
 {tag('C3 12/16 v2 · About. Copy from the client doc. Our Story headline is blank in the doc, so the letter’s own first line leads for now. Stats = the homepage numbers. Photos: hero = Meet the Crew band photo; reel = the homepage Who We Are brand moments (our picks, client to confirm). Kicker “Since 2020 · New York” comes from the letter. Blank in the doc: Kranz + Aberman titles, Brett’s last name, team headshots, roles link, partner/press contacts, press kit. FX pass 12/16, rejected, kept as ?fx=on: hero photo settles + headline rises, headlines wipe up; ?ticker=on adds an outlined marquee, off by default 12/16 (words = the hero headline), letter lights up as you scroll, photo reel pins and slides sideways, team shown as a name roster until headshots arrive (?team=cards = headshot cards).', 'right:var(--pad);top:30px')}
 <div class="story">
  <div class="l"><div class="eye rv"><b>OUR STORY</b></div><h2 class="d rv">Every collection<br><span class="cy">starts with a feeling.</span></h2></div>
  <div class="letter rv">
   <p>For our co-founders, brothers Drew and Jesse Rimland, that feeling began in 2006. They were two kids with binders full of trading cards, spending afternoons sorting through pages, trading with friends, and debating who had the better collection. Jesse was all Kobe. Drew was all LeBron. Those binders held more than cards. They held memories, friendships, and a love for the game that never faded.</p>
   <p>In 2020, Drew and Jesse turned that childhood passion into Swish. What began in a small town in New Jersey has grown into the largest collecting community in New York City. Through it all, our purpose has stayed the same: to share the joy of collecting with as many people as possible.</p>
   <div class="tg">A place for every collector</div>
   <p>Collecting has always been about more than what’s on the card. It’s the player who made you fall in love with the game. It’s the memory of opening packs with a parent, a sibling, or a best friend. It’s the conversations, the stories, and the people you meet along the way.</p>
   <p>That’s what Swish is built around. Our streams are a place to gather, learn about the players and products you love, and connect with people who share your passion. Whether you’ve been collecting your whole life or you’re just getting started, you belong here.</p>
   <div class="sig">See you on stream,<br>Andrew<small>CEO and Co-founder</small></div>
  </div>
 </div>
</section>
<section class="sec mom" aria-labelledby="momh"><div class="momhd"><div class="eye rv"><b>SWISH IRL</b></div><h2 class="d rv" id="momh">The people you meet<br><span class="cy">along the way.</span></h2>{tag("12/17 Title = the letter&#8217;s own line (&#8220;the people you meet along the way&#8221;), eyebrow &#8220;Swish IRL&#8221; = Liz 12/17. Ours to confirm.", "right:0;top:0")}</div><div class="mix" id="mix">{''.join(f'<button class="mr{" on" if i==0 else ""}" type="button" data-i="{i}"><span class="mt">{e(c)}</span><svg class="ma" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 15L15 5M7 5h8v8" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="mrd" id="mrd{i}" role="region" aria-label="{e(c)} details"><div><p>Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris.</p><small>Placeholder text (lorem ipsum). Photo details needed.</small></div></div>' for i, (s, c) in enumerate(REEL))}</div><div class="mph" id="mph">{''.join(f'<img src="{s}" alt="{e(c)}"{" class=on" if i==0 else ""} loading="lazy">' for i, (s, c) in enumerate(REEL))}<i class="mbar"></i></div></section>
<section class="sec mos" aria-label="Swish moments">{''.join(f'<figure class="mo mo{i} rv"><img src="{s}" alt="{e(c)}" loading="lazy"><figcaption><i>{i+1:02d}</i>{e(c)}</figcaption></figure>' for i, (s, c) in enumerate(REEL))}</section>
<section class="hs sec" style="padding-top:0"><div class="pin"><div class="win"><div class="reel">{''.join(f'<figure class="rv"><div class="fm"><img src="{s}" alt="{e(c)}" loading="lazy"><span class="rcap"><i>{i+1:02d} / {len(REEL):02d}</i>{e(c)}</span></div><figcaption class="fcap">{e(c)}</figcaption></figure>' for i, (s, c) in enumerate(REEL))}</div></div><div class="hprog" aria-hidden="true"><b></b></div></div></section>
<section class="sec tm2" id="team2" aria-labelledby="tm2h">
 {tag('12/17 Team v2 (Liz: photo overlays + layout). No background photos; names and titles from the doc; initials stand in until headshots arrive. ?team=old = v1.', 'right:var(--pad);top:30px')}
 <div class="tmhd"><h2 class="d rv" id="tm2h">Leadership <span class="cy">&amp; management</span></h2></div>
 <div class="tmg"><h3 class="tml rv">Front Office</h3><div class="tmgrid">{''.join(tp(*p) for p in LEAD)}</div><div class="tcgrid">{''.join(tcard(*p) for p in LEAD)}</div></div>
 <div class="tmg"><h3 class="tml rv">Team Captains</h3><div class="tmgrid">{''.join(tp(*p) for p in MGMT)}</div><div class="tcgrid">{''.join(tcard(*p) for p in MGMT)}</div></div>
 <div class="tmcrew"><div class="tabs" role="tablist" aria-label="Team" id="tmtabs"><button class="tab" type="button" role="tab" aria-selected="true" data-g="all">ALL</button><button class="tab" type="button" role="tab" aria-selected="false" data-g="lead">FRONT OFFICE</button><button class="tab" type="button" role="tab" aria-selected="false" data-g="mgmt">TEAM CAPTAINS</button></div><div class="rail" id="tmrail" role="tabpanel">{''.join(tcard2(*p, 'lead') for p in LEAD)}{''.join(tcard2(*p, 'mgmt') for p in MGMT)}</div><div class="scrub"><button class="arw" id="tmprev" type="button" aria-label="Previous people"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M11 3L5 9l6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button><div class="trk"><b id="tmbar"></b></div><span class="ct" id="tmct"></span><button class="arw" id="tmnext" type="button" aria-label="Next people"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M7 3l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button></div></div>
</section>
<section class="sec cp3" aria-label="Careers, partners and press">
 <div class="wrow rv" id="careers3"><figure class="wfr"><img src="assets/ff/ff-5912.jpg" alt="The Swish team together at a card show" loading="lazy"></figure><div class="wtx"><div class="eye"><b>CAREERS</b></div><h2 class="d">Join<br><span class="cy">the team.</span></h2><p>We are always looking for great talent...send us a message and let us know why we would be crazy not to hire you...</p><div class="row"><a class="btn" href="mailto:careers@swishbreaks.com">Reach out to careers@swishbreaks.com</a></div></div></div>
 <div class="wrow flip rv" id="press3"><figure class="wfr"><img src="assets/ff/ff-6898.jpg" alt="Swish breakers live in the studio" loading="lazy"></figure><div class="wtx"><div class="eye"><b>PARTNERS &amp; PRESS</b></div><h2 class="d">Partners<br><span class="cy">&amp; press.</span></h2><p>Some of our favorite moments started with a simple conversation. We have partnered with all different types of organizations, brands, celebrities, and athletes...</p><p>Have a partnership idea or want to create a moment? Reach out.</p><div class="row"><a class="btn blue" href="mailto:info@swishbreaks.com">info@swishbreaks.com</a></div><div class="plg" aria-label="Partner logos, placeholders"><span>LOGO</span><span>LOGO</span><span>LOGO</span><span>LOGO</span><span>LOGO</span></div><small>Press kit (logos, founder photos, fast facts) {NEED('Needed')}</small></div></div>
</section>
<section class="sec cp2" aria-label="Careers, partners and press">
 <div class="cpg">
  <div class="cpc cpl rv" id="careers2"><div class="eye"><b>CAREERS</b></div><h2 class="d">Join<br><span class="cy">the team.</span></h2><p>We are always looking for great talent...send us a message and let us know why we would be crazy not to hire you...</p><div class="row"><a class="hgo" href="mailto:careers@swishbreaks.com"><span>Reach out to careers@swishbreaks.com</span><i aria-hidden="true">→</i></a></div><svg class="cpa" viewBox="0 0 40 40" aria-hidden="true"><path d="M10 30L30 10M14 10h16v16" fill="none" stroke="currentColor" stroke-width="2.2"/></svg></div>
  <div class="cpc cpb rv d1" id="press2"><div class="eye"><b>PARTNERS &amp; PRESS</b></div><h2 class="d">Partners<br><span class="cy">&amp; press.</span></h2><p>Some of our favorite moments started with a simple conversation. We have partnered with all different types of organizations, brands, celebrities, and athletes...</p><p>Have a partnership idea or want to create a moment? Reach out.</p><div class="row"><a class="btn blue" href="mailto:info@swishbreaks.com">info@swishbreaks.com</a></div><small>Press kit (logos, founder photos, fast facts) {NEED('Needed')}</small><svg class="cpa" viewBox="0 0 40 40" aria-hidden="true"><path d="M10 30L30 10M14 10h16v16" fill="none" stroke="currentColor" stroke-width="2.2"/></svg></div>
 </div>
</section>
<section class="crew" id="team">
  <div class="band" style="background-image:url(assets/ff/ff-6139.jpg)"></div>
  <div class="in-wrap">
    <h2 class="d rv">Leadership and management</h2>
    <div class="bar"><div class="tabs" role="tablist" aria-label="Team"><button class="tab" role="tab" aria-selected="true" data-t="lead">FRONT OFFICE</button><button class="tab" role="tab" aria-selected="false" data-t="mgmt">TEAM CAPTAINS</button></div></div>
    <div class="pgrid" data-g="lead">{''.join(pcard(*p) for p in LEAD)}</div>
    <div class="pgrid" data-g="mgmt" hidden>{''.join(pcard(*p) for p in MGMT)}</div>
    <div class="roster" data-g="lead">{''.join(rrow(i + 1, *p) for i, p in enumerate(LEAD))}</div>
    <div class="roster" data-g="mgmt" hidden>{''.join(rrow(i + 1, *p) for i, p in enumerate(MGMT))}</div>
  </div>
</section>
<section class="sec ppold">
 <div class="two">
  <div class="ppan rv" id="careers"><img src="assets/hero/slide1.jpg" alt="" loading="lazy" style="object-position:50% 60%"><div class="pwrap"><div class="eye"><b>CAREERS</b></div><h2 class="d">Join<br><span class="cy">the team.</span></h2><p>We are always looking for great talent...send us a message and let us know why we would be crazy not to hire you...</p><div class="row"><a class="hgo" href="mailto:careers@swishbreaks.com"><span>Reach out to careers@swishbreaks.com</span><i aria-hidden="true">→</i></a></div></div></div>
  <div class="ppan rv d1" id="press"><img src="assets/brand/nba-store.jpg" alt="" loading="lazy" style="object-position:50% 30%"><div class="pwrap"><div class="eye"><b>PARTNERS &amp; PRESS</b></div><h2 class="d">Partners<br><span class="cy">&amp; press.</span></h2><p>Some of our favorite moments started with a simple conversation. We have partnered with all different types of organizations, brands, celebrities, and athletes...</p><p>Have a partnership idea or want to create a moment? Reach out.</p><div class="row"><a class="btn blue" href="mailto:info@swishbreaks.com">info@swishbreaks.com</a></div><small>Press kit (logos, founder photos, fast facts) {NEED('Needed')}</small></div></div>
 </div>
</section>'''
about_js = '''<script>(()=>{const c=document.querySelector('.chap');if(!c||matchMedia('(prefers-reduced-motion:reduce)').matches)return;c.classList.add('anim');new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){c.classList.add('go');o.disconnect()}},{threshold:0,rootMargin:'0px 0px -30% 0px'}).observe(c)})()</script><script>/* 12/17 trust bar = the homepage one (Version C notes, Steven: rotate up to 2 more rows). Row 2 = homepage row 2 (Swish's own "20 hours a day. 7 days a week." + 3 platforms). ?stats=static = no rotation; off under Reduce Motion */
(()=>{const sec=document.getElementById('stats');if(!sec||matchMedia('(prefers-reduced-motion:reduce)').matches||/[?&]stats=static/.test(location.search))return;
const STATROWS=[[['20','Hours live a day'],['7','Days a week'],['3','Platforms']]];
const st=[...sec.querySelectorAll('.stat')],rows=[st.map(x=>[x.querySelector('.n').dataset.v+x.querySelector('.n').dataset.s,x.querySelector('.l').textContent]),...STATROWS.slice(0,2)];
let ri=0,hov=false,vis=false,tm=0;sec.addEventListener('mouseenter',()=>hov=true);sec.addEventListener('mouseleave',()=>hov=false);
new IntersectionObserver(es=>vis=es[0].isIntersecting,{threshold:.3}).observe(sec);
const dots=document.createElement('div');dots.className='sdots';dots.setAttribute('aria-hidden','true');dots.innerHTML=rows.map((_,k)=>`<i${k?'':' class="on"'}></i>`).join('');sec.style.position='relative';sec.appendChild(dots);
st.forEach(x=>x.classList.add('rot'));
const swap=()=>{if(hov||!vis||document.hidden)return;ri=(ri+1)%rows.length;const r=rows[ri];[...dots.children].forEach((d,k)=>d.classList.toggle('on',k===ri));
 st.forEach((x,i)=>[x.querySelector('.n'),x.querySelector('.l')].forEach((el,j)=>{el.animate([{transform:'none',opacity:1},{transform:'translateY(-45%)',opacity:0}],{duration:380,easing:'cubic-bezier(.55,0,.75,.2)',delay:i*90+j*40,fill:'forwards'}).onfinish=()=>{el.textContent=r[i][j];el.animate([{transform:'translateY(45%)',opacity:0},{transform:'none',opacity:1}],{duration:520,easing:'cubic-bezier(.16,1,.3,1)',fill:'forwards'});};}));};
const go=()=>{if(sec.classList.contains('in')&&!tm)setTimeout(()=>{if(!tm)tm=setInterval(swap,6000);},2600);};new MutationObserver(go).observe(sec,{attributes:true,attributeFilter:['class']});go();})();</script>
<script>(()=>{const rows=[...document.querySelectorAll('#mix .mr')],im=[...document.querySelectorAll('#mph img')];if(!rows.length)return;const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let cur=0,t=null,hold=false,vis=false;
const set=i=>{cur=i;rows.forEach((r,k)=>{r.classList.toggle('on',k===i);r.setAttribute('aria-pressed',k===i)});im.forEach((m,k)=>m.classList.toggle('on',k===i));const r=rows[i];r.classList.remove('on');void r.offsetWidth;r.classList.add('on')};
const mx=document.querySelector('#mix');const go=()=>{mx.classList.toggle('held',hold);clearTimeout(t);if(RM||hold||!vis)return;t=setTimeout(()=>{set((cur+1)%rows.length);go()},5000)};
rows.forEach((r,i)=>{r.addEventListener('mouseenter',()=>{hold=true;mx.classList.add('held');clearTimeout(t);if(!rows.some(x=>x.classList.contains('open')))set(i)});r.setAttribute('aria-controls','mrd'+i);r.setAttribute('aria-expanded','false');r.addEventListener('click',()=>{hold=true;mx.classList.add('held');clearTimeout(t);set(i);if(document.body.classList.contains('mrdoff'))return;const was=r.classList.contains('open');rows.forEach(x=>{x.classList.remove('open');x.setAttribute('aria-expanded','false')});if(!was){r.classList.add('open');r.setAttribute('aria-expanded','true')}});r.addEventListener('focus',()=>{hold=true;set(i)})});
document.querySelector('#mix').addEventListener('mouseleave',()=>{if(rows.some(x=>x.classList.contains('open')))return;hold=false;go()});
new IntersectionObserver(es=>{vis=es[0].isIntersecting;go()},{threshold:.4}).observe(document.querySelector('#mph'));set(0)})();$$('.crew .tab').forEach(b=>b.onclick=()=>{$$('.crew .tab').forEach(x=>x.setAttribute('aria-selected',x===b));$$('.pgrid,.roster').forEach(g=>{g.hidden=g.dataset.g!==b.dataset.t;g.querySelectorAll('.card,.rr').forEach(c=>c.classList.add('in'))})});</script>'''

# ---------------- COMMUNITY ----------------
HITS = [('ae', 'Anthony Edwards', 'Eminence Logoman Patch Auto 1/1'), ('kobe', 'Kobe Bryant', 'Prizm Gold'), ('elly', 'Elly De La Cruz', 'Topps Dynasty Patch Auto RC 1/1'),
        ('clark', 'Caitlin Clark', 'Panini Royalty Green Kaboom RC 1/1'), ('steph', 'Stephen Curry', 'Flawless Star Swatches Patch Auto 1/1'),
        ('wemby', 'Victor Wembanyama', 'Flawless Star Swatches Patch RC 1/1'), ('flagg', 'Cooper Flagg', '’25 Topps Midnight Rookie Patch Auto 1/1'),
        ('brunson', 'Jalen Brunson', '25–26 Topps Chrome Ultraviolet 1/1 Superfractor'), ('leclerc', 'Charles Leclerc', 'Topps Dynasty F1 · Ferrari 1/1'),
        ('sga', 'Dončić · SGA · Trae Young', 'Flawless Triple Logoman 1/1')]
def hit(h):
    k, n, s = h
    return f'''<article class="hit" data-v="assets/rips/{k}.mp4"><div class="m"><img src="assets/hits/card-{k}.jpg" alt="{e(n)}, {e(s)}" loading="lazy"><video muted loop playsinline preload="none"></video><span class="wr"><span class="dot"></span>WATCH THE RIP</span></div>
<h4>{e(n)}</h4><p>{e(s)}</p><div class="by"><span><em>PULLED BY</em><u>Needed</u></span><span><em>BREAKER</em><u>Needed</u></span><span><em>DATE</em><u>Needed</u></span></div></article>'''
community = f'''{hero('assets/ff/ff-5786.jpg', 'Collectors from everywhere in one place.', 'The Swish', 'Community.', 'Swish is more than the breaks. It’s a community where the breaker knows your favorite team, the chat that goes crazy when a hit comes, and the hobbyist who show up night after night. Here’s how to stay in it.',
 '<a class="btn" href="#wall">The Big Hits Wall</a><a class="btn" href="#reserve">Swish Reserve</a>', ('BIG HITS WALL', 'SWISH RESERVE'), 'center 55%')}
<section class="sec" id="wall">
 {tag('C3 12/16 v2 · Swish Community. Built from the homepage Big Hits (ring, lime button, hit cards: hover plays the rip). Copy from the client doc; the doc has no page headline, so the hero says “Swish Community” (the page name). The 10 hits = the homepage set; who pulled each, breaker and date are not supplied yet. Code of Conduct: heading only in the doc. Swish Reserve body copy: “Need copy here” in the doc. The form sends nothing. Hero = homepage slide 1 (the National), Reserve band = Release Day photo (our picks). FX pass 12/16, rejected, kept as ?fx=on: hero photo settles + headline rises, headlines wipe up; ?ticker=on adds an outlined marquee, off by default 12/16 (words = the doc line “Pulled live. Celebrated together.”). Reserve form = compact card (?form=big = full width).', 'right:var(--pad);top:30px')}
 <div class="wallhd">
  <div><div class="eye rv"><b>SWISH COMMUNITY</b></div><h2 class="d rv">The Big<br><span class="cy">Hits Wall</span></h2><div class="tg rv d1">Pulled live. Celebrated together.</div><p class="rv d1">The best pulls from our streams, relive the moment.</p><a class="hgo rv d2" href="watch.html"><span>Catch the Next One Live</span><i aria-hidden="true">→</i></a></div>
  <div class="wslot rv d1">{RING}<img src="assets/imgAELogomanCard.jpg" alt="Panini Eminence Logoman Patch Auto, Anthony Edwards, 1/1"></div>
 </div>
 <div class="wall">{''.join(hit(h) for h in HITS)}</div>
</section>
{mq(['Pulled live', 'Celebrated together'])}
<section class="sec" id="conduct"><div class="cocold"><div class="cocd rv"><h2 class="d">Code of<br><span class="cy">Conduct.</span></h2><div>{NEED()}</div></div><div class="ccp" aria-label="Code of Conduct, placeholders">{''.join(f'<div class="rv d{i}"><b>0{i+1}</b><span>Guideline</span>{NEED()}</div>' for i in range(4))}</div></div>
<!-- 12/18 Liz: Code of Conduct copy from the Page Copy doc (Swish Community > Code of Conduct), word for word. ?coc=old = placeholder version -->
<div class="cocnew cocv1"><div class="cocd rv"><h2 class="d">Streamer Code<br><span class="cy">of Conduct.</span></h2><div><div class="tg">Every Swish stream should be the best seat in the hobby.</div><p class="cci">Our breakers are the face of Swish. When they’re live, they’re holding the trust of you and every collector who bought a spot. This code applies to every Swish streamer on Whatnot, Fanatics Live and TikTok: on stream, in chat, in DMs, on social and at events.</p></div></div>
<div class="ccp ccr">{''.join(f'<div class="rv d{i}"><b>0{i+1}</b><span>{t}</span><ul>{"".join(f"<li>{x}</li>" for x in L)}</ul></div>' for i,(t,L) in enumerate([
 ('Run Every Break Clean',['Open product on camera and keep every pack, card and hit in frame from rip to sleeve.','Run giveaways and promotions exactly as advertised.']),
 ('Respect Everyone in the Room',['Zero tolerance for hate speech, discrimination or harassment, from you or in your chat. Remove it the moment it shows up.','Never mock, call out or pile on a buyer, including after a rough break.','Keep disagreements calm and take them to DMs or support, not the stream.']),
 ('Protect Our Collectors',['Never share a buyer’s name, address, order details or personal information on stream.','Every sale goes through the platform.']),
 ('Represent Swish Everywhere',['This code follows you off stream: on social, in DMs and at events.'])]))}</div>
<div class="ccs rv"><b>See Something?</b><p>If something on a Swish stream didn’t sit right, tell us at <a href="mailto:info@swishbreaks.com">info@swishbreaks.com</a>. Every email gets reviewed.</p></div></div>
<!-- 12/18 Liz: rules now open/close rows by default (cl.js), ?coc=cards = B cards. Earlier: Liz picked mock B (sticky split): headline, intro and See Something pinned left; the four rule groups scroll on the right. ?coc=v1 = the numbered cards, ?coc=old = placeholders. "Rule 01-04" labels and the button text are ours, not the doc's -->
<div class="cocb"><div class="cbl rv"><h2 class="d">Streamer Code<br><span class="cy">of Conduct.</span></h2><div class="tg">Every Swish stream should be the best seat in the hobby.</div><p class="cci">Our breakers are the face of Swish. When they’re live, they’re holding the trust of you and every collector who bought a spot. This code applies to every Swish streamer on Whatnot, Fanatics Live and TikTok: on stream, in chat, in DMs, on social and at events.</p><div class="cbp" aria-hidden="true"><span class="cbn">Rule <b>01</b> / 04</span><span class="cbt"><i></i><i></i><i></i><i></i></span></div>
<div class="cbs"><b>See Something?</b><p>If something on a Swish stream didn’t sit right, tell us at info@swishbreaks.com. Every email gets reviewed.</p><a class="hgo" href="mailto:info@swishbreaks.com"><span>Email info@swishbreaks.com</span><i aria-hidden="true">→</i></a></div></div>
<div class="cbr">{''.join(f'<div class="cbg rv d{i}"><small>Rule 0{i+1}</small><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in L)}</ul></div>' for i,(t,L) in enumerate([
 ('Run Every Break Clean',['Open product on camera and keep every pack, card and hit in frame from rip to sleeve.','Run giveaways and promotions exactly as advertised.']),
 ('Respect Everyone in the Room',['Zero tolerance for hate speech, discrimination or harassment, from you or in your chat. Remove it the moment it shows up.','Never mock, call out or pile on a buyer, including after a rough break.','Keep disagreements calm and take them to DMs or support, not the stream.']),
 ('Protect Our Collectors',['Never share a buyer’s name, address, order details or personal information on stream.','Every sale goes through the platform.']),
 ('Represent Swish Everywhere',['This code follows you off stream: on social, in DMs and at events.'])]))}</div></div></section>
{band('assets/ff/ff-7686.jpg', f"""<div class="rtx"><div class="eye rv"><b>SWISH COMMUNITY</b></div><h2 class="d big rv">Swish<br><span class="cy">Reserve.</span></h2><div class="tg rv d1">By invitation only.</div><p class="lead rv d1">{NEED()}</p></div>
<form class="rform rv d2" id="rform">
<label>Name<input name="name" autocomplete="name" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
<label>Platform<span class="sel"><select name="platform"><option>Whatnot</option><option>Fanatics Live</option><option>TikTok</option></select></span></label>
<label class="w">Whatnot, Fanatics Live or TikTok username<input name="user" required></label>
<label class="w w2">What you collect<input name="collect"></label>
<label class="w w2">Who referred you (optional)<input name="ref"></label>
<div class="go"><button class="hgo" type="submit"><span>Request an Introduction</span><i aria-hidden="true">→</i></button><small>We'll be in touch if it's a fit.</small></div></form>""", 'center 25%', 'reserve')}'''
community_js = '''<script>$('#rform').addEventListener('submit',e=>{e.preventDefault();const s=$('#soon');s.textContent='Request sent · prototype (nothing is submitted)';s.classList.add('on');setTimeout(()=>s.classList.remove('on'),2200)});</script>'''

# ---------------- LEARN ----------------
PLC = {'whatnot':'#fef04a','fanatics':'#e8402f','tiktok':'#fe2c55'}  # glow colours sampled from the supplied logos
PLG = {'whatnot':'whatnot','fanatics':'fanatics-live','tiktok':'tiktok'}
PLAT = [('whatnot', 'Whatnot', 'breaks-wn', '#04a5fe'), ('fanatics', 'Fanatics Live', 'bats-fl', '#57fc05'), ('tiktok', 'TikTok', 'breaks-tt', '#04a5fe')]
FMTS = [('Team breaks', 'Buy a team and get every card of that team pulled in the break.'), ('Player/Character breaks', 'Buy a player/character and get every card of that player.'),
        ('Random team breaks', 'Teams are assigned at random once every spot is filled.'), ('Pokémon breaks', 'Buy a character or type and get every card of that character or type pulled in the break.')]
learn = f'''{hero('assets/ff/ff-7183.jpg', 'New to breaks or new to Swish? Start here.', 'Breaks,', 'Explained.', '',
 '<a class="btn" href="#breaks-101">Breaks 101</a><a class="btn" href="#join">How to join</a>', ('BREAKS 101', 'HOW TO JOIN'), 'center 30%')}
<section class="sec" id="breaks-101">
 {tag('C3 12/16 v2 · Learn. Copy from the client doc. Format numbers, the “3–5” stat and the platform tiles are layout (homepage stats + channel tiles), not new copy. Team sheets: none supplied yet. Hero = homepage slide 2 (our pick). Platform tiles reuse the channel covers. FX pass 12/16, rejected, kept as ?fx=on: hero photo settles + headline rises, headlines wipe up; ?ticker=on adds an outlined marquee, off by default 12/16 (words = the four format names), formats stack as you scroll (?fx=off = 4-column row).', 'right:var(--pad);top:30px')}
 <div class="hd"><div><div class="eye rv"><b>BREAKS 101</b></div><h2 class="d rv">What is a<br><span class="cy">card break?</span></h2></div>
 <div class="side rv d1"><p>A break is when a breaker opens a sealed product live on stream, and every card goes to whoever owns the matching spot: a team, a player or a random slot.</p></div></div>
 <div class="eye rv"><b>BREAK FORMATS</b></div>
 <div class="hxstk">{''.join(f'<div class="sk" style="--i:{i}"><div class="n">0{i+1}</div><div><h3>{e(a)}</h3><p>{e(b)}</p></div></div>' for i, (a, b) in enumerate(FMTS))}</div>
 <div class="fmts" style="margin-top:30px">{''.join(f'<div class="rv d{i}"><div class="n">0{i+1}</div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(FMTS))}</div>
 <div class="after rv"><div class="stat"><div class="n">3–5</div><div class="l">Business days to ship</div></div>
  <div><div class="eye"><b>AFTER THE HIT</b></div><p>Your cards ship within 3-5 business days. When base cards don't ship, we donate them.<br>Questions about an order? Head to <a href="#" data-soon>Help</a>.</p></div></div>
</section>
{mq([a for a, b in FMTS])}
{band('assets/ff/ff-6430.jpg', f"""<div class="eye rv"><b>TEAM SHEETS</b></div><h2 class="d big rv">Team<br><span class="cy">sheets.</span></h2><p class="lead rv d1">Know what's in play before you grab a spot. Each team sheet shows the key cards for every team in the product we're breaking.</p><div class="row rv d2">{NEED('Team sheets needed')}</div>""", 'center 40%', 'team-sheets')}
<section class="sec cp3 ts3" id="team-sheets-2"><div class="wrow rv"><figure class="wfr"><img src="assets/ff/ff-6430.jpg" alt="Swish at Fanatics Fest NYC" loading="lazy"></figure><div class="wtx"><div class="eye"><b>TEAM SHEETS</b></div><h2 class="d">Team<br><span class="cy">sheets.</span></h2><p>Know what's in play before you grab a spot. Each team sheet shows the key cards for every team in the product we're breaking.</p><div class="row">{NEED('Team sheets needed')}</div></div></div></section>
<section class="sec" id="join">
 <div class="hd"><div><div class="eye rv jeye"><b>HOW TO JOIN</b></div><h2 class="d rv">How to join<br><span class="cy">a Swish break.</span></h2></div></div>
 <div class="jtiles">{''.join(f'<a class="c cov" style="--cc:{cc};--pg:{PLC[k]}" href="join-{k}.html"><div class="im"><img src="assets/ch/cover/{cov}.webp" alt="" loading="lazy"></div><div class="jlg" aria-hidden="true"><img src="assets/platforms/{PLG[k]}.png" alt="" loading="lazy"></div><h3>{n}</h3><span class="jlink">How to join a Swish break on {n} <i>→</i></span></a>' for k, n, cov, cc in PLAT)}</div>
</section>'''

def join(k, n, cov, cc):
    steps = [e(f'Download {n} and create an account.'), 'Follow Swish: @SwishBreaks', 'Turn on notifications so you know when we go live.',
             'Join the stream, pick your spot and check out.', 'Watch as your cards get opened live.']
    return f'''{hero('assets/ff/ff-6062.jpg', 'How to join', 'How to join a Swish break', f'on {n}.', '',
 '<a class="btn" href="#steps">The 5 steps</a>', ('', ''), 'center 40%')}
<section class="sec" id="steps">
 {tag(f'C3 12/16 v2 · How to Join on {n}. Copy from the client doc (one page per platform). The Swish handle is blank in the doc. Tile = the {n} channel cover. The “The 5 steps” and “Watch Swish Live” button labels are ours. FX pass 12/16, rejected, kept as ?fx=on: the step in the middle of the screen lights up.', 'right:var(--pad);top:30px')}
 <a class="crumb" href="learn.html#join">← Learn</a>
 <div class="jwrap"><div class="c cov in" style="--cc:{cc}"><div class="im"><img src="assets/ch/cover/{cov}.webp" alt="Swish at Fanatics Fest NYC"></div></div>
 <ol class="jsteps">{''.join(f'<li class="rv"><div class="n">0{i+1}</div><span>{s}</span></li>' for i, s in enumerate(steps))}</ol></div>
</section>
{band('assets/ff/ff-6789.jpg', '''<div class="eye rv"><b>HOW TO JOIN</b></div><h2 class="d big rv">First<br><span class="cy">break?</span></h2><p class="lead rv d1">Say hi in chat and let us know. We’ll answer your questions.</p><div class="row rv d2"><a class="hgo" href="watch.html"><span>Watch Swish Live</span><i aria-hidden="true">→</i></a></div>''')}'''


# ---------------- CHANNELS CONCEPTS (12/16 review page, not linked) ----------------
ROOM = ''.join((lambda n, k, pf, cov, vid, names, nm, what, live: f'<button class="scr" type="button" style="--cc:{CC[k]}" data-i="{i}"><span class="im">{media(cov, vid, n, pf)}</span><b>{e(n)}</b><em>{pf}</em></button>')(*ccdata(c)) for i, c in enumerate(CARDS))
ROOMI = ''.join((lambda n, k, pf, cov, vid, names, nm, what, live: f'<div class="ri" data-i="{i}" style="--cc:{CC[k]}" hidden>{info(n, pf, names, nm, what, live, k)}</div>')(*ccdata(c)) for i, c in enumerate(CARDS))
CCCSS = r"""<style>
"""+DCSS+r"""
.cch{padding:140px var(--pad) 40px}.cch h1{font-size:clamp(34px,4vw,80px)}.cch p{max-width:680px;font-weight:300;opacity:.85;font-size:var(--bl)}
.cct{display:flex;align-items:baseline;gap:18px;padding:80px var(--pad) 26px;border-top:1px solid #ffffff1f}.cct b{font:900 clamp(22px,2.2vw,44px)/1 var(--f-d);text-transform:uppercase}.cct span{font:ultra-condensed 700 12px var(--f-c);letter-spacing:.14em;text-transform:uppercase;color:var(--lime)}.cct p{margin:0 0 0 auto;max-width:520px;font-weight:300;opacity:.8;font-size:var(--bt)}
.plat{font:ultra-condensed 700 clamp(11px,.8vw,14px) var(--f-c);letter-spacing:.12em;text-transform:uppercase}
.names{font:ultra-condensed 700 clamp(12px,.8vw,15px)/1.35 var(--f-c);letter-spacing:.05em;text-transform:uppercase;opacity:.8;margin:0 0 18px}.names i{font-style:normal;color:var(--lime)}
dd{margin:0 0 14px;font-size:var(--bt);font-weight:300;line-height:1.5;opacity:.9}
.im{position:relative;display:block;aspect-ratio:9/16;border-radius:12px;overflow:hidden;background:#000}
.im img,.im video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.im video{inset:auto;left:3.4%;top:2.1%;width:93.2%;height:95.8%;border-radius:4px;opacity:0;transition:opacity .4s}
.im video.pl{opacity:1}
/* A · feed */
.feed{height:100vh;overflow-y:auto;scroll-snap-type:y mandatory;scrollbar-width:none;position:relative;background:var(--ink)}.feed::-webkit-scrollbar{display:none}
.fs{position:relative;height:100vh;scroll-snap-align:start;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:clamp(30px,4vw,90px);padding:80px var(--pad) 40px;overflow:hidden;isolation:isolate}
.fbg{position:absolute;inset:-10%;z-index:-2;background:center/cover;filter:blur(70px) saturate(1.5);opacity:.5}
.fs::after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(60% 70% at 50% 50%,#0000,#0A0A0Ccc)}
.fph{height:min(74vh,760px);aspect-ratio:9/16;margin:0}.fph .im{height:100%;box-shadow:0 0 0 2px var(--cc),0 0 100px -10px var(--cc),0 40px 90px #000c;transition:transform .8s var(--ease)}
.fs:not(.vis) .fph .im{transform:scale(.92)}
.fn{font:700 clamp(40px,4.4vw,96px)/1 var(--f-b);letter-spacing:-.03em;color:transparent;-webkit-text-stroke:1.5px var(--cc);margin-bottom:22px}.fn i{font-style:normal;font-size:.35em;-webkit-text-stroke:0;color:#ffffff80;letter-spacing:.06em}
.fl h3{font:900 clamp(34px,3.8vw,84px)/.92 var(--f-d);text-transform:uppercase;margin:12px 0 30px}
.fl,.fr{transition:opacity .6s,transform .8s var(--ease)}.fs:not(.vis) .fl{opacity:0;transform:translateX(-30px)}.fs:not(.vis) .fr{opacity:0;transform:translateX(30px)}
.fr .crewrow{margin-bottom:14px}
.fdots{position:absolute;right:calc(var(--pad)/2);top:50%;transform:translateY(-50%);display:grid;gap:10px;z-index:5}
.fdots b{width:8px;height:8px;border-radius:50%;background:#ffffff40;transition:background .3s,transform .3s}.fdots b.on{background:#fff;transform:scale(1.4)}
.fhint{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);z-index:5;font:ultra-condensed 700 11px var(--f-c);letter-spacing:.16em;text-transform:uppercase;opacity:.7}
.fwrap{position:relative}
/* B · control room */
.room{padding:10px var(--pad) 70px;background:var(--ink)}
.scrs{display:flex;gap:10px;height:min(52vh,560px);align-items:stretch}
.scr{flex:1 1 0;min-width:0;padding:0;border:0;background:none;color:#fff;cursor:pointer;display:flex;flex-direction:column;gap:10px;text-align:left;transition:flex-grow .6s var(--ease),opacity .4s}
.scr .im{flex:1;aspect-ratio:auto;border-radius:10px;box-shadow:0 0 0 1px #ffffff1a;transition:box-shadow .4s}
.scr .im img{object-fit:cover;object-position:50% 30%}.scr .im video{inset:0;left:0;top:0;width:100%;height:100%;border-radius:0}
.scr b{font:900 clamp(10px,.8vw,15px)/1.1 var(--f-d);text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.scr em{font:ultra-condensed 700 10px var(--f-c);font-style:normal;letter-spacing:.12em;text-transform:uppercase;color:var(--cc)}
.scrs.has .scr{opacity:.38}.scrs .scr.on{flex-grow:3.6;opacity:1}.scr.on .im{box-shadow:0 0 0 2px var(--cc),0 0 60px -6px var(--cc)}
.rpanel{display:grid;grid-template-columns:minmax(0,1fr);margin-top:34px;min-height:220px}
.ri{display:grid;grid-template-columns:auto auto minmax(0,1fr) auto;align-items:center;gap:20px 40px}.ri[hidden]{display:none}
.ri h3{font:900 clamp(28px,2.8vw,60px)/1 var(--f-d);text-transform:uppercase;margin:0}.ri .plat{grid-row:1;grid-column:1/-1}.ri .crewrow,.ri .names{margin:0}.ri dl{display:none}
/* C · card spread */
.spread{position:relative;height:min(86vh,860px);overflow:clip;background:radial-gradient(50% 60% at 50% 100%,#0182FD33,#0000 70%),var(--ink)}
.kc{container-type:inline-size;position:absolute;left:50%;bottom:9%;width:clamp(150px,12vw,230px);aspect-ratio:9/16;margin-left:calc(clamp(150px,12vw,230px)/-2);padding:0;border:0;background:none;color:#fff;cursor:pointer;transform-origin:50% 160%;transform:rotate(calc((var(--i) - 4)*7deg));transition:transform .7s var(--ease),z-index 0s;perspective:1400px;z-index:1}
.kc:hover{z-index:4;transform:rotate(calc((var(--i) - 4)*7deg)) translateY(-40px)}
.kin{position:absolute;inset:0;transform-style:preserve-3d;transition:transform .9s var(--ease)}
.kf,.kb{position:absolute;inset:0;backface-visibility:hidden;border-radius:12px}
.kf .im{height:100%;box-shadow:0 0 0 1px #ffffff26,0 20px 40px #000a}
.kb{transform:rotateY(180deg);background:linear-gradient(160deg,#1a1a20,#0c0c0f);box-shadow:0 0 0 2px var(--cc),0 0 60px -10px var(--cc);padding:9cqw 8cqw;text-align:left;overflow:hidden;display:flex;flex-direction:column}
.kb .plat{font-size:4.6cqw}.kb h3{font:900 10cqw/1 var(--f-d);text-transform:uppercase;margin:3cqw 0 5cqw}.kb .crewrow{margin-bottom:3cqw}.kb .crewrow img,.kb .crewrow span{width:11cqw;height:11cqw;margin-left:-3cqw;font-size:4cqw}.kb .names{font-size:4.6cqw;margin-bottom:5cqw}.kb dl{margin:0 0 4cqw}.kb .dt{font-size:4.2cqw}.kb dd{font-size:4.8cqw;margin-bottom:4cqw}.kb dd:last-of-type{display:none}.kb dt:last-of-type{display:none}.kb .need{font-size:3.8cqw;padding:1.2cqw 3cqw;letter-spacing:.08em}.kb .hgo{height:15cqw;padding:0 6cqw;gap:3cqw;font-size:4.4cqw;margin-top:auto;align-self:flex-start}
.spread.has .kc:not(.on){opacity:.25}
.kc.on{z-index:5;transform-origin:50% 50%;transform:translateY(-15vh) scale(1.6)}
.kc.on .kin{transform:rotateY(180deg)}
.khint{position:absolute;left:50%;top:40px;transform:translateX(-50%);font:ultra-condensed 700 11px var(--f-c);letter-spacing:.16em;text-transform:uppercase;opacity:.7;white-space:nowrap}
@media (max-width:760px),(pointer:coarse) and (max-height:500px){
 .fs{grid-template-columns:1fr;align-content:center;gap:14px;padding:70px var(--pad) 30px}.fph{height:46vh;justify-self:center;order:-1}.fl h3{font-size:30px;margin:6px 0 14px}.fn{font-size:34px;margin-bottom:8px}.fr{display:none}
 .scrs{overflow-x:auto;height:50vh}.scr{flex:0 0 26vw}.scrs .scr.on{flex:0 0 52vw}.ri{grid-template-columns:1fr}
 .kc{width:28vw;margin-left:-14vw;transform-origin:50% 180%;transform:rotate(calc((var(--i) - 4)*6deg))}.kc.on{transform:translateY(-18vh) scale(2)}
 .cct{flex-wrap:wrap}.cct p{margin:0}
}
</style>"""
concepts = f'''{CCCSS}<style>{HFCSS}</style>
<section class="cch"><div class="eye"><b>REVIEW · WATCH CHANNELS</b></div><h1 class="d">Channel<br><span class="cy">directions.</span></h1><p>Quick working mockups with the real covers, clips and crew, to compare before we build one into the Watch page. Copy is the doc’s; nothing here is final styling.</p></section>
<div class="cct"><span>D · NEW</span><b>Feed + channel guide</b><p>A + B together: A’s full-screen feed, with B’s playing screens as a guide down the side. Every channel’s name and platform is always showing; scroll to go one by one, or click any channel to jump to it. On phones the guide becomes a strip across the top.</p></div>
<div class="dwrap"><div class="dfeed" id="dfeed">{DFEED}</div><nav class="drail" id="drail" aria-label="Channels"><div class="drh">Channels</div>{DRAIL}</nav></div>
<div class="cct"><span>A</span><b>Vertical feed</b><p>Scroll inside the box: each channel fills the screen like a TikTok or Whatnot feed and snaps one at a time.</p></div>
<div class="fwrap"><div class="feed" id="feed">{FEED}</div><div class="fdots" id="fdots">{"<b></b>" * len(CARDS)}</div><div class="fhint">Scroll for the next channel ↓</div></div>
<div class="cct"><span>B</span><b>Control room</b><p>Every channel’s screen plays at once. Hover (tap on phones) to bring one up; the rest dim. 9 channels share 7 clips (Swish Breaks is on all 3 platforms), so some screens repeat.</p></div>
<section class="room"><div class="scrs" id="scrs">{ROOM}</div><div class="rpanel">{ROOMI}</div></section>
<div class="cct"><span>C</span><b>Card spread</b><p>The 9 covers fanned like a hand of cards. Click one: it lifts and flips to its back with the crew, what they break and the Watch button. Click again to put it back.</p></div>
<section class="spread" id="spread"><div class="khint">Pick a card</div>{SPREAD}</section>'''
concepts_js = r"""<script>
const lazyPlay=(v,on)=>{if(!v)return;if(on){if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('pl')).catch(()=>{})}else{v.pause()}};
/* A */(()=>{const f=$('#feed'),sl=$$('#feed .fs'),d=$$('#fdots b');const io=new IntersectionObserver(es=>es.forEach(x=>{const i=sl.indexOf(x.target),on=x.intersectionRatio>.6;x.target.classList.toggle('vis',on);lazyPlay(x.target.querySelector('video'),on);if(on)d.forEach((b,j)=>b.classList.toggle('on',j===i))}),{root:f,threshold:[0,.6]});sl.forEach(s=>io.observe(s))})();
/* B */(()=>{const w=$('#scrs'),sc=$$('.scr'),ri=$$('.ri');const go=i=>{w.classList.add('has');sc.forEach((s,j)=>s.classList.toggle('on',j===i));ri.forEach((r,j)=>r.hidden=j!==i)};
 new IntersectionObserver(es=>sc.forEach(s=>lazyPlay(s.querySelector('video'),es[0].isIntersecting))).observe(w);
 sc.forEach((s,i)=>{s.addEventListener('mouseenter',()=>go(i));s.onclick=()=>go(i)});go(0)})();
/* D */(()=>{const f=$('#dfeed'),sl=$$('#dfeed .fs'),rs=$$('.dr'),rail=$('#drail');let cur=0;
 const io=new IntersectionObserver(es=>es.forEach(x=>{const i=sl.indexOf(x.target),on=x.intersectionRatio>.6;x.target.classList.toggle('vis',on);lazyPlay(x.target.querySelector('.fph video'),on);if(on){cur=i;rs.forEach((r,j)=>r.classList.toggle('on',j===i));const r=rs[i];if(rail.scrollWidth>rail.clientWidth+2)rail.scrollTo({left:r.offsetLeft-rail.clientWidth/2+r.offsetWidth/2,behavior:'smooth'})}}),{root:f,threshold:[0,.6]});sl.forEach(s=>io.observe(s));
 rs.forEach((r,i)=>r.onclick=()=>{if(Math.abs(i-cur)<2){f.scrollTo({top:sl[i].offsetTop,behavior:'smooth'});return}f.classList.add('jmp');setTimeout(()=>{f.scrollTop=sl[i].offsetTop;f.classList.remove('jmp')},190)});
 new IntersectionObserver(es=>rs.forEach(r=>lazyPlay(r.querySelector('video'),es[0].isIntersecting))).observe(f)})();
/* C */(()=>{const sp=$('#spread'),ks=$$('.kc');ks.forEach(k=>k.onclick=e=>{if(e.target.closest('.hgo'))return;const on=!k.classList.contains('on');ks.forEach(x=>{x.classList.remove('on');lazyPlay(x.querySelector('video'),false)});k.classList.toggle('on',on);sp.classList.toggle('has',on)})})();
</script>"""
PAGES_EXTRA = {'channels-concepts.html': page('watch', 'Channels concepts (review)', concepts, concepts_js)}

PAGES = {'watch.html': page('watch', 'Watch', watch, watch_js), 'about.html': page('about', 'About', about, about_js),
         'community.html': page('community', 'Swish Community', community, community_js), 'learn.html': page('learn', 'Learn', learn)}
for k, n, cov, cc in PLAT:
    PAGES[f'join-{k}.html'] = page('learn', f'How to Join on {n}', join(k, n, cov, cc), cls='ip-join')
# ---- 12/17 "Mock all four" (?mock=on): homepage Big Hits pinned ring x3 + Meet the Crew band on About. Copy is the doc's; ring words repeat doc words ----
def _ins(f, pat, html, before=True):
    m = re.search(pat, PAGES[f]); assert m, (f, pat)
    i = m.start() if before else m.end()
    PAGES[f] = PAGES[f][:i] + html + PAGES[f][i:]
_fm = ''.join(f'<li><i>0{i+1}</i><b>{e(a)}</b>{e(b)}</li>' for i, (a, b) in enumerate(FMTS))
_ins('learn.html', r'<section class="sec" id="breaks-101">', pin2('pin-learn',
    '<h2 class="d">Breaks<br><span class="cy">101</span></h2><div class="tg">What is a card break?</div><p>A break is when a breaker opens a sealed product live on stream, and every card goes to whoever owns the matching spot: a team, a player or a random slot.</p>',
    f'<b class="hk">Break formats</b><ol class="p2fm">{_fm}</ol>',
    'BREAKS 101 · TEAM · PLAYER · RANDOM · POKÉMON · BREAKS 101 · TEAM · PLAYER · ',
    'assets/hits/card-wemby.jpg', 'assets/rips/wemby.mp4', 'WATCH THE RIP',
    note='MOCK 12/17 (?mock=on) · homepage Big Hits motion: the card grows in as you scroll, flips to the rip clip, ring words spin. Copy = the doc’s Breaks 101 + Break Formats (they move here; After the Hit stays below). Ring words repeat doc words. Card + clip = Wembanyama hit from the Big Hits set (also in the homepage pop-up).'))
_ins('community.html', r'<section[^>]*id="reserve"', pin2('pin-reserve',
    '<h2 class="d">Swish<br><span class="cy">Reserve.</span></h2><div class="tg">By invitation only.</div>',
    f'<p>{NEED("Copy needed")}</p><a class="hgo" href="#reserve"><span>Request an Introduction</span><i aria-hidden="true">↓</i></a>',
    'SWISH RESERVE · BY INVITATION ONLY · SWISH RESERVE · BY INVITATION ONLY · ',
    'assets/ff/ff-7183.jpg', pos='30% 45%',
    note='MOCK 12/17 (?mock=on) · homepage Big Hits motion for the Reserve intro: photo card grows in, ring spins. Heading, line and button label from the doc; body copy still “Need copy here”. The form follows below. Photo = Fanatics Fest slab display (not on the homepage).'))
_RTX = ('<div class="rtx"><h2 class="d">Swish<br><span class="cy">Reserve.</span></h2><div class="tg">By invitation only.</div>'
        f'<p>{NEED("Copy needed")}</p><a class="hgo" href="#reserve" aria-haspopup="dialog"><span>Request an Introduction</span><i aria-hidden="true">→</i></a></div>')
_ins('community.html', r'<section[^>]*id="reserve"',
    '<section class="rsvx mock-only" id="rsv-card" aria-label="Swish Reserve">'
    + tag('MOCK 12/17 · A (default): invitation card. Liz: the spinning ring is used a lot, try something else. Card unfolds in, foil lettering, tilts with the cursor. Card words = the doc’s “Swish Reserve” + “By invitation only”; no invented member number. ?rsv=glass = B spotlight, ?rsv=ring = ring.', 'left:var(--pad);top:30px')
    + '<div class="rcw"><div class="ics"><div class="icard" aria-hidden="true"><span class="sm">' + LOGO + '</span><span class="lg">' + LOGO + '</span>'
    '<span class="k"><small>Swish</small>Reserve</span><span class="b">By invitation only</span><i class="sheen"></i></div></div>'
    + _RTX + '</div></section>'
    + '<section class="rsvx mock-only" id="rsv-glass" aria-label="Swish Reserve"><div class="bg"></div><div class="sh"></div>'
    + tag('MOCK 12/17 · Spotlight (default, Liz picked it 12/17; ?rsv=card = invitation card, ?rsv=ring = ring). Photo blurred; a spotlight follows the cursor (drifts on its own when idle) and shows it sharp. Photo = Fanatics Fest slab display.', 'left:var(--pad);top:30px')
    + _RTX + '</section>')
_ins('watch.html', r'<div class="ctab-w">',
    '<section class="mock-only" id="cta-vid" aria-label="Breaks 101" data-still="assets/hits/card-brunson.jpg">'
    + tag('MOCK 12/17 · Liz: replace the ring here too. The Brunson rip clip plays inside the BREAKS 101 letters; letters settle in as you scroll. Same words + clip as before (doc bottom-of-page line + Breaks 101 button). ?cta101=ring = ring.', 'left:var(--pad);top:30px')
    + '<h2 class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Breaks 101</h2>'
    '<div class="kxc"><canvas aria-hidden="true"></canvas><video muted loop playsinline preload="none" data-src="assets/rips/brunson.mp4" aria-hidden="true"></video><video muted loop playsinline preload="none" data-src="assets/rips/wemby.mp4" aria-hidden="true"></video><video muted loop playsinline preload="none" data-src="assets/rips/clark.mp4" aria-hidden="true"></video><video muted loop playsinline preload="none" data-src="assets/rips/ae.mp4" aria-hidden="true"></video><video muted loop playsinline preload="none" data-src="assets/rips/steph.mp4" aria-hidden="true"></video><video muted loop playsinline preload="none" data-src="assets/rips/flagg.mp4" aria-hidden="true"></video></div>'
        '<div class="kxt"><div class="tg">What’s a break?</div><p>Learn how a break works before you jump in.</p><a class="hgo" href="learn.html#breaks-101"><span>Breaks 101</span><i aria-hidden="true">→</i></a></div></section>')
_ins('watch.html', r'<div class="ctab-w">', pin2('pin-cta',
    '<h2 class="d">Breaks<br><span class="cy">101</span></h2><div class="tg">What’s a break?</div>',
    '<p>Learn how a break works before you jump in.</p><a class="hgo" href="learn.html#breaks-101"><span>Breaks 101</span><i aria-hidden="true">→</i></a>',
    'BREAKS 101 · WHAT’S A BREAK? · BREAKS 101 · WHAT’S A BREAK? · ',
    'assets/hits/card-brunson.jpg', 'assets/rips/brunson.mp4', 'WATCH THE RIP',
    note='MOCK 12/17 (?mock=on) · homepage Big Hits motion replaces the closing CTA: the Brunson card (already in this CTA) grows in, flips to its rip clip, ring spins. Copy = doc’s bottom-of-page line + Breaks 101 button.'))

# 12/18 Liz "these need some love" (Learn: Break formats + After the Hit). Preview options, not default yet: ?b101=list | ?b101=cards. Copy is the doc's, word for word; card images are Swish hits already on the site, Pokémon uses the Swish Poke cover (no Pokémon card art supplied).
_B101IMG = ['assets/hits/card-brunson.jpg', 'assets/hits/card-wemby.jpg', 'assets/hits/card-flagg.jpg', 'assets/ch/cover/poke-wn.webp']
# 12/18 Liz "resolve any repeating photos": Brunson/Wemby/Flagg are on the homepage + Community wall, the Poke cover is on the homepage + Watch. Swapped for the Flawless cards in assets/cards (not shown anywhere else by default). No Pokémon card art supplied, so that slot is a NEED placeholder. ?rep=old = previous images
_B101OLD = list(_B101IMG)
_B101IMG = ['assets/cards/haliburton.jpg', 'assets/cards/curry.jpg', 'assets/cards/giannis.jpg', '']
_b1img = lambda i, cls='': (f'<img{cls} src="{_B101IMG[i]}" data-rep="{_B101OLD[i]}" alt="" loading="lazy">' if _B101IMG[i] else f'<span class="b1ph" data-rep="{_B101OLD[i]}">{NEED("Pokémon card image needed")}</span>')
_b_list = '<div class="b1list b101-list">' + ''.join(f'<div class="b1r" tabindex="0" style="--i:{i}"><span class="b1n">0{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p><span class="b1slot" aria-hidden="true">{_b1img(i, ' class="b1im"')}</span></div>' for i, (a, b) in enumerate(FMTS)) + '</div>'
_b_cards = '<div class="b1cards b101-cards">' + ''.join(f'<article class="b1c" style="--i:{i}"><div class="b1f">{_b1img(i)}<span class="b1n">0{i+1}</span><i class="b1sh"></i></div><h3>{e(a)}</h3><p>{e(b)}</p></article>' for i, (a, b) in enumerate(FMTS)) + '</div>'
_b_after = ('<div class="b1after b101-any"><div class="eye"><span class="b1arw" aria-hidden="true"><i class="v"></i><i class="h"></i><i class="ah"></i></span><b>AFTER THE HIT</b></div><ol class="b1steps">'
  '<li><span class="b1big">3–5</span><p>Your cards ship within <em class="b1d">3-5</em> business days.</p></li>'
  '<li><span class="b1ic" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 40s-14-8.4-14-19a8 8 0 0 1 14-5.3A8 8 0 0 1 38 21c0 10.6-14 19-14 19z"/></svg></span><p>When base cards don&#x27;t ship, we donate them.</p></li>'
  '<li><span class="b1ic" aria-hidden="true"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="24" cy="24" r="16"/><path d="M19 19.5a5 5 0 1 1 6.6 4.7c-1 .4-1.6 1.3-1.6 2.3V28"/><path d="M24 33.5h.01"/></svg></span><p>Questions about an order? Head to <a href="#" data-soon>Help</a>.</p></li>'
  '</ol></div>')
_ins('learn.html', r'<div class="after rv">', _b_list + _b_cards)
_ins('learn.html', r'(?s)<div class="after rv">.*?</p></div></div>', _b_after, before=False)
# 12/18 Liz: Community header = vertical event clips you swipe through (FlyFish folder footage). ?hero=old = the photo header
_ins('community.html', r'<div class="cnt">', '<div class="evr" role="region" aria-label="Event footage, swipe for more"><div class="evt" tabindex="0"><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1073.jpg" data-src="assets/evt/ff-1073.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1058.jpg" data-src="assets/evt/ff-1058.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1061.jpg" data-src="assets/evt/ff-1061.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1054.jpg" data-src="assets/evt/ff-1054.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1077.jpg" data-src="assets/evt/ff-1077.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1042.jpg" data-src="assets/evt/ff-1042.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1065.jpg" data-src="assets/evt/ff-1065.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1046.jpg" data-src="assets/evt/ff-1046.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1050.jpg" data-src="assets/evt/ff-1050.mp4"></video></figure><figure class="evk"><video muted loop playsinline preload="none" poster="assets/evt/ff-1039.jpg" data-src="assets/evt/ff-1039.mp4"></video></figure></div><div class="evc"><span class="need">Event names needed</span><span class="evn" aria-hidden="true"><b>01</b> / 10</span><button type="button" class="evb evp" aria-label="Previous clip"><i aria-hidden="true">←</i></button><button type="button" class="evb evx" aria-label="Next clip"><i aria-hidden="true">→</i></button></div></div>')
# 12/18 Liz whiteboard sketch: Our Story as cards on an orbit you click through; photos pop up around the open card. ?st2=d
def _orb():
    import re as _re
    a = PAGES['about.html']
    s = a[a.index('<section class="sec st2" id="story2"'):]
    lis = _re.findall(r'<li class="rv">(.*?)</li>', s[:s.index('</ol>')], _re.S)
    q = _re.search(r'<figure class="pq rv">(.*?)</figure>', s, _re.S).group(1)
    def tx(li): return _re.search(r'<div class="tx">(.*)</div>\s*$', li, _re.S).group(1)
    def need(t): return f'<figure class="oph ophn"><span class="need">{t}</span></figure>'
    def ph(k): return f'<figure class="oph"><img src="assets/story/st-{k}.jpg" alt="" loading="lazy"></figure>'
    cards = [
        ('2006', f'<div class="olb">2006</div>{tx(lis[0])}', [need('2006 photo needed')] * 3),
        ('2020', f'<div class="olb">2020</div>{tx(lis[1])}', [need('2020 photo needed')] * 3),
        ('A place for every collector', tx(lis[2]).replace('<h3 class="tgh">', '<h3 class="tgh olb">'), [ph(k) for k in ('1071', '1058', '1061', '1050')]),
        ('See you on stream', q.replace('<blockquote class="d">', '<blockquote class="d oq">'), [ph(k) for k in ('1073', '1065', '1054', '1039')]),
    ]
    out = '<div class="orb" aria-roledescription="carousel" aria-label="Our story"><svg class="orl" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="orbg" x1="0" x2="1"><stop stop-color="#0182FD"/><stop offset=".5" stop-color="#02F0F8"/><stop offset="1" stop-color="#0182FD"/></linearGradient></defs><ellipse class="ob" cx="500" cy="150" rx="496" ry="146"/><ellipse class="ln" cx="500" cy="150" rx="496" ry="146" pathLength="1"/><ellipse class="run" cx="500" cy="150" rx="496" ry="146" pathLength="1"/><ellipse class="run r2" cx="500" cy="150" rx="496" ry="146" pathLength="1"/></svg><div class="ost">'
    for i, (lab, body, phs) in enumerate(cards):
        out += f'<article class="oc" data-i="{i}" aria-label="{lab}, {i+1} of {len(cards)}"><div class="ocb">{body}</div><div class="ophs" aria-hidden="true">{"".join(phs)}</div></article>'
    out += f'</div><div class="ocn"><button type="button" class="evb orp" aria-label="Previous chapter"><i aria-hidden="true">←</i></button><span class="evn" aria-live="polite"><b>01</b> / {len(cards):02d}</span><button type="button" class="evb orx" aria-label="Next chapter"><i aria-hidden="true">→</i></button></div></div>'
    return out
_ins('about.html', r'<figure class="pq rv">', _orb())
_ins('about.html', r'<section class="sec tm2" id="team2"[^>]*>', '<div class="tmband mock-only" aria-hidden="true"></div>', before=False)
PAGES.update(PAGES_EXTRA)

# ---- 12/18 Page Copy doc update: new Community + Learn sections, copy word for word from the doc ----
def _q(q, a): return f'<details class="fq"><summary><span>{q}</span><i aria-hidden="true"></i></summary><div class="fqa">{a}</div></details>'
FAQ = [
 ('Break Questions', [
  ('How do breaks work? What did I purchase?', '<p>You buy a spot in the break, like a team, player or character, depending on the break format. Every card pulled for your spot during the break is yours! A card might not be pulled for every spot, but everyone will get something.</p><p>If you’re confused about the break format during the stream, the streamers are happy to answer any questions.</p>'),
  ('What happens if I don’t win anything for my spot? Will you refund my shipping?', '<p>If nothing is hit for your spot, we will still send you assorted base cards. Everyone wins something!</p>'),
  ('Can I rewatch your streams anywhere? I missed the stream, what did I get?', '<p>If you purchased on Whatnot or TikTok: You can rewatch the streams from your video receipt on your order page.</p><p>If you purchased on Fanatics: Recordings of all of our full shows are available on our page under “past shows”.</p>')]),
 ('Pre-Shipping Questions', [
  ('When will my order ship?', '<p>We ship orders out within 1-2 business days! Sometimes the tracking number doesn’t update for an additional day after being received by USPS. If your order hasn’t shipped within this timeframe, please send us a message on the platform you purchased on and we’ll let you know the status!</p>'),
  ('Can you expedite my card, require signature for delivery, or insure the package?', '<p>Absolutely! Send us a DM on the platform you purchased on and we’ll get you the price. For our biggest hits, we automatically upgrade to overnight shipping at no extra cost to ensure they get to you as quickly and safely as possible! If you’re unsure whether your card qualifies, shoot us a message.</p>'),
  ('I have another shipping request: can you change my address, hold my order until x date, combine my orders, etc?', '<p>Send us a message through the platform you purchased on and we will do our best to accommodate your request! The sooner you do this after placing your order the better.</p>')]),
 ('Delivery Questions', [
  ('My order is delayed in transit, can you help?', '<p>We’re sorry to hear that! Unfortunately once USPS is in possession of the package we aren’t able to expedite the shipping timeline. If your order is severely delayed or the tracking information is not updating, please reach out to platform support (if on Whatnot or Fanatics) or file a claim with USPS (if you purchased on TikTok). Feel free to send us a message if you need help with this process!</p>'),
  ('My package says it was delivered but I never received it.', '<p>If your package was marked as delivered but you didn’t receive it at all, please reach out to platform support (if on Whatnot or Fanatics) or file a claim with USPS (if you purchased on TikTok). Feel free to send us a message if you need help with this process!</p>'),
  ('My package wasn’t able to be delivered and is getting sent back to you, will you send it back out to me when you get it?', '<p>Yes! Send us a message and let us know if there is a new address that you want your order shipped to, and we’ll get the package sent back out as soon as we receive it.</p>')]),
 ('Received Order Issues', [
  ('I think I received the wrong order, or there’s something missing from my order.', '<p>Please send us a direct message through the platform that you purchased on and we will get it sorted out for you ASAP.</p>'),
  ('My order arrived and it was damaged in transit.', '<p>If you purchased on Whatnot or Fanatics, you can reach out to platform support and they will take care of this for you!</p><p>If you purchased on TikTok, you can file a USPS claim. Please feel free to send us a direct message if you need help with any of these steps!</p>')]),
 ('Swish Grails Questions', [
  ('I think my card is under the floor / how are card values calculated?', '<p>We base card values on the most recent comps at the time of the stream.</p><p>If you think your card is under the floor, send a direct message on the platform you purchased on and we will get back to you ASAP. While card values can fluctuate, if there is any issue with the value of your card we will always honor the floor value for you.</p>'),
  ('Do you buy back cards?', '<p>While we don’t offer one-off buybacks on cards, we do have a buyback program for some of our consistent buyers. The criteria and availability for the program change regularly; send us a DM if you’re interested and we’ll let you know if your cards qualify!</p>')]),
 ('Giveaways', [
  ('What pack or box will I receive for my giveaway?', '<p>The majority of our giveaways are blaster boxes or packs, unless the title of the giveaway specifies something else. The exact type of blaster box or pack that you receive will depend on what we have in stock at the time.</p>'),
  ('Do you need anything from me to send my giveaway out?', '<p>Nope! Your giveaway will be sent to the address on file on your account.</p>')]),
 ('Other Questions', [
  ('Can I cancel my order or get a refund?', f'<p>Due to the nature of auction orders, we are not able to issue a refund after the spot has sold. If there was an issue with your payment or you weren’t assigned a spot in the break, please send us a DM and we will look at it right away!</p><p>If you purchased something in the marketplace and it hasn’t shipped yet, we can {NEED("Copy needed")}</p>'),
  ('I have another question, how do I contact you?', '<p>The easiest way to get in contact with us is to send a direct message on the platform that you purchased on! We will get back to you within one business day.</p>')]),
]
_faq = ('<section class="sec fqs" id="faq">'
  + tag('12/18 FAQ from the Page Copy doc, word for word. Doc notes, not shown: Giveaways may go (Nick: eGift card giveaways only going forward); contact template / help@ email not set up yet (Steve). Marketplace refund sentence unfinished in the doc. 12/18 Liz picked the simple one-column list (faq-mocks D), then asked for each topic to open and close; all start closed (Liz: keep accordions collapsed). Two columns, 4 + 3 topics, doc order down then across (?faqcol=1 = one column). “N questions” count is ours. ?faqgrp=open = every topic open. ?faq=split = the earlier tabbed split. 12/18 Liz: two-column FAQ cards are now the default (her reference layout, our take; topic labels on cards are ours; the box at the end is the doc’s own contact Q&amp;A). The list above is ?faq=list.', 'right:var(--pad);top:30px')
  + '<div class="fqlist"><div class="fqlh"><h2 class="d rv">Have questions?<br><span class="cy">We’ve Got You.</span></h2><div class="tg rv d1">Everything you need to know about breaks, shipping and your order.</div></div>'
  + '<div class="fqlc">' + ''.join('<div class="fqlcol">' + ''.join(f'<details class="fqlg rv"><summary class="fqlt"><span>{e(g)}</span><small>{len(L)} questions</small><i aria-hidden="true"></i></summary><div class="fqlb">' + ''.join(_q(q, a) for q, a in L) + '</div></details>' for i, (g, L) in C) + '</div>' for C in (list(enumerate(FAQ))[:4], list(enumerate(FAQ))[4:])) + '</div></div>'
  + '<div class="fqw"><div class="fqh"><h2 class="d rv">Have questions?<br><span class="cy">We’ve Got You.</span></h2><div class="tg rv d1">Everything you need to know about breaks, shipping and your order.</div>'
  + '<div class="fqt rv" role="tablist" aria-label="FAQ topics">' + ''.join(f'<button class="tab" type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-f="{i}">{e(g)}</button>' for i, (g, L) in enumerate(FAQ)) + '</div></div>'
  + '<div class="fql">' + ''.join(f'<div class="fqg" data-f="{i}"{"" if i == 0 else " hidden"}>' + ''.join(_q(q, a) for q, a in L) + '</div>' for i, (g, L) in enumerate(FAQ)) + '</div></div></section>')
_sms = ('<section class="sec cnx" id="text-swish">'
  + tag('12/18 Text Swish + Stay Connected from the Page Copy doc. Doc note “Text us with (need to work on onboarding flow)” shown as a NEED. Instagram + TikTok handles blank in the doc. “Sign me up” button label is ours (same as the footer). Heading: the doc’s “Text Swish - (917) 909-2245” set on two lines, the line break replaces the dash. Form sends nothing.', 'right:var(--pad);top:30px')
  + '<div class="cnw"><div class="cnl rv"><h2 class="d">Text Swish<br><a class="cy" href="sms:+19179092245">(917) 909-2245</a></h2>'
  + f'<p>Know the second your favorite breaker goes live, when the newest releases hit the table and when something special is about to drop. No spam, just the stuff you’d want to know.</p><div class="row">{NEED("Text onboarding flow needed")}</div>'
  + '<form class="rform smsf" onsubmit="event.preventDefault()"><label>Phone number<input name="phone" type="tel" autocomplete="tel" required></label><label>First name<input name="fname" autocomplete="given-name" required></label><label class="w">What you collect (optional)<input name="collect"></label><div class="go"><button class="btn blue" type="submit">Sign me up</button></div></form></div>'
  + '<div class="cnr rv d1"><h2 class="d">Stay<br><span class="cy">Connected.</span></h2><p>Catch us live, follow along between streams and never miss a big night.</p><div class="scl">'
  + f'<a href="#" data-soon><b>Instagram</b><span>@ {NEED("Handle needed")}</span><i aria-hidden="true">→</i></a><a href="#" data-soon><b>TikTok</b><span>@ {NEED("Handle needed")}</span><i aria-hidden="true">→</i></a><a href="watch.html"><b>Whatnot</b><i aria-hidden="true">→</i></a><a href="watch.html"><b>Fanatics Live</b><i aria-hidden="true">→</i></a>'
  + '</div></div></div></section>')
_ins('community.html', r'<section class="sec" id="wall">', _sms)
_smsb = ('<section class="smsb" id="text-swish-band">'
  + tag('12/18 Liz: two-panel Text Swish + Stay Connected “very claude design”; two mocks rejected. ?sms=band mock = slim strip. Copy from the Page Copy doc; the line break in the heading replaces the doc’s dash. Field placeholders + “Sign me up” are ours. Stay Connected block dropped: the footer Follow column already has the platform links.', 'right:var(--pad);top:10px')
  + '<div class="smsbw"><div class="smsbl"><h2><span>Text Swish</span> <a class="cy" href="sms:+19179092245">(917) 909-2245</a></h2>'
  + '<p>Know the second your favorite breaker goes live, when the newest releases hit the table and when something special is about to drop. No spam, just the stuff you’d want to know.</p></div>'
  + f'<div class="smsbr"><form class="smsbp" onsubmit="event.preventDefault()"><input type="tel" name="phone" placeholder="Phone number" aria-label="Phone number" autocomplete="tel" required><span aria-hidden="true"></span><input name="fname" placeholder="First name" aria-label="First name" autocomplete="given-name"><button class="btn blue" type="submit">Sign me up</button></form>{NEED("Text onboarding flow needed")}</div></div></section>')
_ins('community.html', r'<section class="sec" id="wall">', _smsb)
# 12/18 Liz: "can we put this in a phone" / "like a text". Number not repeated in the phone header (Andrew: no repeating text). 12/18 Liz: no “Swish” name under the logo; bigger logo, horizontal wordmark (client file Logo/Main/wordmark — white.svg). Text Swish as a text conversation on a phone: the doc's line arrives as texts from the Swish number, the reply bar is the sign-up. Generic phone (no device brand). Contact name "Swish", the split into two bubbles, "Text Message · Now" and the placeholders are ours; words are the doc's. ?smsv=mini = the slim strip
_LOGOS = re.sub(r'class="logo-svg"', 'class="sphav"', re.sub(r'id="nav-logo-grad"', 'id="sph-grad"', LOGO.replace('url(#nav-logo-grad)', 'url(#sph-grad)')), count=1)
_sph = ('<div class="smsph"><div class="sphl rv"><h2 class="d">Text<br><span class="cy">Swish.</span></h2>'
  + '<a class="sphnum" href="sms:+19179092245">(917) 909-2245<i aria-hidden="true">→</i></a>'
  + NEED("Text onboarding flow needed") + '</div>'
  + '<div class="sphd rv d1" role="group" aria-label="Text Swish sign up"><div class="sphs">'
  + '<div class="spht"><img class="sphwm" src="assets/swish-wordmark-white.svg" alt="Swish" width="350" height="160"></div>'
  + '<div class="sphm"><small class="sphts">Text Message · Now</small>'
  + '<div class="sphty" aria-hidden="true"><i></i><i></i><i></i></div>'
  + '<p class="sphb b1">Know the second your favorite breaker goes live, when the newest releases hit the table and when something special is about to drop.</p>'
  + '<p class="sphb b2">No spam, just the stuff you’d want to know.</p></div>'
  + '<form class="sphf" onsubmit="event.preventDefault()"><input type="tel" name="phone" placeholder="Your phone number" aria-label="Phone number" autocomplete="tel" required><button type="submit">Sign me up</button></form>'
  + '</div></div></div>')
_ins('community.html', r'</section>\s*<section class="sec" id="wall">', _sph)
_ins('community.html', r'<section class="sec" id="conduct">', _faq)
# 12/18 Liz picked the bento Code of Conduct + FAQ card grid (bento-mocks.html, neutral pass) after sending two layout references. Copy word for word from the doc.
# Defaults now. ?coc=rows = open/close rows, ?coc=cards = B cards. ?faq=list = two-column topic list, ?faq=split = tabbed split.
_CI = re.search(r"for i,\(t,L\) in enumerate\((\[.*?'\]\)\])\)\)\}", s_bp := open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pages.py")).read(), re.S)
_RULES = eval(_CI.group(1))
_cci = re.search(r'<p class="cci">(.*?)</p>', s_bp).group(1)
_see = re.search(r'<div class="cbs"><b>See Something\?</b><p>(.*?)</p>', s_bp).group(1)
_cb = ('<div class="cbento">' + tag('12/18 Liz picked the bento layout (from her reference), neutral colors. Copy word for word from the doc. ?coc=rows = open/close rows, ?coc=cards = cards.', 'right:var(--pad);top:30px')
  + f'<div class="cbx0 rv"><h2 class="d">Streamer Code<br><span class="cy">of Conduct.</span></h2><div class="tg">Every Swish stream should be the best seat in the hobby.</div><p class="cci">{_cci}</p>'
  + f'<div class="cbsee"><b>See Something?</b><p>{_see}</p><a class="cbbtn" href="mailto:info@swishbreaks.com"><span>Email info@swishbreaks.com</span><i aria-hidden="true">→</i></a></div></div>'
  + ''.join(f'<div class="cbk r{k+1} rv d{k}"><svg class="no" viewBox="0 0 136 80" aria-hidden="true" focusable="false"><text x="3" y="76">0{k+1}</text></svg><div class="tb"><h3><span class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Rule 0{k+1}: </span>{t}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in L) + '</ul></div></div>' for k, (t, L) in enumerate(_RULES))
  + '</div>')
_ins('community.html', r'<section class="sec" id="conduct">', _cb, before=False)
_FQ = [(g, q, a) for g, L in FAQ for q, a in L]
_FC = [x for x in _FQ if x[1].startswith('I have another question')]
assert len(_FC) == 1
_FQ = [x for x in _FQ if x is not _FC[0]]
# 12/18 Liz: weird spacing (cards in a row had different heights), then asked for 3 columns. Three stacked columns (6/5/5), even 12px gaps, doc order down then across. ?faqcol=2 = two columns (cl.js regroups)
_fqc = ('<div class="fqc"><div class="fqch"><h2 class="d rv">Have questions?<br><span class="cy">We’ve Got You.</span></h2><div class="tg rv d1">Everything you need to know about breaks, shipping and your order.</div></div>'
  + '<div class="fqcg">' + ''.join('<div class="fqccol">' + ''.join(f'<div class="fqcq rv"><button type="button" aria-expanded="false"><span><small>{e(g)}</small>{q}</span><i aria-hidden="true"></i></button><div class="fqca"><div>{a}</div></div></div>' for g, q, a in half) + '</div>' for half in (_FQ[0:6], _FQ[6:11], _FQ[11:])) + '</div>'
  + f'<div class="fqcx rv"><b>{_FC[0][1]}</b>{_FC[0][2]}</div></div>')
_ins('community.html', r'<div class="fqlist">', _fqc)
GLOSS = [('Break', 'When a breaker opens a sealed product live, and every card goes to whoever owns the matching spot.'), ('Breaker', 'The host who runs the break and opens the product on stream.'), ('Spot', 'What you buy into a break: a team, player, character or slot.'), ('Rip', 'To open a pack or box.'), ('Base card', 'The standard version of a card in a set, with no special finish or numbering.'), ('Rookie card (RC)', 'A player’s first official card in a licensed set, usually marked with the RC logo.'), ('Parallel', 'A version of a base card with a different color or finish, often numbered.'), ('1-of-1', 'Only one copy exists. The rarest card in any product.'), ('Auto', 'A card signed by the player, either directly on the card or on a sticker.'), ('Patch / Relic', 'A card with a piece of game-worn or event-used material in it.'), ('RPA', 'Rookie Patch Auto. A rookie card with both a patch and an autograph.'), ('Short print (SP / SSP)', 'A card printed in smaller numbers than the rest of the set. SSP means super short print.'), ('Insert', 'A card from a special subset that’s separate from the base set.'), ('Checklist', 'The full list of every card in a product.'), ('Retail / Blaster', 'Boxes sold at big-box stores. A blaster is the most common retail box.'), ('Case', 'A sealed package holding several boxes of the same product.'), ('Raw', 'A card that hasn’t been graded.'), ('Graded / Slab', 'A card authenticated and graded by a company like PSA, BGS or SGC, then sealed in a hard plastic case called a slab.'), ('Comps', 'Recent sale prices of the same card, used to figure out what it’s worth.'), ('Floor', 'The minimum value a spot or card is guaranteed, in breaks that have one.'), ('PC', 'Personal collection. The cards you’re keeping.'), ('Grail', 'The card at the very top of your want list.')]
_gl = ('<section class="sec gls" id="glossary">'
  + tag('12/18 Hobby Glossary from the Page Copy doc, word for word (22 terms, doc order). 12/18 Liz picked mock A (index + definition, glossary-mocks.html); ?gl=grid = the card grid with search. Ours: “Term 01 / 22” counter, arrows; grid version: search box, “Search terms”, “No matching terms.”, phone-only “Show all 22 terms”. Team Sheets is no longer in the doc: hidden, ?ts=on brings it back.', 'right:var(--pad);top:30px')
  + '<div class="glh"><div><div class="eye rv"><b>HOBBY GLOSSARY</b></div><h2 class="d rv">Speak<br><span class="cy">the Hobby.</span></h2></div><label class="gsr rv d1"><span class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Search terms</span><input type="search" placeholder="Search terms" autocomplete="off"></label></div>'
  + '<dl class="gll">' + ''.join(f'<div class="gi rv" style="--i:{i}"><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for i, (t, d) in enumerate(GLOSS)) + '</dl><p class="gne" hidden>No matching terms.</p><button class="btn gmore" type="button">Show all 22 terms</button>'
  + '<div class="gla"><div class="glx" role="group" aria-label="Glossary terms">' + ''.join(f'<button type="button" class="glt" data-i="{i}" aria-pressed="{"true" if i == 0 else "false"}">{e(t)}</button>' for i, (t, d) in enumerate(GLOSS)) + '</div>'
  + f'<div class="gld rv d1" aria-live="polite"><small>Term <b>01</b> / 22</small><div class="gldb"><h3>{e(GLOSS[0][0])}</h3><p>{e(GLOSS[0][1])}</p></div><div class="glnav"><button type="button" class="glp" aria-label="Previous term">←</button><button type="button" class="gln" aria-label="Next term">→</button></div></div></div>'
  + '<script type="application/json" id="gldata">' + json.dumps(GLOSS, ensure_ascii=False).replace('</', '<\\/') + '</script></section>')
_ins('learn.html', r'<section class="pband" id="team-sheets">', _gl)

# 12/18 Liz "can we resolve any repeating photos": subpage photos that repeat the homepage or another subpage are swapped for Fanatics Fest NYC shots not shown elsewhere by default.
# Join pages: each platform page gets its own hero, tile and band photo (tile was the channel cover, also on the homepage + Watch). Learn hero was the Community Reserve photo.
# ?rep=old = previous photos. Watch channel clips/covers, About "Swish IRL" event photos and the homepage itself are not changed (see notes).
REP = {
 'learn.html': [('<div class="ph" style="background-image:url(assets/ff/ff-7183.jpg)', 'assets/ff/ff-7183.jpg', 'assets/ff/ff-5786.jpg')],
 'join-whatnot.html': [('<div class="im"><img src="assets/ch/cover/breaks-wn.webp"', 'assets/ch/cover/breaks-wn.webp', 'assets/ff/ff-8167.jpg')],
 'join-tiktok.html': [('<div class="ph" style="background-image:url(assets/ff/ff-6062.jpg)', 'assets/ff/ff-6062.jpg', 'assets/ff/ff-6139.jpg'),
                      ('<div class="im"><img src="assets/ch/cover/breaks-tt.webp"', 'assets/ch/cover/breaks-tt.webp', 'assets/ff/ff-6102.jpg'),
                      ('<div class="band" style="background-image:url(assets/ff/ff-6789.jpg)', 'assets/ff/ff-6789.jpg', 'assets/ff/ff-7686.jpg')],
 'join-fanatics.html': [('<div class="ph" style="background-image:url(assets/ff/ff-6062.jpg)', 'assets/ff/ff-6062.jpg', 'assets/ff/ff-6217.jpg'),
                        ('<div class="im"><img src="assets/ch/cover/bats-fl.webp"', 'assets/ch/cover/bats-fl.webp', 'assets/ff/ff-5874.jpg'),
                        ('<div class="band" style="background-image:url(assets/ff/ff-6789.jpg)', 'assets/ff/ff-6789.jpg', 'assets/ff/ff-7183.jpg')],
}
for f, L in REP.items():
    for ctx, o, n in L:
        assert PAGES[f].count(ctx) == 1, (f, ctx)
        k = ctx.index(o)
        PAGES[f] = PAGES[f].replace(ctx, ctx[:k].replace('<div class=', '<div data-rep="' + o + '" class=').replace('<img src=', '<img data-rep="' + o + '" src=') + n + ctx[k + len(o):])
REPJS = '<script>/* 12/18 ?rep=old = photos before the no-repeat pass */if(/[?&]rep=old/.test(location.search))addEventListener("DOMContentLoaded",()=>document.querySelectorAll("[data-rep]").forEach(el=>{const o=el.dataset.rep;if(el.tagName==="IMG")el.src=o;else if(el.classList.contains("b1ph")){const i=document.createElement("img");i.src=o;i.alt="";if(el.parentNode.classList.contains("b1slot"))i.className="b1im";el.replaceWith(i)}else el.style.backgroundImage="url("+o+")"}))</script>'
for f in list(PAGES):
    if 'data-rep=' in PAGES[f]:
        PAGES[f] = PAGES[f].replace('</body>', REPJS + '</body>', 1)
# 12/18 cleanup: let "Player/Character" break after the slash on phones (text unchanged)
PAGES['learn.html'] = PAGES['learn.html'].replace('<h3>Player/Character breaks</h3>', '<h3>Player/<wbr>Character breaks</h3>')
for f, h in PAGES.items():
    open(f, 'w').write(h)
print('pages:', ', '.join(PAGES))

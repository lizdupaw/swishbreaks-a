// Swish Breaks Visual System Kit: the moves from swishbreaks.com.
// Things arrive once, then hold still. With "reduce motion" on, none of this runs and every page is simply there.
if (document.documentElement.classList.contains('mo')) {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), smooth = t => t * t * (3 - 2 * t);
const bar = () => $('.top').offsetHeight;
let view = null, ready = false;

// ---- arriving: headlines rise line by line, cards are dealt, colors sweep in, stats count up
const parts = [];
const add = (kind, sel) => $$(sel).forEach(e => {
  if (e.closest('.plate,.cp,.stage') && kind !== 'rise') return;
  if (parts.some(p => p.e === e || (p.kind !== 'rise' && p.e.contains(e)))) return;
  parts.push({ e, kind });
});
add('rise', 'main .h,.shout,.cover h1');
add('deal', '.rules li,.logos figure,.chans li,.els figure,.shp figure,.smalls figure,.wall>*,.kinds figure,.cards figure,.demos li,.eggs figure,.use figure');
add('sweep', '.bars li');
add('up', '.lead,.eye,.who dl>div,.says h3,.says th,.lines li,.says td,.cap,.lab,.faces li,.seg,.sizes tr,.chips li,.after,.lay .b,.steps,.facts li,.pho dl>div,.pairs>*,.kit>div,.stage,.seq,.see,.check,.end p,.end .mark');
const nums = $$('.who dt,.stat b').map(e => { const [, n, end] = e.textContent.match(/^([\d.]+)(.*)$/); return { e, to: +n, dec: (n.split('.')[1] || '').length, end, run: 0 }; });
const show = (n, v) => { n.e.textContent = v.toFixed(n.dec) + n.end; };
function count(n, wait = 250) {
  const me = ++n.run, t0 = performance.now() + wait;
  requestAnimationFrame(function step(t) { if (me !== n.run) return; const k = clamp((t - t0) / 1800); show(n, n.to * (1 - (1 - k) ** 3)); if (k < 1) requestAnimationFrame(step); });
}

let first = 0;
const seen = new IntersectionObserver(list => {
  let i = 0;
  list.filter(x => x.isIntersecting).sort((a, b) => a.target.compareDocumentPosition(b.target) & 4 ? -1 : 1).forEach(({ target: e }) => {
    seen.unobserve(e); e.style.setProperty('--d', first + Math.min(i++, 9) * .08 + 's'); e.classList.add('came');
    nums.forEach(n => { if (e.contains(n.e)) count(n); });
    if (e.matches('.end .mark')) e.classList.add('play');
    clearTimeout(e.done); e.done = setTimeout(() => { e.classList.remove('came', 'rv', 'rise', 'deal', 'sweep', 'up'); e.style.removeProperty('--d'); }, 3600);
  });
  first = 0;
}, { rootMargin: '0px 0px -8% 0px' });
const near = new IntersectionObserver(l => { if (l.some(x => x.isIntersecting)) { near.disconnect(); spin(); } }, { threshold: .4 });
function set(v) {
  nums.forEach(n => { n.run++; show(n, n.to); if (v.contains(n.e)) { n.e.style.minWidth = ''; n.e.style.minWidth = Math.ceil(n.e.offsetWidth) + 'px'; show(n, 0); } });
  parts.forEach(({ e, kind }) => {
    seen.unobserve(e); if (!v.contains(e)) return;
    clearTimeout(e.done); e.classList.remove('came', 'play'); e.classList.add('rv', kind);
  });
}
function arrive() { if (!view || !ready) return; parts.forEach(({ e }) => { if (view.contains(e)) seen.observe(e); }); near.disconnect(); if (view.contains(globe)) near.observe(globe); }

// ---- scenes that follow the scroll
const mark = $('#mark'), photo = $('.who .bg');
const side = $('#kinds-of-photo'), win = $('.win', side), row = $('.kinds', side), line = $('.run b', side), roomy = matchMedia('(min-width:1101px) and (min-height:600px)');
const fan = $('#big-hits'), pane = $('.pane', fan), deck = $$('.deck img', fan), ring = $('.ring', fan), title = $('.h', fan), copy = $$('.cp', fan).map(c => $$('.drop', c)), tall = matchMedia('(min-height:560px)');
let dist = 0;
const titleEnd = () => { const g = document.createRange(), w = document.createTreeWalker(title, 4); let x = 0; while (w.nextNode()) { g.selectNodeContents(w.currentNode); x = Math.max(x, g.getBoundingClientRect().right); } return x; };
function size() {
  side.classList.toggle('on', roomy.matches); fan.classList.toggle('on', tall.matches);
  side.style.height = row.style.transform = '';
  if (roomy.matches && view && view.contains(side)) { dist = Math.max(0, row.offsetWidth - win.clientWidth); side.style.height = innerHeight - bar() + dist + innerHeight * .3 + 'px'; }
  if (!tall.matches) { [...deck, ...copy.flat(), ring].forEach(e => e.removeAttribute('style')); }
  scene();
}
const along = (sec, h) => clamp((bar() - sec.getBoundingClientRect().top) / Math.max(1, sec.offsetHeight - h));
function scene() {
  if (!view) return; const vh = innerHeight, vw = innerWidth;
  if (view.contains(mark)) {
    mark.style.setProperty('--o', smooth(clamp(scrollY / vh)));
    const r = photo.parentNode.getBoundingClientRect(), k = clamp((vh - r.top) / (vh + r.height)); photo.style.transform = `translate3d(0,${((k - .5) * 9).toFixed(2)}%,0) scale(${(1.1 + k * .05).toFixed(3)})`;
  }
  if (view.contains(side) && roomy.matches) { const k = along(side, vh - bar()); row.style.transform = `translate3d(${(-k * dist).toFixed(1)}px,0,0)`; win.style.setProperty('--m', Math.min(k * dist, 72).toFixed(0) + 'px'); line.style.transform = `scaleX(${Math.max(.04, k)})`; }
  if (view.contains(fan) && tall.matches) {
    const p = along(fan, pane.offsetHeight), open = smooth(clamp(p / .36)), go = clamp((p - .46) / .36), w = deck[0].offsetWidth, h = deck[0].offsetHeight, half = vw > 760 ? vw / 2 - titleEnd() - 56 : vw / 2 - 12, wide = clamp((half / w - .757) / 1.08, .3, 1);
    deck.forEach(c => {
      const s = +c.dataset.s, a = Math.abs(s), sg = Math.sign(s);
      if (!s) { c.style.transform = `translateY(${(-14 * open * (1 - go)).toFixed(1)}px) scale(${(1 - .06 * smooth(go)).toFixed(3)})`; return; }
      c.style.transform = `translate(${(sg * w * (a > 1 ? 1.08 : .58) * open * wide + sg * vw * (a > 1 ? .1 : .06) * go).toFixed(1)}px,${(h * (a > 1 ? .09 : .015) * open + vh * .95 * go * (.5 + .5 * go)).toFixed(1)}px) rotate(${(sg * (a > 1 ? 26 : 13) * open * Math.max(.6, wide) + sg * 35 * go).toFixed(1)}deg)`;
      c.style.opacity = go < 1 ? 1 : 0; c.style.setProperty('--sh', open.toFixed(2));
    });
    const land = clamp((go - .6) / .4); ring.style.opacity = land; ring.style.scale = .8 + .2 * smooth(land);
    copy.forEach(els => els.forEach((e, i) => { const t = clamp(clamp((go - .55) / .4) * 1.3 - i * .2); e.style.opacity = t.toFixed(2); e.style.transform = `translateY(${(48 * (1 - smooth(t))).toFixed(1)}px)`; }));
  }
}
let due = false; const soon = () => { if (!due) { due = true; requestAnimationFrame(() => { due = false; scene(); }); } };
addEventListener('scroll', soon, { passive: true }); addEventListener('resize', size); addEventListener('load', size);

// ---- the globe: turns to New York while cities light up. Same drawing as the site; the cities are examples.
const globe = $('#globe'), cv = document.createElement('canvas'), cx = cv.getContext('2d'), D = Math.PI / 180, NYC = [40.71, -74.01];
const LINKS = [[34.05, -118.24], [47.61, -122.33], [32.78, -96.8], [41.88, -87.63], [43.65, -79.38], [25.76, -80.19], [19.43, -99.13], [4.71, -74.07], [-23.55, -46.63], [51.51, -.13], [40.42, -3.7]];
const LIVE = [[32.78, -96.8, -.2, -1.2], [43.65, -79.38, .9, -1.5], [34.05, -118.24, -1.1, -1.1], [25.76, -80.19, -1.3, .3], [41.88, -87.63, -.5, -2.45], [-23.55, -46.63, 1.6, .4], [47.61, -122.33, -.3, -1.6], [19.43, -99.13, -1.1, -.3], [51.51, -.13, -.4, -1.3], [40.42, -3.7, .6, -1]];
const MORE = '33.75,-84.39 42.36,-71.06 39.74,-104.99 45.5,-73.57 39.95,-75.17 49.28,-123.12 -12.05,-77.04 -34.6,-58.38 36.17,-115.14 10.48,-66.9 -33.45,-70.67 53.35,-6.26 38.72,-9.14 47.6,-117.4 45.5,-122.7 37.8,-122.4 32.7,-117.2 33.4,-111.9 35.1,-106.6 39.1,-94.6 41.3,-96 44.9,-93.2 42.3,-83 39.8,-86.2 38.3,-85.8 35.1,-90 29.9,-90.1 29.4,-98.5 35.5,-97.5 33.5,-86.8 30.3,-81.7 27.9,-82.5 35.8,-78.6 38.9,-77 40.4,-80 43,-78.9 44,-79.5 45.4,-75.7 46.8,-71.2 53.5,-113.5 49.9,-97.1 44.6,-63.6 25.7,-100.3 21.15,-86.87 9,-79.5 18,-76.8 18.5,-69.9 6.2,-75.6 -.2,-78.5 -16.5,-68.1 -22.9,-43.2 -15.8,-47.9 -30,-51.2 -8.1,-34.9 52.5,-1.9 55.9,-3.2 50.8,4.4 43.3,-2.9 37.4,-6 44.84,-.58 64.1,-21.9 6.5,3.4 5.6,-.2'.split(' ').map(p => p.split(',').map(Number));
const tiles = LIVE.map((c, i) => { const t = document.createElement('i'); t.className = 'gt'; t.style.backgroundPosition = i / 9 * 100 + '% 0'; return t; });
const here = document.createElement('i'), box = document.createElement('div'); here.className = 'gn'; box.className = 'gb'; box.innerHTML = '<b>New York City</b><span>Swish HQ</span>';
globe.append(cv, ...tiles, here, box); globe.classList.add('on');
let turn = 0, spinning = 0;
const at = (la, lo, l0) => { const l = la * D, g = (lo - l0) * D, p = 24 * D; return [Math.cos(l) * Math.sin(g), -(Math.cos(p) * Math.sin(l) - Math.sin(p) * Math.cos(l) * Math.cos(g)), Math.sin(p) * Math.sin(l) + Math.cos(p) * Math.cos(l) * Math.cos(g)]; };
const vec = (la, lo) => [Math.cos(la * D) * Math.cos(lo * D), Math.cos(la * D) * Math.sin(lo * D), Math.sin(la * D)];
function draw(p) {
  const W = globe.clientWidth, H = globe.clientHeight; if (!W) return;
  const px = Math.min(2, devicePixelRatio || 1), R = Math.min(W, H) * .37, X = W * .5, Y = H * .55, l0 = -30 - p * 48, tw = R * .225, th = tw * 16 / 9;
  if (cv.width !== Math.round(W * px)) cv.width = Math.round(W * px); if (cv.height !== Math.round(H * px)) cv.height = Math.round(H * px);
  cx.setTransform(px, 0, 0, px, 0, 0); cx.clearRect(0, 0, W, H); cx.lineCap = 'round';
  let g = cx.createRadialGradient(X, Y, R * .98, X, Y, R * 1.28); g.addColorStop(0, '#0182FD80'); g.addColorStop(1, '#0182FD00'); cx.fillStyle = g; cx.beginPath(); cx.arc(X, Y, R * 1.28, 0, 7); cx.fill();
  g = cx.createRadialGradient(X + R * .1, Y + R * .24, 0, X + R * .1, Y + R * .24, R * 1.5); g.addColorStop(0, '#0b3b8c'); g.addColorStop(.55, '#061a3f'); g.addColorStop(1, '#02060f'); cx.fillStyle = g; cx.beginPath(); cx.arc(X, Y, R, 0, 7); cx.fill(); cx.strokeStyle = '#02F0F855'; cx.lineWidth = 1; cx.stroke();
  const trace = pts => { let pen = false; cx.beginPath(); pts.forEach(([x, y, z]) => { if (z > 0) { pen ? cx.lineTo(X + x * R, Y + y * R) : cx.moveTo(X + x * R, Y + y * R); pen = true; } else pen = false; }); cx.stroke(); };
  cx.strokeStyle = '#02F0F822'; const run = (a, b, f) => { const o = []; for (let i = a; i <= b; i += 5) o.push(f(i)); return o; };
  for (let lo = -180; lo < 180; lo += 20) trace(run(-80, 80, la => at(la, lo, l0))); for (let la = -60; la <= 60; la += 20) trace(run(-180, 180, lo => at(la, lo, l0)));
  const n = vec(...NYC), [nx, ny] = at(...NYC, l0);
  g = cx.createLinearGradient(X - R, 0, X + R, 0); g.addColorStop(0, '#0182FD'); g.addColorStop(1, '#02F0F8'); cx.strokeStyle = g; cx.lineWidth = Math.max(1.2, R * .009);
  LINKS.forEach(([la, lo], i) => {
    const k = clamp((p - .08 - i * .035) / .35); if (!k) return; const c = vec(la, lo), dot = Math.acos(clamp(c[0] * n[0] + c[1] * n[1] + c[2] * n[2], -1, 1)), s = Math.sin(dot), pts = [];
    for (let j = 0; j <= 36 * k; j++) { const t = j / 36, a = Math.sin((1 - t) * dot) / s, b = Math.sin(t * dot) / s, v = c.map((q, m) => q * a + n[m] * b), up = 1 + .22 * Math.sin(Math.PI * t) * Math.min(1, dot * 1.4), r = at(Math.asin(clamp(v[2], -1, 1)) / D, Math.atan2(v[1], v[0]) / D, l0); pts.push([r[0] * up, r[1] * up, r[2] + (up - 1) * 1.6]); }
    trace(pts);
  });
  const lit = (la, lo, when) => { const [x, y, z] = at(la, lo, l0), k = z > .12 ? clamp((p - when) / .05) : 0; if (k) { const r = Math.max(1.4, R * .0135) * k * (1 + .6 * Math.sin(k * Math.PI)); cx.shadowBlur = 8; cx.shadowColor = '#B5FF00'; cx.fillStyle = '#B5FF00'; cx.beginPath(); cx.arc(X + x * R, Y + y * R, r, 0, 7); cx.fill(); cx.shadowBlur = 0; } return [X + x * R, Y + y * R, k]; };
  MORE.forEach(([la, lo], i) => lit(la, lo, .08 + ((i * 37) % MORE.length) / MORE.length * .8));
  LIVE.forEach(([la, lo, dx, dy], i) => {
    const [x, y, k] = lit(la, lo, .08 + i * .075), l = clamp(x + dx * tw, tw / 2 + 6, W - tw / 2 - 6), t = Math.max(6, y + dy * tw - th), e = tiles[i];
    if (k) { const s = cx.createLinearGradient(x, y, l, t + th); s.addColorStop(0, '#B5FF00'); s.addColorStop(1, '#0182FD'); cx.strokeStyle = s; cx.lineWidth = 1.2; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + (l - x) * k, y + (t + th - y) * k); cx.stroke(); }
    e.style.cssText = `background-position:${e.style.backgroundPosition};width:${tw}px;height:${th}px;left:${l - tw / 2}px;top:${t}px`; e.classList.toggle('in', k > .4);
  });
  here.style.left = X + nx * R + 'px'; here.style.top = Y + ny * R + 'px'; box.style.top = Y + ny * R + R * .05 + 'px'; box.style.left = Math.min(X + nx * R + R * .1, W - box.offsetWidth - 10) + 'px'; globe.classList.toggle('home', p > .62);
}
function spin() { const me = ++spinning, t0 = performance.now() + 300; requestAnimationFrame(function step(t) { if (me !== spinning) return; const k = clamp((t - t0) / 4600); turn = 1 - (1 - k) ** 2; draw(turn); if (k < 1) requestAnimationFrame(step); }); }
new ResizeObserver(() => draw(turn)).observe(globe);

// ---- channel covers: point at one and its stream plays inside the neon frame. On touch, it plays while it's on screen.
const mouse = matchMedia('(hover:hover) and (pointer:fine)').matches;
const play = li => { let v = $('video', li); if (!v) { v = document.createElement('video'); v.muted = v.loop = v.playsInline = true; v.src = `clips/${li.dataset.v}.mp4`; $('.cv', li).append(v); } v.play().then(() => li.classList.add('playing'), () => {}); };
const stop = li => { const v = $('video', li); li.classList.remove('playing'); if (v) v.pause(); };
const onscreen = mouse ? null : new IntersectionObserver(l => l.forEach(x => x.isIntersecting ? play(x.target) : stop(x.target)), { threshold: .6 });
$$('.chans li[data-v]').forEach(li => { if (mouse) { li.addEventListener('mouseenter', () => play(li)); li.addEventListener('mouseleave', () => stop(li)); } else onscreen.observe(li); });

// ---- the hidden card leans toward the pointer; the Count demo runs its number
const held = $('#pop .card');
if (mouse) $('#pop').addEventListener('mousemove', e => { held.style.transform = `perspective(900px) rotateY(${((e.clientX / innerWidth - .5) * 16).toFixed(1)}deg) rotateX(${((.5 - e.clientY / innerHeight) * 12).toFixed(1)}deg)`; });
const tally = { e: $('[data-demo=count] .num'), to: 2.9, dec: 1, end: 'M+', run: 0 };
['click', 'mouseenter'].forEach(t => $('[data-demo=count]').addEventListener(t, () => count(tally, 0)));

// ---- script.js says which chapter is on, and when the headline font is in
document.addEventListener('chapter', e => {
  view = e.detail; first = view.contains(mark) && mark.classList.contains('play') && !ready ? 1.05 : 0; spinning++; turn = 0; globe.classList.remove('home');
  set(view); size(); draw(0); arrive();
});
document.addEventListener('type-ready', () => { ready = true; size(); requestAnimationFrame(arrive); });
}

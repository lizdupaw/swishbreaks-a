// Swish Breaks Visual System Kit: chapters, copy, demos and Easter eggs. No libraries.
{
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const say = t => { $('#say').textContent = t; };

// ---- headlines: every line starts exactly on the margin, whatever its first letter
const phone = matchMedia('(max-width: 760px)'), was = new Map();
phone.addEventListener('change', () => { was.forEach((html, h) => { h.innerHTML = html; }); was.clear(); tuck(); });
function tuck() {
  const x = document.createElement('canvas').getContext('2d'); x.font = '900 200px "Science Gothic"';
  const pull = t => (x.measureText(t.trim()[0].toUpperCase()).actualBoundingBoxLeft / 200).toFixed(3) + 'em';
  $$('.h:not(.dash),.shout,.cover h1,.post .t').forEach(h => {
    if (!was.has(h)) {
      was.set(h, h.innerHTML);
      const lines = [[]];
      const walk = (n, cls) => n.childNodes.forEach(k => k.nodeName === 'BR' ? (!k.className || phone.matches) && lines.push([]) : k.nodeType === 3 ? k.data.trim() && lines.at(-1).push([k.data.trim(), cls]) : walk(k, k.className));
      walk(h, ''); h.replaceChildren(...lines.map(l => { const s = document.createElement('span'); s.className = 'ln ' + l[0][1]; s.textContent = l.map(p => p[0]).join(' '); s.style.setProperty('--i', lines.indexOf(l)); return s; }));
    }
    $$('.ln', h).forEach(s => { s.style.marginLeft = pull(s.textContent); });
  });
  const b = $('#nextlink b'); b.style.marginLeft = pull(b.textContent);
}

// ---- chapters: one on screen at a time, each with its own link (#color, #easter-eggs …)
const views = $$('.view'), names = { start: 'Start', logo: 'Logo', color: 'Color', type: 'Type', layout: 'Layout', elements: 'Elements', photos: 'Photos', cards: 'Cards', buttons: 'Buttons', motion: 'Motion', 'in-use': 'In use' };
const order = Object.keys(names), index = $('#index'), menu = $('#menu');
function openMenu(on) {
  index.hidden = !on; menu.setAttribute('aria-expanded', on); menu.textContent = on ? 'Close' : 'Menu';
  document.documentElement.style.overflow = on ? 'hidden' : '';
}
function route(first) {
  const id = location.hash.slice(1), target = id && document.getElementById(id);
  const view = (target && target.closest('.view')) || views[0], key = view.dataset.view;
  views.forEach(v => { v.hidden = v !== view; });
  $$('.nav a,.index a').forEach(a => {
    const h = a.getAttribute('href').slice(1), on = a.closest('.index') ? h === (id || 'start') : h === key;
    on ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current');
  });
  const nx = order[(order.indexOf(key) + 1) % order.length], f = $('#nextlink');
  f.href = '#' + nx; $('b', f).textContent = nx === 'start' ? 'Back to the start' : names[nx]; $('span', f).hidden = nx === 'start';
  openMenu(false); clearGlows(); if (document.fonts.check('900 20px "Science Gothic"')) tuck();
  document.dispatchEvent(new CustomEvent('chapter', { detail: view }));
  if (target && target !== $('section', view)) target.scrollIntoView(); else if (!first || id) scrollTo(0, 0);
  if (!first) $('#main').focus({ preventScroll: true });
  if (key === 'motion' && !still) setTimeout(playIntro, 500);
}
menu.addEventListener('click', () => openMenu(index.hidden));
index.addEventListener('click', e => { if (e.target.closest('a')) openMenu(false); });
addEventListener('hashchange', () => route(false));

// ---- the S breaks open on the cover, once per visit
let seen = false; try { seen = sessionStorage.getItem('swish-intro'); sessionStorage.setItem('swish-intro', '1'); } catch (e) {}
if (!seen && !still) $('#mark').classList.add('play');

// ---- copy a color
async function copy(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch (e) {
    const t = document.createElement('textarea'); t.value = text; t.style.cssText = 'position:fixed;opacity:0'; document.body.append(t); t.select();
    let ok = false; try { ok = document.execCommand('copy'); } catch (e2) {} t.remove(); return ok;
  }
}
function flash(el, text) {
  if (el.dataset.was === undefined) el.dataset.was = el.textContent;
  clearTimeout(el.timer); el.textContent = text; el.timer = setTimeout(() => { el.textContent = el.dataset.was; }, 1400);
}
$$('[data-copy]').forEach(b => b.addEventListener('click', async () => {
  const ok = await copy(b.dataset.copy), t = ok ? 'Copied' : 'Couldn’t copy'; flash($('span', b), t); say(ok ? `${$('b', b).textContent} copied` : t);
}));
$('#css').addEventListener('click', async e => {
  const css = ':root {\n' + $$('[data-copy]').map(b => `  --swish-${$('b', b).textContent.toLowerCase().replace(/ /g, '-')}: ${b.dataset.copy};`).filter((l, i, a) => a.indexOf(l) === i).join('\n').replace(/--swish-(breaks|hits|smash|poke|bats|rips|grails)/g, '--swish-channel-$1') + '\n}\n';
  const ok = await copy(css), t = ok ? 'Copied' : 'Couldn’t copy'; flash(e.target, t); say(t);
});

// ---- logo downloads: plain links everywhere, except in a claude.ai preview, which has its own save
let saver = null; if (window.claude && claude.use) claude.use('downloads').then(d => { saver = d; }, () => {});
$$('.dl a').forEach(a => a.addEventListener('click', async e => {
  if (!saver) return;
  e.preventDefault(); const name = a.href.split('/').pop();
  try { const data = await (await fetch(a.href)).blob(); await saver.save({ filename: name, data }); say(`${name} saved`); }
  catch (err) { if (!err || err.code !== 'declined') flash(a, 'Try again'); }
}));

// ---- type sizes: see each one at its desktop or phone size
function size(p) { $('#sizes').classList.toggle('phone', p); $$('[data-size]').forEach(b => b.setAttribute('aria-pressed', (b.dataset.size === 'p') === p)); }
$$('[data-size]').forEach(b => b.addEventListener('click', () => size(b.dataset.size === 'p')));
if (phone.matches) size(true);

// ---- filters: one is always on
$('#filters').addEventListener('click', e => { const t = e.target.closest('button'); if (t) $$('button', $('#filters')).forEach(b => b.setAttribute('aria-pressed', b === t)); });

// ---- checklist
$('#check').addEventListener('change', () => { $('#go').textContent = $$('#check input').every(i => i.checked) ? 'Good to go. Send it.' : ''; });

// ---- motion: the intro, step by step
const stage = $('#stage'), steps = $$('#steps li'); let run = 0;
function playIntro() {
  const me = ++run, at = i => { if (me !== run) return; stage.dataset.at = i; steps.forEach((s, k) => s.classList.toggle('now', k === i)); };
  at(0); [[1, 900], [2, 1350], [3, 2300]].forEach(([i, t]) => setTimeout(at, t, i));
  setTimeout(() => { if (me === run) steps.forEach(s => s.classList.remove('now')); }, 4700);
}
$('#play').addEventListener('click', playIntro);
$$('[data-demo]').forEach(b => {
  const go = () => { b.classList.remove('go'); void b.offsetWidth; b.classList.add('go'); }, stop = () => b.classList.remove('go');
  b.addEventListener('click', go);
  if (matchMedia('(hover:hover)').matches) { b.addEventListener('mouseenter', go); b.addEventListener('mouseleave', stop); }
});

// ---- Easter eggs: a glow opens a card or a word
const HITS = [['ae', 'Anthony Edwards', 'Eminence Logoman Patch Auto 1/1'], ['kobe', 'Kobe Bryant', 'Prizm Gold'], ['elly', 'Elly De La Cruz', 'Topps Dynasty Patch Auto RC 1/1'], ['clark', 'Caitlin Clark', 'Panini Royalty Green Kaboom RC 1/1'], ['steph', 'Stephen Curry', 'Flawless Star Swatches Patch Auto 1/1'], ['wemby', 'Victor Wembanyama', 'Flawless Star Swatches Patch RC 1/1'], ['flagg', 'Cooper Flagg', '’25 Topps Midnight Rookie Patch Auto 1/1'], ['brunson', 'Jalen Brunson', '25–26 Topps Chrome Ultraviolet 1/1 Superfractor'], ['leclerc', 'Charles Leclerc', 'Topps Dynasty F1, Ferrari 1/1'], ['sga', 'Dončić, SGA, Trae Young', 'Flawless Triple Logoman 1/1']];
const WORDS = ['Nuke.', 'Bang.', 'Insane.', 'Huge.', 'Fire.', 'Bink.', 'Goldmine.', 'Send it.', 'That’s heat.', 'Holy Grail.'];
const pop = $('#pop'), nest = $('#hidden-glows'); let deck = [], bag = [], turn = 0, back = null;
const draw = (pile, all) => { if (!pile.length) pile.push(...all.slice().sort(() => Math.random() - .5)); return pile.pop(); };
function burst(x, y, n = 18) {
  if (still) return;
  for (let i = 0; i < n; i++) {
    const s = document.createElement('i'), a = Math.random() * Math.PI * 2, r = 50 + Math.random() * 110; s.className = 'spark';
    s.style.cssText = `left:${x - 3}px;top:${y - 3}px;background:${i % 3 ? '#02F0F8' : '#B5FF00'};--x:${Math.cos(a) * r}px;--y:${Math.sin(a) * r}px`;
    document.body.append(s); setTimeout(() => s.remove(), 850);
  }
}
function reveal(from) {
  const r = from.getBoundingClientRect(); burst(r.left + r.width / 2, r.top + r.height / 2);
  if (turn++ % 2) {
    const w = draw(bag, WORDS), d = document.createElement('div'), s = document.createElement('span'); d.className = 'slam'; s.textContent = w; if (w.length > 8) s.className = 'long'; d.append(s); document.body.append(d); say(w);
    [120, 260].forEach(t => setTimeout(() => burst(innerWidth * (.25 + Math.random() * .5), innerHeight * (.35 + Math.random() * .3)), t)); setTimeout(() => d.remove(), 1600);
  } else {
    const [k, n, c] = draw(deck, HITS), i = $('.card img', pop); i.src = `img/hit-${k}.webp`; i.alt = `${n}, ${c}`; $('p b', pop).textContent = n; $('p span', pop).textContent = c;
    back = from.isConnected && from.id ? from : null; pop.hidden = false; document.documentElement.style.overflow = 'hidden'; $('.x', pop).focus({ preventScroll: true });
  }
}
function closePop() { if (pop.hidden) return; pop.hidden = true; document.documentElement.style.overflow = ''; if (back) back.focus({ preventScroll: true }); }
pop.addEventListener('click', e => { if (!e.target.closest('.card img')) closePop(); });
pop.addEventListener('keydown', e => { if (e.key === 'Tab') e.preventDefault(); });
addEventListener('keydown', e => { if (e.key === 'Escape') { closePop(); if (!index.hidden) { openMenu(false); menu.focus(); } } });
$('#glow').addEventListener('click', e => reveal(e.currentTarget));

// Hidden ones: out at the edges, clear of everything, two at most, gone in under ten seconds.
function clearGlows() { nest.replaceChildren(); }
function clear(x, y) {
  return !$$('.view:not([hidden]) :is(h1,h2,h3,p,img,svg,button,a,input,li,td,dt,dd,.plate),.top *,.foot *').some(e => {
    const r = e.getBoundingClientRect(); return r.width && r.height && x > r.left - 26 && x < r.right + 26 && y > r.top - 26 && y < r.bottom + 26;
  });
}
function hide() {
  if (document.hidden || !pop.hidden || !index.hidden || nest.children.length > 1) return;
  for (let i = 0; i < 24; i++) {
    const off = 22 + Math.random() * Math.min(innerWidth * .075, 130), x = Math.random() < .5 ? off : document.documentElement.clientWidth - off, y = 110 + Math.random() * (innerHeight - 180);
    if (!clear(x, y)) continue;
    const b = document.createElement('button'); b.className = 'glow'; b.type = 'button'; b.setAttribute('aria-label', 'A hidden glow'); b.innerHTML = '<i></i>'; b.style.left = x + 'px'; b.style.top = y + 'px';
    nest.append(b); setTimeout(() => b.classList.add('in'), 40);
    const t = setTimeout(() => { b.classList.remove('in'); setTimeout(() => b.remove(), 600); }, 7000 + Math.random() * 2000);
    b.addEventListener('click', () => { clearTimeout(t); reveal(b); b.remove(); }); return;
  }
}
if (!still) {
  let last = scrollY, far = 0, next = 1100;
  addEventListener('scroll', () => {
    far += Math.abs(scrollY - last); last = scrollY;
    [...nest.children].forEach(b => { if (!clear(parseFloat(b.style.left), parseFloat(b.style.top))) { b.classList.remove('in'); setTimeout(() => b.remove(), 600); } });
    if (far > next) { far = 0; next = 1600 + Math.random() * 1400; hide(); }
  }, { passive: true });
}

route(true);
Promise.race([Promise.all([document.fonts.load('900 20px "Science Gothic"'), document.fonts.ready]), new Promise(r => setTimeout(r, 1500))]).then(() => { tuck(); document.dispatchEvent(new Event('type-ready')); }, () => document.dispatchEvent(new Event('type-ready')));
document.fonts.ready.then(tuck);
}

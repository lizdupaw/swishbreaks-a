/* Swish Breaks — interactions & motion (vanilla, no dependencies) */
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  /* ---------- scroll reveals ---------- */
  const revealIO = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); revealIO.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  $$('.reveal, .reveal-line, .reveal-card, .hero__line').forEach((el) => revealIO.observe(el));

  /* ---------- nav: solid on scroll, hide on scroll down, active link ---------- */
  const nav = $('[data-nav]');
  let lastY = scrollY;
  const onNavScroll = () => {
    const y = scrollY;
    nav.classList.toggle('is-scrolled', y > 20);
    const goingDown = y > lastY && y > 400 && !nav.classList.contains('is-open');
    nav.classList.toggle('is-hidden', goingDown);
    lastY = y;
  };

  const burger = $('[data-burger]');
  burger.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('.nav__links a').forEach((a) => a.addEventListener('click', () => {
    nav.classList.remove('is-open');
    burger.setAttribute('aria-expanded', 'false');
  }));

  // split each nav label into letters for the roll hover (screen readers keep the plain label)
  $$('.nav__links a').forEach((a) => {
    const label = a.textContent.trim();
    a.setAttribute('aria-label', label);
    const roll = document.createElement('span');
    roll.className = 'roll'; roll.setAttribute('aria-hidden', 'true');
    [...label].forEach((ch, i) => {
      const s = document.createElement('span');
      s.textContent = ch; s.dataset.c = ch; s.style.setProperty('--i', i);
      roll.appendChild(s);
    });
    a.replaceChildren(roll);
    if (a.dataset.count) {
      const badge = document.createElement('span');
      badge.className = 'nav__count'; badge.textContent = a.dataset.count; badge.setAttribute('aria-hidden', 'true');
      a.appendChild(badge);
      a.setAttribute('aria-label', `${label}, ${a.dataset.count} channels`);
    }
  });

  const links = new Map($$('.nav__links a').map((a) => [a.getAttribute('href').slice(1), a]));
  const sectionIO = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      const link = links.get(e.target.id);
      if (link && e.isIntersecting) {
        links.forEach((l) => l.classList.remove('is-active'));
        link.classList.add('is-active');
      }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  links.forEach((_, id) => { const s = document.getElementById(id); if (s) sectionIO.observe(s); });

  /* ---------- hero photo: perspective shifts toward the cursor ---------- */
  const heroEl = $('.hero');
  const tilt = $('.hero__tilt');
  if (!reduceMotion && matchMedia('(hover: hover)').matches) {
    let tx = 0, ty = 0, cx = 0, cy = 0, raf = null; // -1 … 1 from the centre
    const step = () => {
      cx += (tx - cx) * 0.08; cy += (ty - cy) * 0.08;
      tilt.style.setProperty('--ry', (cx * 2.5).toFixed(3) + 'deg');
      tilt.style.setProperty('--rx', (-cy * 1.75).toFixed(3) + 'deg');
      tilt.style.setProperty('--tx', (-cx * 9).toFixed(2) + 'px');
      tilt.style.setProperty('--ty', (-cy * 6).toFixed(2) + 'px');
      raf = Math.abs(tx - cx) + Math.abs(ty - cy) > 0.001 ? requestAnimationFrame(step) : null;
    };
    const kick = () => { if (!raf) raf = requestAnimationFrame(step); };
    heroEl.addEventListener('pointermove', (e) => {
      // over a button or link: hold the photo still (straight-on)
      if (e.target.closest('a, button')) { tx = 0; ty = 0; kick(); return; }
      const r = heroEl.getBoundingClientRect();
      tx = clamp(((e.clientX - r.left) / r.width) * 2 - 1, -1, 1);
      ty = clamp(((e.clientY - r.top) / r.height) * 2 - 1, -1, 1);
      kick();
    });
    heroEl.addEventListener('pointerleave', () => { tx = 0; ty = 0; kick(); });
  }

  /* ---------- channel cards: cut the top-right corner to fit the platform pills ---------- */
  const notchFor = (card) => {
    const media = $('.ch__media', card), meta = $('.ch__meta', card);
    if (!media || !meta) return;
    card.classList.remove('is-compact');
    const W = card.clientWidth, H = card.clientHeight;
    const cw = parseFloat(getComputedStyle(card).getPropertyValue('--cw')) || 386.222;
    const R = 29.333 / cw * W;                     // corner radius from the design
    const pad = Math.max(10, R * 0.55);
    meta.style.setProperty('--pad', pad + 'px');
    const needH = meta.offsetHeight + pad * 0.4, needW = meta.offsetWidth + pad * 0.4;
    if (needW > W * 0.62 || needH > H * 0.5) { card.classList.add('is-compact'); media.style.removeProperty('--notch'); meta.style.removeProperty('top'); return; }
    // the photo fills the card; only the corner the pills sit in is cut away
    meta.style.top = '0px';
    const x = W - needW, nh = needH, r = Math.min(R, needW / 2, nh / 2);
    const d = `M0 ${R}A${R} ${R} 0 0 1 ${R} 0H${x - r}A${r} ${r} 0 0 1 ${x} ${r}V${nh - r}A${r} ${r} 0 0 0 ${x + r} ${nh}H${W - R}A${R} ${R} 0 0 1 ${W} ${nh + R}V${H - R}A${R} ${R} 0 0 1 ${W - R} ${H}H${R}A${R} ${R} 0 0 1 0 ${H - R}Z`;
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none"><path d="${d}"/></svg>`;
    media.style.setProperty('--notch', `url("data:image/svg+xml,${encodeURIComponent(svg)}")`);
  };
  const chRO = new ResizeObserver((entries) => entries.forEach((e) => notchFor(e.target)));
  $$('.ch').forEach((card) => chRO.observe(card));
  document.fonts.ready.then(() => $$('.ch').forEach(notchFor));

  /* ---------- category band: fill the track so the loop is seamless ---------- */
  const track = $('[data-marquee]');
  const set = track.firstElementChild;
  const fill = () => {
    while (track.children.length > 1) track.lastElementChild.remove();
    const copies = Math.max(1, Math.ceil(innerWidth / set.offsetWidth));
    for (let i = 1; i < copies * 2; i++) {
      const c = set.cloneNode(true); c.setAttribute('aria-hidden', 'true'); track.appendChild(c);
    }
    $$('a', track).forEach((a, i) => { if (i >= set.children.length) a.tabIndex = -1; });
    // track holds 2 equal halves, keyframes slide by -50%
    if (track.children.length % 2) { const c = set.cloneNode(true); c.setAttribute('aria-hidden', 'true'); track.appendChild(c); }
  };
  document.fonts.ready.then(fill);
  // keyboard focus: slide the parked ticker so the focused word sits fully in view
  const band = track.parentElement;
  band.addEventListener('focusin', (e) => {
    if (!e.target.classList.contains('band__link')) return;
    requestAnimationFrame(() => {
      band.scrollLeft = 0; // undo the browser's own scroll-into-view
      const link = e.target; // offsetLeft is measured from .band and ignores the slide
      const room = band.clientWidth - bandToggle.offsetWidth - 12;
      const shift = Math.max(0, link.offsetLeft + link.offsetWidth - room);
      track.style.translate = `${-shift}px 0`;
    });
  });
  band.addEventListener('focusout', (e) => { if (!band.contains(e.relatedTarget)) track.style.translate = ''; });
  const bandToggle = $('[data-band-toggle]');
  bandToggle.addEventListener('click', () => {
    const paused = track.parentElement.classList.toggle('is-paused');
    bandToggle.setAttribute('aria-pressed', paused);
    $('.sr-only', bandToggle).textContent = paused ? 'Play Channel Ticker' : 'Pause Channel Ticker';
  });
  addEventListener('resize', fill);

  /* ---------- scroll-linked effects ---------- */
  const heroMedia = $('.hero__media');
  const eraPhoto = $('[data-era-photo] img');
  const eraSection = $('.era');
  const stripes = $('.rare__stripes');
  const rare = $('.rare');
  const breaknow = $('[data-breaknow]');
  // the pull-reveal loop only runs while it's on screen
  new IntersectionObserver(([e]) => breaknow.classList.toggle('is-inview', e.isIntersecting), { threshold: 0.2 }).observe(breaknow);

  // 0 → 1 as `el` travels from `start` to `end` (fractions of viewport height, measured at el top)
  const progress = (el, start, end) => {
    const r = el.getBoundingClientRect();
    const vh = innerHeight;
    return clamp((start * vh - r.top) / ((start - end) * vh), 0, 1);
  };

  let ticking = false;
  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      onNavScroll();
      if (!reduceMotion) {
        const y = scrollY;
        if (y < innerHeight * 1.5) heroMedia.style.transform = `translate3d(0, ${y * 0.18}px, 0)`;

        if (eraSection && eraPhoto) eraPhoto.style.transform = `translate3d(0, ${(progress(eraSection, 1, -0.4) - 0.5) * 9}%, 0) scale(1.04)`;

        const rp = progress(rare, 1, -0.3);
        stripes.style.transform = `translate3d(${(0.5 - rp) * 22}%, 0, 0)`;
      }
      ticking = false;
    });
  };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();

  /* ---------- rare find: 3D tilt + holo sheen ---------- */
  const zone = $('[data-tilt-zone]');
  const card = $('[data-tilt]');
  if (!reduceMotion && matchMedia('(hover: hover)').matches) {
    zone.addEventListener('pointermove', (e) => {
      const r = card.getBoundingClientRect();
      const px = clamp((e.clientX - r.left) / r.width, 0, 1);
      const py = clamp((e.clientY - r.top) / r.height, 0, 1);
      card.classList.add('is-tilting');
      card.style.setProperty('--ry', `${(px - 0.5) * 16}deg`);
      card.style.setProperty('--rx', `${(0.5 - py) * 12}deg`);
      card.style.setProperty('--hx', `${px * 100}%`);
      card.style.setProperty('--hy', `${py * 100}%`);
    });
    zone.addEventListener('pointerleave', () => {
      card.classList.remove('is-tilting');
      card.style.setProperty('--rx', '0deg');
      card.style.setProperty('--ry', '0deg');
    });
  }

  /* ---------- streamer carousel ---------- */
  const carousel = $('[data-carousel]');
  const cards = $$('.scard', carousel);
  const dotsEl = $('[data-dots]', carousel);
  const bioOut = $('[data-bio-out]', carousel);
  // streamer stats (from STREAMER INFO sheet); blank / unknown fields are left off the card
  const STATS = {
    // SMALLS: hometown, school, year, best pull and bio are lorem ipsum placeholders until we get her info
    'SMALLS': { line: 'Swish Breaks on Whatnot', handle: '@stephiesmalls',
      tiles: [['Lorem, NY', 'Hometown'], ['Ipsum', 'Alum'], ['20XX', 'Joined']],
      favLabel: 'Fav Teams', favs: ['Giants', 'Knicks', 'Yankees', 'Arizona'], pull: 'Lorem Ipsum Dolor',
      bio: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna.' },
    'COOP': { line: 'Swish Breaks on Whatnot', handle: '@swish_coop',
      tiles: [['Birmingham, MI', 'Hometown'], ['Indiana', 'Alum']],
      favLabel: 'Fav Teams', favs: ['Pistons', 'Lions', 'Hoosiers', 'Tigers', 'Red Wings'],
      bio: 'Swish intern turned full-timer this summer. Diehard Detroit sports and Indiana fan. Catch me on Whatnot talking sports and pulling the best cards!' },
    'T ROSE': { line: 'Swish Poke on TikTok', handle: '@troseswish',
      tiles: [['Yonkers, NY', 'Hometown'], ['Mercy', 'Alum'], ['2026', 'Joined']],
      favLabel: 'Fav Pokémon', favs: ['Pikachu', 'Mewtwo', 'Gengar', 'Umbreon'],
      bio: 'Non-stop energy on the Swish Poke team, pulling the biggest hits people have ever seen. Talking fatherhood, pop culture and hoops along the way. KNICKS IN 5!' },
    'LESE': { line: 'Swish Breaks on Whatnot', handle: '@swishlese',
      tiles: [['Egg Harbor, NJ', 'Hometown'], ['2 Years', 'At Swish']],
      favLabel: 'Fav Teams', favs: ['Eagles', 'Sixers', 'Phillies', 'Flyers'], pull: 'Wemby Manga',
      bio: 'The funniest (and maybe most handsome) guy alive. Went from signaling plays at Rutgers football to calling the action on Whatnot night streams.' },
    'ZUCK': { line: 'Swish Breaks on Whatnot', handle: '@swish_zucky',
      tiles: [['Rye Brook, NY', 'Hometown'], ['Maryland', 'Alum'], ['2022', 'Joined']],
      favLabel: 'Fav Teams', favs: ['Yankees', 'Knicks', 'Cowboys', 'Terps'], pull: 'LeBron / Kyrie Flawless Dual Logoman',
      bio: 'Here since the basement days. Catch me on Whatnot chasing the biggest moments in the hobby.' },
  };
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  cards.forEach((c, i) => {
    const inner = $('.scard__inner', c);
    // the photo + S shapes move together inside a clipped stage
    const stage = el('span', 'scard__stage');
    inner.insertBefore(stage, $('.scard__top', c));
    stage.append($('.scard__top', c), $('.scard__photo', c), $('.scard__bot', c));
    const d = STATS[c.dataset.name];
    if (!d) return;
    const panel = el('span', 'scard__panel');
    panel.id = `scard-stats-${i}`;
    const live = el('span', 'scard__live', 'Live');
    const sub = el('span', 'scard__sub');
    sub.append(el('span', null, d.line), el('span', 'scard__dot', ' · '), el('span', 'scard__handle', d.handle));
    panel.append(live, sub);
    if (d.tiles) { const t = el('span', 'scard__tiles'); d.tiles.forEach(([v, l]) => { const b = el('span', 'scard__tile'); b.append(el('b', null, v), el('small', null, l)); t.append(b); }); panel.append(t); }
    const fav = el('span', 'scard__favs'); fav.append(el('span', 'scard__favlabel', d.favLabel)); d.favs.forEach((f) => fav.append(el('span', 'scard__chip', f))); panel.append(fav);
    if (d.pull) { const p = el('span', 'scard__pull'); p.append(el('span', 'scard__favlabel', 'Best Pull'), el('span', null, d.pull)); panel.append(p); }
    if (d.bio) panel.append(el('span', 'scard__bio', d.bio));
    inner.insertBefore(panel, $('.scard__name', c));
    c.setAttribute('aria-describedby', panel.id);
    const hint = el('span', 'scard__hint', 'Stats');
    hint.setAttribute('aria-hidden', 'true');
    inner.append(hint);
  });
  const flipBtn = $('[data-flip]', carousel);
  let flipped = false;
  function setFlip(on) {
    flipped = on;
    if (on) { // drop the photo just below this streamer's stats
      const card = cards[active], p = $('.scard__panel', card), s = $('.scard__top', card);
      if (p && s) card.style.setProperty('--shift', (p.offsetTop + p.offsetHeight - s.offsetTop + 14) + 'px');
    }
    cards.forEach((c, i) => { c.classList.toggle('is-open', on && i === active); c.setAttribute('aria-expanded', on && i === active); });
    flipBtn.setAttribute('aria-expanded', on);
    flipBtn.textContent = on ? 'Hide Stats ←' : 'See Stats →';
    if (on) clearInterval(timer); else restart();
  }
  flipBtn.addEventListener('click', () => setFlip(!flipped));

  const SLOTS = { '-2': -673.45, '-1': -382.56, 0: 0, 1: 382.56, 2: 673.45 }; // design px from centre
  let active = cards.findIndex((c) => c.dataset.name === 'T ROSE');
  let timer;

  const dots = cards.map((c, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.setAttribute('aria-label', `Show ${c.dataset.name}`);
    b.addEventListener('click', () => go(i, true));
    dotsEl.appendChild(b);
    return b;
  });

  function render() {
    const n = cards.length;
    cards.forEach((c, i) => {
      let rel = ((i - active) % n + n) % n;
      if (rel > n / 2) rel -= n;
      const isActive = rel === 0;
      c.style.setProperty('--x', SLOTS[rel]);
      c.style.setProperty('--s', isActive ? 1 : 0.5833);
      c.style.setProperty('--o', isActive ? 1 : 0.55);
      c.style.setProperty('--z', 10 - Math.abs(rel));
      c.classList.toggle('is-active', isActive);
      c.setAttribute('aria-label', `${c.dataset.name}${isActive ? ' (selected, press for stats)' : ''}`);
      c.tabIndex = Math.abs(rel) <= 1 ? 0 : -1;
    });
    dots.forEach((d, i) => d.setAttribute('aria-current', i === active));
    bioOut.classList.add('is-swapping');
    setTimeout(() => { bioOut.textContent = cards[active].dataset.bio; bioOut.classList.remove('is-swapping'); }, 180);
  }
  function go(i, user) {
    if (flipped) { flipped = false; cards.forEach((c) => { c.classList.remove('is-open'); c.setAttribute('aria-expanded', false); }); flipBtn.setAttribute('aria-expanded', false); flipBtn.textContent = 'See Stats →'; }
    active = (i + cards.length) % cards.length;
    render();
    if (user) restart();
  }
  const restart = () => {
    clearInterval(timer);
    if (!reduceMotion) timer = setInterval(() => go(active + 1), 5200);
  };

  cards.forEach((c, i) => c.addEventListener('click', () => { if (i !== active) go(i, true); else setFlip(!flipped); }));
  $('[data-prev]', carousel).addEventListener('click', () => go(active - 1, true));
  $('[data-next]', carousel).addEventListener('click', () => go(active + 1, true));
  carousel.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') go(active - 1, true);
    if (e.key === 'ArrowRight') go(active + 1, true);
  });
  carousel.addEventListener('pointerenter', () => clearInterval(timer));
  carousel.addEventListener('pointerleave', () => { if (!flipped) restart(); });
  carousel.addEventListener('keydown', (e) => { if (e.key === 'Escape' && flipped) setFlip(false); });

  // swipe
  let sx = null;
  const trackEl = $('[data-track]', carousel);
  trackEl.addEventListener('pointerdown', (e) => { sx = e.clientX; });
  addEventListener('pointerup', (e) => {
    if (sx === null) return;
    const dx = e.clientX - sx; sx = null;
    if (Math.abs(dx) > 40) go(active + (dx < 0 ? 1 : -1), true);
  });

  // only auto-advance while on screen
  new IntersectionObserver(([e]) => (e.isIntersecting ? restart() : clearInterval(timer)), { threshold: 0.3 }).observe(carousel);
  render();

  /* ---------- FAQ accordion ---------- */
  $$('[data-accordion] .faq__item').forEach((item) => {
    const btn = $('button', item);
    btn.addEventListener('click', () => {
      const open = !item.classList.contains('is-open');
      $$('[data-accordion] .faq__item.is-open').forEach((o) => {
        if (o !== item) { o.classList.remove('is-open'); $('button', o).setAttribute('aria-expanded', 'false'); }
      });
      item.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', open);
      item.parentElement.classList.toggle('has-open', open);
    });
  });

  /* ---------- card fan: deal the cards out when they enter the viewport ---------- */
  const fan = $('.fan');
  if (!reduceMotion) {
    fan.classList.add('is-stacked');
    new IntersectionObserver(([e], obs) => {
      if (e.isIntersecting) { setTimeout(() => fan.classList.remove('is-stacked'), 150); obs.disconnect(); }
    }, { threshold: 0.45 }).observe(fan);
  }
})();

// hero video: phones get the tall cut, and it stays still for people who turn off motion
(() => {
  const v = document.querySelector('[data-hero-video]');
  if (!v) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); }
  else { const p = v.play(); if (p) p.catch(() => {}); }
})();

/* rip a new pack: pull three cards from the deck, at least two you haven't just seen */
(() => {
  const btn = document.querySelector('[data-rip]');
  const fan = document.querySelector('.fan');
  if (!btn || !fan) return;
  const status = document.querySelector('[data-rip-status]');
  const deck = [
    { src: 'assets/imgRectangle15.webp', alt: 'Tim Duncan autograph card' },
    { src: 'assets/imgRectangle13.webp', alt: 'Jalen Brunson card' },
    { src: 'assets/imgRectangle18.webp', alt: 'Jaxson Dart Freshman autograph card' },
    { src: 'assets/breakCard.jpg', alt: 'Jared McCain Flawless autograph patch card' },
    { src: 'assets/card-curry.jpg', alt: 'Stephen Curry Eminence Curtain Call autograph 1 of 1' },
    { src: 'assets/card-giannis.jpg', alt: 'Giannis Antetokounmpo Flawless All-Star Ink autograph 1 of 1' },
    { src: 'assets/card-kareem.jpg', alt: 'Kareem Abdul-Jabbar Flawless Legends 1 of 1' },
    { src: 'assets/card-cade.jpg', alt: 'Cade Cunningham Flawless All-Stars 1 of 1' },
    { src: 'assets/card-bronny.jpg', alt: 'Bronny James Jr. Flawless rookie patch 1 of 1' },
    { src: 'assets/card-haliburton.jpg', alt: 'Tyrese Haliburton Flawless logoman 1 of 1' },
    { src: 'assets/card-reaves.jpg', alt: 'Austin Reaves Flawless Championship Tag 1 of 1' },
  ];
  deck.forEach(c => { const i = new Image(); i.src = c.src; });
  const imgs = [...fan.querySelectorAll('.fan__card img')];
  const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  let busy = false;
  btn.addEventListener('click', () => {
    if (busy) return; busy = true;
    const current = imgs.map(i => i.getAttribute('src'));
    const fresh = shuffle(deck.filter(c => !current.includes(c.src)));
    const old = shuffle(deck.filter(c => current.includes(c.src)));
    const pack = shuffle([...fresh, ...old].slice(0, 3));
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    fan.classList.add('is-stacked', 'is-ripping');
    setTimeout(() => {
      pack.forEach((c, k) => { imgs[k].src = c.src; imgs[k].alt = c.alt; });
      fan.classList.remove('is-ripping');
      setTimeout(() => { fan.classList.remove('is-stacked'); busy = false; }, reduce ? 0 : 250);
      if (status) status.textContent = 'New pack: ' + pack.map(c => c.alt).join(', ');
    }, reduce ? 0 : 550);
  });
})();


/* footer sign-up (design preview: nothing is saved yet) */
(() => {
  const form = document.querySelector('[data-signup]');
  if (!form) return;
  const input = form.querySelector('input'), note = form.querySelector('[data-signup-note]');
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input.value.trim());
    input.setAttribute('aria-invalid', ok ? 'false' : 'true');
    note.classList.toggle('is-err', !ok);
    note.classList.toggle('is-ok', ok);
    note.textContent = ok ? 'Looks good. Sign-ups go live soon.' : 'Enter a valid email address.';
  });
})();

/* trust bar: count up once when it scrolls into view */
(() => {
  const nums = document.querySelectorAll('[data-count-to]');
  if (!nums.length || matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
  const fmt = (el, v) => { el.textContent = v.toFixed(+(el.dataset.dec || 0)) + el.dataset.suffix; };
  const io = new IntersectionObserver((entries) => {
    entries.forEach(({ isIntersecting, target: el }) => {
      if (!isIntersecting) return;
      io.unobserve(el);
      const end = +el.dataset.countTo, t0 = performance.now(), dur = 1400;
      const tick = (t) => {
        const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
        fmt(el, end * e);
        if (k < 1) requestAnimationFrame(tick); else fmt(el, end);
      };
      requestAnimationFrame(tick);
    });
  }, { threshold: 0.6 });
  nums.forEach((el) => io.observe(el));
})();

/* smooth "glide" scrolling for mouse / trackpad (phones keep their native scroll) */
(() => {
  if (!window.Lenis || matchMedia('(prefers-reduced-motion: reduce)').matches || !matchMedia('(pointer: fine)').matches) return;
  const nav = document.querySelector('[data-nav]');
  const lenis = new Lenis({
    lerp: 0.1,
    smoothWheel: true,
    prevent: (node) => !!(node.closest && node.closest('.scard__panel, [data-lenis-prevent]')),
  });
  const raf = (t) => { lenis.raf(t); requestAnimationFrame(raf); };
  requestAnimationFrame(raf);
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a || a.getAttribute('href').length < 2) return;
    const target = document.querySelector(a.getAttribute('href'));
    if (!target) return;
    e.preventDefault();
    lenis.scrollTo(target, { offset: -((nav && nav.offsetHeight) || 0), duration: 1.1 });
    history.replaceState(null, '', a.getAttribute('href'));
  });
  window.swishScroll = lenis;
})();

/* who we are: hype reel plays only while on screen, and stays still for people who turn off motion */
(() => {
  const v = document.querySelector('[data-who-video]');
  if (!v) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { v.removeAttribute('autoplay'); v.pause(); return; }
  const play = () => { const p = v.play(); if (p) p.catch(() => {}); };
  if (!('IntersectionObserver' in window)) return play();
  new IntersectionObserver(([e]) => (e.isIntersecting ? play() : v.pause()), { threshold: 0.25 }).observe(v);
})();

/* featured pulls popup */
(() => {
  const pop = document.querySelector('[data-pulls-pop]'), open = document.querySelector('[data-pulls-open]');
  if (!pop || !open || typeof pop.showModal !== 'function') return;
  const track = pop.querySelector('[data-pulls]');
  const step = () => ((track.querySelector('.pull') || {}).offsetWidth || 280) * 2;
  open.addEventListener('click', () => { pop.showModal(); track.scrollLeft = 0; window.swishScroll && window.swishScroll.stop(); });
  pop.addEventListener('close', () => { window.swishScroll && window.swishScroll.start(); open.focus(); });
  pop.querySelector('[data-pulls-close]').addEventListener('click', () => pop.close());
  pop.addEventListener('click', (e) => {   // click on the dimmed area outside the panel
    if (e.target !== pop) return;
    const r = pop.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) pop.close();
  });
  pop.querySelector('[data-pulls-prev]').addEventListener('click', () => track.scrollBy({ left: -step(), behavior: 'smooth' }));
  pop.querySelector('[data-pulls-next]').addEventListener('click', () => track.scrollBy({ left: step(), behavior: 'smooth' }));
})();

/* generic popups: <button data-pop-open="name"> opens <dialog data-pop="name"> */
(() => {
  document.querySelectorAll('dialog[data-pop]').forEach((pop) => {
    if (typeof pop.showModal !== 'function') return;
    const opener = document.querySelector(`[data-pop-open="${pop.dataset.pop}"]`);
    if (!opener) return;
    opener.addEventListener('click', () => { pop.showModal(); window.swishScroll && window.swishScroll.stop(); });
    pop.addEventListener('close', () => { window.swishScroll && window.swishScroll.start(); opener.focus(); });
    pop.querySelectorAll('[data-pop-close]').forEach((b) => b.addEventListener('click', () => pop.close()));
    pop.addEventListener('click', (e) => {
      if (e.target !== pop) return;
      const r = pop.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) pop.close();
    });
  });
})();

/* featured pulls: 3D tilt + holo sheen track the pointer (same as Rare Finds) */
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && matchMedia('(hover: hover)').matches) {
  document.querySelectorAll('.pull__card').forEach((c) => {
    c.addEventListener('pointermove', (e) => {
      const r = c.getBoundingClientRect();
      const px = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width));
      const py = Math.min(1, Math.max(0, (e.clientY - r.top) / r.height));
      c.classList.add('is-tilting');
      c.style.setProperty('--ry', ((px - 0.5) * 16) + 'deg');
      c.style.setProperty('--rx', ((0.5 - py) * 12) + 'deg');
      c.style.setProperty('--hx', (px * 100) + '%');
      c.style.setProperty('--hy', (py * 100) + '%');
    });
    c.addEventListener('pointerleave', () => {
      c.classList.remove('is-tilting');
      c.style.setProperty('--rx', '0deg');
      c.style.setProperty('--ry', '0deg');
    });
  });
}

/* legal pages aren't built yet: these links stay put instead of opening a missing page.
   When a page goes live, remove data-soon from its link. */
document.querySelectorAll('[data-soon]').forEach((a) => {
  a.title = 'Page coming soon';
  a.addEventListener('click', (e) => e.preventDefault());
});

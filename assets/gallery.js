// Turns each .personal-gallery into a rotating carousel: the centre photo is
// large and in focus, its neighbours shrink and fade either side. Swipe, arrows,
// dots, keyboard and a gentle auto-advance that pauses on hover/touch.
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const icon = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;

  document.querySelectorAll('.page .personal-gallery').forEach((track, gi) => {
    const slides = [...track.querySelectorAll('figure')];
    if (slides.length < 2) return;

    const wrap = document.createElement('div');
    wrap.className = 'gallery-carousel' + (track.classList.contains('heritage-gallery') ? ' wide' : '');
    wrap.setAttribute('role', 'region');
    wrap.setAttribute('aria-roledescription', 'carousel');
    wrap.setAttribute('aria-label', gi === 0 ? 'Historic places photos' : 'Travel photos');
    track.before(wrap);
    wrap.append(track);
    track.tabIndex = 0;
    slides.forEach(s => s.querySelector('img')?.removeAttribute('loading'));

    const prev = document.createElement('button');
    const next = document.createElement('button');
    prev.className = 'gc-btn gc-prev'; prev.setAttribute('aria-label', 'Previous photo'); prev.innerHTML = icon('M15 18l-6-6 6-6');
    next.className = 'gc-btn gc-next'; next.setAttribute('aria-label', 'Next photo'); next.innerHTML = icon('M9 18l6-6-6-6');
    const dots = document.createElement('div');
    dots.className = 'gc-dots';
    const dotBtns = slides.map((s, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `Show ${s.querySelector('figcaption')?.textContent || 'photo ' + (i + 1)}`);
      b.addEventListener('click', () => go(i, true));
      dots.append(b);
      return b;
    });
    wrap.append(prev, next, dots);

    let active = -1;
    const setActive = i => {
      if (i === active) return;
      active = i;
      slides.forEach((s, j) => s.classList.toggle('is-active', j === i));
      dotBtns.forEach((b, j) => b.setAttribute('aria-current', j === i));
    };
    const centreOf = s => s.offsetLeft + s.offsetWidth / 2 - track.clientWidth / 2;
    const go = (i, user) => {
      i = (i + slides.length) % slides.length;
      track.scrollTo({ left: centreOf(slides[i]), behavior: reduce ? 'auto' : 'smooth' });
      setActive(i);
      if (user) restart();
    };
    const nearest = () => {
      const mid = track.scrollLeft;
      let best = 0, d = Infinity;
      slides.forEach((s, i) => { const k = Math.abs(centreOf(s) - mid); if (k < d) { d = k; best = i; } });
      return best;
    };

    let raf;
    track.addEventListener('scroll', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => setActive(nearest())); }, { passive: true });
    prev.addEventListener('click', () => go(active - 1, true));
    next.addEventListener('click', () => go(active + 1, true));
    slides.forEach((s, i) => s.addEventListener('click', () => { if (i !== active) go(i, true); }));
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(active - 1, true); }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(active + 1, true); }
    });

    // Gentle auto-advance, paused while the visitor is interacting or it is off screen
    let timer, paused = false, visible = false;
    const tick = () => { if (!paused && visible && !document.hidden) go(active + 1); };
    const restart = () => { clearInterval(timer); if (!reduce) timer = setInterval(tick, 4500); };
    ['mouseenter', 'focusin', 'touchstart'].forEach(ev => wrap.addEventListener(ev, () => { paused = true; }, { passive: true }));
    ['mouseleave', 'focusout'].forEach(ev => wrap.addEventListener(ev, () => { paused = false; }));
    wrap.addEventListener('touchend', () => setTimeout(() => { paused = false; restart(); }, 4000), { passive: true });
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { threshold: .4 }).observe(wrap);

    const start = Math.floor((slides.length - 1) / 2);
    requestAnimationFrame(() => { track.scrollLeft = centreOf(slides[start]); setActive(start); restart(); });
    addEventListener('resize', () => { track.scrollLeft = centreOf(slides[active]); });
  });
})();
